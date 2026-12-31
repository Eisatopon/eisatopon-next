## DUP il3#42 il3#44
7404659911068774905 (delete) → 6613285481847191585 (keep): identical image file; #44 has the full text in Greek and English.

## DUP il2#18 il3#51
3060826723250798947 (delete) → 250382134140442832 (keep): same stepping-feet animation; #51 has its own GIF and the corrected explanation, il2#18 only an external mp4. PROPOSAL: the il2 group decides.

## 38 — Τι είναι το μοτίβο μουαρέ και πώς υπολογίζεται η απόσταση των ζωνών του
OLD:
```
Η ουσία είναι η «παρέμβαση» χωρικών συχνοτήτων.
```
NEW:
```
Η ουσία είναι η «συμβολή» (interference) χωρικών συχνοτήτων.
```
Evidence: Wrong Greek term for interference (παρέμβαση → συμβολή).

OLD:
```
δηλαδή οι ζώνες εμφανίζονται πολύ αραιές σε σχέση με το αρχικό πλέγμα.
```
NEW:
```
δηλαδή οι ζώνες εμφανίζονται πολύ αραιές σε σχέση με το αρχικό πλέγμα. Για παράδειγμα, με βήμα 1 mm και γωνία 5° οι ζώνες απέχουν περίπου 11,5 mm.
```
Evidence: python: 1/sin 5° = 11.4737, exact formula 1/(2 sin 2.5°) = 11.4628; θ in the small-angle form in radians.

OLD:
```
Όσο μικρότερη η διαφορά βημάτων, τόσο «πλατύτερο» το μουαρέ.
```
NEW:
```
Όσο μικρότερη η διαφορά βημάτων, τόσο «πλατύτερο» το μουαρέ. Για βήματα 10 και 11 η περίοδος είναι 10 · 11 / 1 = 110.
```
Evidence: python: 10*11/(11-10) = 110

OLD:
```
<strong data-end="2665" data-start="2642">στοχαστική απόχρωση</strong>
```
NEW:
```
<strong data-end="2665" data-start="2642">στοχαστικό ράστερ</strong>
```
Evidence: “stochastic screening” is a printing screen (ράστερ), not a shade; wording only.

OLD:
```
alt="Τι είναι το μοτίβο Μουαρέ (Moiré Pattern)"
```
NEW:
```
alt="Τρία σχέδια ενός ματιού με λεπτές γραμμές, μπλε, κόκκινο και πράσινο, το ένα πάνω στο άλλο με μικρή μετατόπιση"
```
Evidence: Picture 38_00 seen: three overlaid line drawings of an eye.

OLD:
```
alt="Πώς δημιουργείται"
```
NEW:
```
alt="Κινούμενη εικόνα: λευκές καμπύλες γραμμές γύρω από μαύρο κέντρο, με φωτεινές και σκοτεινές ζώνες που αλλάζουν θέση"
```
Evidence: 38_01.gif, 84 frames; frames 0, 30, 60 viewed.

## 39 — Ζευγάρι σε πικνίκ ή πορτρέτο του Einstein; Η διπλή εικόνα του Gianni Sarcone
OLD:
```
<p data-end="750" data-start="412" style="text-align: justify;">
Πρόκειται για ένα <strong data-end="614" data-start="588"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=figure-ground+illusion&amp;bbid=7136655045781905113&amp;bpid=4855474773547072110" target="_blank">figure-ground illusion</a></strong>, όπου ανάλογα με το πώς εστιάζετε την προσοχή σας, ο εγκέφαλος εναλλάσσει ανάμεσα σε <strong data-end="731" data-start="700">δύο διαφορετικές αντιλήψεις</strong> της ίδιας εικόνας.<span></span></p><!--more--><p></p>
```
NEW:
```
<p style="text-align: justify;">Πρόκειται για διπλή εικόνα: το ίδιο σχέδιο διαβάζεται με <strong>δύο διαφορετικούς τρόπους</strong>, ανάλογα με το αν κοιτάτε τις λεπτομέρειες ή το σύνολο. Κοιτάξτε την πρώτα από κοντά και μετά από μακριά. Τι βλέπετε κάθε φορά;</p><!--more-->
```
Evidence: Picture viewed at full size and after a Gaussian blur/downscale by 4: full size = couple on a picnic blanket under a tree; blurred = Einstein portrait. It is not a figure–ground picture.

OLD:
```
<h1 data-end="791" data-start="757" style="text-align: justify;"><strong data-end="791" data-start="759">Πώς λειτουργεί η ψευδαίσθηση</strong></h1>
```
NEW:
```
<h2>Πώς λειτουργεί η ψευδαίσθηση</h2>
```
Evidence: Second-level heading instead of h1.

OLD:
```
<li data-end="883" data-start="792">
<p data-end="883" data-start="794" style="text-align: justify;">Αν εστιάσετε στα <strong data-end="821" data-start="811">σκούρα</strong> στοιχεία, αναγνωρίζετε το <strong data-end="880" data-start="848">πορτρέτο του Albert Einstein</strong>.</p>
</li>
```
NEW:
```
<li>
<p style="text-align: justify;">Από <strong>κοντά</strong> βλέπουμε ένα ζευγάρι που κάθεται σε μια κουβέρτα, μπροστά σε ένα μεγάλο δέντρο.</p>
</li>
```
Evidence: The original text (dark parts = Einstein, light parts = second figure) does not agree with the picture.

OLD:
```
<li data-end="980" data-start="884">
<p data-end="980" data-start="886" style="text-align: justify;">Αν όμως εστιάσετε στα <strong data-end="924" data-start="908">ανοιχτόχρωμα</strong> μέρη, αναδύεται μια <strong data-end="977" data-start="945">δεύτερη, διαφορετική φιγούρα</strong>.</p>
</li>
```
NEW:
```
<li>
<p style="text-align: justify;">Από <strong>μακριά</strong>, ή με μισόκλειστα μάτια, εμφανίζεται το <strong>πορτρέτο του Albert Einstein</strong>: τα σκούρα μαλλιά γύρω από τα δύο πρόσωπα γίνονται φρύδια και μάτια, το φύλλωμα του δέντρου γίνεται μέτωπο και μαλλιά, και τα χέρια με τα πόδια σχηματίζουν μύτη, μουστάκι και στόμα.</p>
</li>
```
Evidence: Seen in the blurred copy il3C_39b.png.

OLD:
```
Ο εγκέφαλος δεν μπορεί να αντιληφθεί και τις δύο ερμηνείες ταυτόχρονα — γι’ αυτό η εικόνα «πηγαινοέρχεται» μεταξύ των δύο.
```
NEW:
```
Συνήθως βλέπουμε τη μία ερμηνεία κάθε φορά, και η εικόνα «πηγαινοέρχεται» μεταξύ των δύο.
```
Evidence: Softened: absolute statement without source.

OLD:
```
<h1 data-end="1150" data-start="1112" style="text-align: justify;"><strong data-end="1150" data-start="1114">Η επιστήμη πίσω από το φαινόμενο</strong></h1>
```
NEW:
```
<h2>Η εξήγηση</h2>
```
Evidence: Heading level.

OLD:
```
<p data-end="1405" data-start="1151"></p><div style="text-align: justify;">Αυτό το είδος ψευδαίσθησης δείχνει πώς ο εγκέφαλος επεξεργάζεται <strong data-end="1227" data-start="1216">σχήματα</strong> και <strong data-end="1244" data-start="1232">αντίθεση</strong>.</div><div style="text-align: justify;">Η οπτική μας αντίληψη επιλέγει τι θα θεωρήσει ως <strong data-end="1306" data-start="1297">σχήμα</strong> και τι ως <strong data-end="1326" data-start="1317">φόντο</strong>, αλλά η εικόνα είναι κατασκευασμένη έτσι ώστε να «ξεγελά» αυτόν τον μηχανισμό.</div><p></p>
```
NEW:
```
<p style="text-align: justify;">Από κοντά κυριαρχούν οι λεπτές γραμμές, που ορίζουν το ζευγάρι. Από μακριά οι λεπτομέρειες χάνονται και μένουν οι μεγάλες φωτεινές και σκούρες περιοχές, που έχουν τη διάταξη ενός προσώπου. Στο ίδιο αποτέλεσμα οδηγεί και το θόλωμα της εικόνας.</p>
```
Evidence: Checked by blurring the picture itself (Gaussian blur after 4× reduction).

OLD:
```
alt="🔍 Einstein Confusion — Μια Οπτική Ψευδαίσθηση Διπλής Αντίληψης"
```
NEW:
```
alt="Χρωματιστό σχέδιο με ένα ζευγάρι που κάθεται σε κουβέρτα μπροστά σε μεγάλο δέντρο, με υπογραφή G. Sarcone"
```
Evidence: Signature “G. SARCONE” legible lower right in the picture.

## 40 — Το βάζο του Rubin: Βλέπετε ένα μαύρο βάζο ή δύο λευκά πρόσωπα;
OLD:
```
Στο κέντρο, η <strong data-end="233" data-start="216">λευκή περιοχή</strong> μοιάζει με
```
NEW:
```
Στο κέντρο, η <strong data-end="233" data-start="216">μαύρη περιοχή</strong> μοιάζει με
```
Evidence: Picture 40_00: central vase is black, the two sides are white (seen in the image). The text had the colours reversed.

OLD:
```
στα <strong data-end="310" data-start="293">μαύρα τμήματα</strong> στις άκρες
```
NEW:
```
στα <strong data-end="310" data-start="293">λευκά τμήματα</strong> στις άκρες
```
Evidence: As above.

OLD:
```
<strong data-end="628" data-start="607">βλέπω δύο πρόσωπα</strong>.</p>
```
NEW:
```
<strong data-end="628" data-start="607">βλέπω δύο πρόσωπα</strong>.</p>
<p style="text-align: justify;">Η εικόνα οφείλει το όνομά της στον Δανό ψυχολόγο <strong>Edgar Rubin</strong> (1886–1951), που περιέγραψε γύρω στο 1915, στη διδακτορική του διατριβή, τη σχέση <strong>μορφής και φόντου</strong>. Το περίγραμμα ανάμεσα στο μαύρο και στο λευκό είναι κοινό. Όποια περιοχή θεωρήσουμε μορφή «παίρνει» το περίγραμμα και αποκτά σχήμα, ενώ η άλλη γίνεται άμορφο φόντο. Ποιο από τα δύο είδατε πρώτο;</p>
```
Evidence: “developed around 1915 by the Danish psychologist Edgar Rubin”; “Rubin presented in his doctoral thesis (1915) a detailed description of the visual figure-ground relationship”; “the same bounding contour will be seen as belonging to it” (https://en.wikipedia.org/wiki/Rubin_vase). Dates 1886–1951: https://en.wikipedia.org/wiki/Edgar_Rubin

OLD:
```
alt="Το Βάζο του Rubin – Ένα οπτικό παράδοξο αντίληψης"
```
NEW:
```
alt="Μαύρο σχήμα με πλατιά βάση και πλατύ χείλος, συμμετρικό, πάνω σε λευκό φόντο"
```
Evidence: Image viewed.

## 41 — Οι πράσινοι δίσκοι του Kitaoka: Γυρίζουν οι τέσσερις δακτύλιοι ή είναι ακίνητοι;
OLD:
```
Κοίταξε προσεκτικά την εικόνα. Οι πράσινοι κύκλοι φαίνονται σαν να περιστρέφονται όταν κινείς το βλέμμα σου, όμως στην πραγματικότητα είναι απολύτως σταθεροί.
```
NEW:
```
Κοιτάξτε την εικόνα και μετακινήστε αργά το βλέμμα σας. Οι τέσσερις δακτύλιοι από πράσινους δίσκους γυρίζουν ή όχι;
```
Evidence: Turned into a question; image 41_00 is a single-frame JPEG.

OLD:
```
</a></div></div>
</article>
```
NEW:
```
</a></div></div>
<div style="text-align: justify;">
<details><summary>Απάντηση</summary>
<p>Η εικόνα είναι ακίνητη. Αποτελείται από 4 δακτυλίους με 8 δίσκους ο καθένας, δηλαδή 32 δίσκους σε μοβ φόντο. Είναι το έργο <strong>«Rotating beans»</strong> του Ιάπωνα ψυχολόγου <strong>Akiyoshi Kitaoka</strong> (12 Σεπτεμβρίου 2008).</p>
<p>Ανήκει στην οικογένεια της <strong>ψευδαίσθησης περιφερειακής μετατόπισης</strong> (peripheral drift), που περιέγραψαν οι Faubert και Herbert το 1999. Κάθε δίσκος έχει φωτεινό περίγραμμα από τη μία πλευρά και σκοτεινή σκιά από την άλλη. Η πιθανότερη εξήγηση είναι ότι το οπτικό σύστημα επεξεργάζεται με διαφορετική ταχύτητα τα φωτεινά και τα σκοτεινά μέρη, και η διαφορά αυτή μοιάζει με σήμα κίνησης. Αν καρφώσετε το βλέμμα σε ένα σημείο, η περιστροφή εξασθενεί.</p>
</details>
</div>
</article>
```
Evidence: https://www.psy.ritsumei.ac.jp/akitaoka/rotate16e.html: <IMG src="rotbeansplastic.jpg"> (same file name as here) “Rotating beans” “Each ring appears to rotate.” “Copyright Akiyoshi Kitaoka 2008 (September 12)”. https://en.wikipedia.org/wiki/Peripheral_drift_illusion: “first described by Faubert and Herbert (1999)”, “based on temporal differences in luminance processing producing a signal that tricks the motion system”; “depends on the frequency of microsaccadic eye movements”. Discs counted: 4×8 = 32.

OLD:
```
alt="Η Οφθαλμαπάτη των Κύκλων: Κινούνται ή Όχι;"
```
NEW:
```
alt="Τέσσερις δακτύλιοι από πράσινους δίσκους με σκιές πάνω σε μοβ φόντο"
```
Evidence: Image viewed.

## 43 — Κρατήρας με λάβα μέσα σε ορυχείο: Τι είναι ζωγραφιά και τι αληθινός βράχος;
OLD:
```
<div style="text-align: justify;">Στην πραγματικότητα δεν υπάρχει κανένας κρατήρας, ούτε λάβα. Αυτό που βλέπετε είναι μια <strong data-end="331" data-start="304">εντυπωσιακή 3D ζωγραφιά</strong> που παίζει με την <strong data-end="363" data-start="350">προοπτική</strong> και την <strong data-end="395" data-start="372">αντίληψη του βάθους</strong>.</div><div style="text-align: justify;">Με απόλυτη γεωμετρική ακρίβεια, ο καλλιτέχνης κατάφερε να μεταμορφώσει ένα επίπεδο έδαφος σε μια <strong data-end="527" data-start="496">πύλη προς τα έγκατα της Γης</strong>.</div>
```
NEW:
```
<div style="text-align: justify;">Ένας βράχος με δέντρα μοιάζει να υψώνεται μέσα από έναν κρατήρα με λάβα. Τι από όσα βλέπετε υπάρχει στ’ αλήθεια και τι είναι ζωγραφισμένο;</div>
```
Evidence: Original text claimed “with absolute geometric precision”; replaced by a question, facts moved below.

OLD:
```
<div style="text-align: justify;">Πρόκειται για ένα από τα πιο εντυπωσιακά παραδείγματα <strong data-end="611" data-start="586">αναστροφής προοπτικής</strong>, όπου τα <strong data-end="646" data-start="621">μαθηματικά της όρασης</strong> συναντούν την τέχνη.</div>
```
NEW:
```
<div style="text-align: justify;">
<details><summary>Απάντηση</summary>
<p>Ο βράχος με τα δέντρα είναι πραγματικός. Ο κρατήρας, η λάβα και το κάτω μέρος του βράχου είναι ζωγραφισμένα στο επίπεδο έδαφος. Το έργο έγινε το 2015 σε υπαίθριο ορυχείο τόφου από τον Γερμανό καλλιτέχνη <strong>Edgar Müller</strong>.</p>
<p>Η τεχνική λέγεται <strong>αναμόρφωση</strong>: το σχέδιο είναι σκόπιμα παραμορφωμένο, ώστε να δείχνει σωστό μόνο από ένα συγκεκριμένο σημείο. Από εκεί οι ακτίνες που φτάνουν στο μάτι από τη ζωγραφιά έχουν τις ίδιες διευθύνσεις που θα είχαν αν υπήρχε πραγματικός κρατήρας. Από άλλη θέση το σχέδιο φαίνεται τεντωμένο.</p>
</details>
</div>
```
Evidence: https://www.futilitycloset.com (post of 6 Oct 2025 “Watch Your Step”, same photo 2025-10-06-watch-your-step-600x901.jpg): “Artist Edgar Müller created this illusion at an open-cast tuff mine in 2015. The rock is real; the pit is an anamorphic painting.” German, 3D street painter: https://en.wikipedia.org/wiki/Edgar_M%C3%BCller. The original “αναστροφή προοπτικής” is a different technique.

OLD:
```
alt="Τρισδιάστατη ζωγραφιά σε έδαφος που δημιουργεί την ψευδαίσθηση βαθιού κρατήρα με λάβα και βράχο που αναδύεται από το κέντρο."
```
NEW:
```
alt="Βράχος με δέντρα στην κορυφή, στην άκρη ενός βαθιού κρατήρα με λάβα στον πυθμένα"
```
Evidence: Alt must not give the answer away.

## 44 — Πράσινα οκτάγωνα και μαύρα τετράγωνα: Είναι ευθείες οι γραμμές που κυματίζουν;
OLD:
```
<li><b>κάθετες</b> γραμμές,</li>
```
NEW:
```
<li><b>κατακόρυφες</b> γραμμές,</li>
```
Evidence: Wording: vertical = κατακόρυφη.

OLD:
```
alt="Optical Illusion: Straight Lines That Look Curved"
```
NEW:
```
alt="Πράσινα οκτάγωνα σε σκακιέρα πάνω σε λευκό φόντο, με μικρά μαύρα τετράγωνα στις γωνίες τους"
```
Evidence: Image viewed.

OLD:
```
Η ψευδαίσθηση δημιουργείται από τη <b>διάταξη των σχημάτων</b>, τις
<b>αντιθέσεις χρώματος</b> και τον τρόπο με τον οποίο ο εγκέφαλος
προσπαθεί να <b>ερμηνεύσει μοτίβα και βάθος</b>.
```
NEW:
```
Αφορμή είναι η <b>διάταξη</b> των μικρών μαύρων τετραγώνων στις γωνίες
των πράσινων οκταγώνων: μας κάνουν να βλέπουμε τις σειρές να γέρνουν
και να κυματίζουν. Βάλτε έναν χάρακα στην οθόνη για να το ελέγξετε.
```
Evidence: Gradient-orientation histogram of the picture: maxima only at 0°, 45°, 90°, 135° (5° bins at 0/45/90/135 hold about 70% of the gradient energy). Caption of the source (https://www.futilitycloset.com/2025/09/14/twisted/): “All the edges in this image are straight, and each is either horizontal, vertical, or at a 45° angle.” No depth cue in the picture.

OLD:
```
The illusion arises from the <b>arrangement of shapes</b>,
the <b>color contrasts</b>, and the way the human brain
attempts to <b>interpret patterns and depth</b>.
```
NEW:
```
The trigger is the <b>arrangement</b> of the small black squares at the
corners of the green octagons: they make the rows look tilted and wavy.
Hold a ruler against the screen to check.
```
Evidence: Same correction in the English version.

## 45 — Μπλε ζώνες της Victoria Skye: Γέρνουν ή είναι παράλληλες;
OLD:
```
<h3>Η Μαθηματική Εξήγηση μιας Οπτικής Ψευδαίσθησης</h3>
```
NEW:
```
<h3>Οι μπλε ζώνες γέρνουν ή είναι παράλληλες;</h3>
```
Evidence: Heading did not match the content (there is no mathematical explanation of the illusion).

OLD:
```
Με την πρώτη ματιά, οι δύο γραμμές φαίνονται να συγκλίνουν ή να αποκλίνουν.
Όμως στην πραγματικότητα είναι <strong>απόλυτα παράλληλες</strong>.
```
NEW:
```
Με την πρώτη ματιά, οι μπλε οριζόντιες ζώνες φαίνονται να γέρνουν εναλλάξ προς τα πάνω και προς τα κάτω.
Στην πραγματικότητα είναι <strong>παράλληλες</strong>. Το δείχνει και η κινούμενη εικόνα: ένα ορθογώνιο πλαίσιο μικραίνει από κάτω προς τα πάνω και η οριζόντια άκρη του περνά από όλες τις ζώνες.
Το σχέδιο είναι της <strong>Victoria Skye</strong> και έγινε δημοφιλές το 2017.
```
Evidence: GIF with 471 frames; several horizontal bands, not “two lines”. Least-squares line through the centres of two bands in frame 0: slopes 0.00020 and 0.00019 (0.01°). Frames 60–360 show a crop frame whose lower edge moves up. “This effect became popular in July 2017, originally designed by Victoria Skye” (https://michaelbach.de/ot/ang-SkyeGrating/). Same drawing as post il3#5, credited there to Skye.

OLD:
```
<p>
Η ψευδαίσθηση δημιουργείται λόγω:
</p>

<ul>
<li>Τοπικών γωνιακών στοιχείων που επηρεάζουν την αντίληψη κατεύθυνσης</li>
<li>Αντίθετων κλίσεων στο φόντο</li>
<li>Εγκεφαλικής επεξεργασίας προοπτικής</li>
</ul>
```
NEW:
```
<p>
Η ψευδαίσθηση οφείλεται στα μικρά ασπρόμαυρα τετραγωνάκια στις γωνίες των μαύρων τετραγώνων. Η φορά τους αλλάζει από σειρά σε σειρά, και έτσι κάθε ζώνη φαίνεται να γέρνει αντίθετα από τη γειτονική της. Χωρίς τα τετραγωνάκια οι ζώνες φαίνονται αμέσως παράλληλες.
</p>
```
Evidence: M. Bach: “Deselect the checkbox ‘Check marks’ – immediately, the stripes become completely parallel. Deselect ‘Odd reverse’ – if all the small diamond-checkerboards have the same orientation, the effect vanishes”; “The angle illusion here is caused by the small check marks”.

OLD:
```
Ο εγκέφαλος προσπαθεί να «διορθώσει» την εικόνα,
υποθέτοντας προοπτική βάθους.<span>
```
NEW:
```
Συχνά κατατάσσεται στις παραλλαγές του «τοίχου του καφενείου» (café wall). Ο Michael Bach διαφωνεί, επειδή λείπουν οι γραμμές του «κονιάματος» ανάμεσα στα πλακίδια, και σημειώνει ότι ο μηχανισμός της δεν έχει ακόμη κατανοηθεί.<span>
```
Evidence: M. Bach, same page: “While it is interpreted as a version of the Café Wall illusion, I do not think this is correct – the mortar lines are missing here”; “I still do not understand the mechanism causing this very strong angle illusion.” No source for the perspective explanation.

OLD:
```
Δύο ευθείες είναι παράλληλες αν έχουν ίδιες κλίσεις.
Στην αναλυτική γεωμετρία:
```
NEW:
```
Δύο διαφορετικές, μη κατακόρυφες ευθείες είναι παράλληλες όταν έχουν ίδια κλίση.
Στην αναλυτική γεωμετρία:
```
Evidence: Equal slopes with b₁ = b₂ give the same line.

OLD:
```
Αν ο συντελεστής κλίσης \(m\) είναι ίδιος,
οι ευθείες δεν τέμνονται ποτέ.
```
NEW:
```
Αν ο συντελεστής κλίσης \(m\) είναι ίδιος και \(b_1 \neq b_2\),
οι ευθείες δεν τέμνονται ποτέ.
```
Evidence: m x + b1 = m x + b2 has no solution iff b1 ≠ b2.

OLD:
```
alt="These Lines Are Actually Parallel – Η Ψευδαίσθηση των Παράλληλων Ευθειών"
```
NEW:
```
alt="Μπλε οριζόντιες ζώνες ανάμεσα σε σειρές μαύρων τετραγώνων, με μικρά ασπρόμαυρα τετραγωνάκια στις γωνίες"
```
Evidence: Image viewed.

## 46 — Ψευδαίσθηση Müller-Lyer: Ποιο τμήμα είναι μεγαλύτερο; Η κινούμενη εκδοχή του Sarcone
OLD:
```
<!--================= SEO BLOCK =================-->
<title>Η Οπτική Ψευδαίσθηση Müller-Lyer και η Δυναμική Εκδοχή του Sarcone</title>

<meta content="Η κλασική ψευδαίσθηση Müller-Lyer και η δυναμική εκδοχή του Gianni Sarcone. Γιατί ίσα ευθύγραμμα τμήματα φαίνονται άνισα;" name="description"></meta>

<meta content="Müller-Lyer illusion, Sarcone illusion, οπτική ψευδαίσθηση, ψυχολογία αντίληψης, γεωμετρική ψευδαίσθηση" name="keywords"></meta>

<meta content="Η Οπτική Ψευδαίσθηση Müller-Lyer και η Δυναμική Εκδοχή του Sarcone" property="og:title"></meta>
<meta content="Γιατί δύο ίσα ευθύγραμμα τμήματα φαίνονται διαφορετικά; Η διάσημη ψευδαίσθηση Müller-Lyer και η δυναμική εκδοχή της." property="og:description"></meta>
<meta content="article" property="og:type"></meta>
<!--================= END SEO =================-->
```
NEW:
```

```
Evidence: <title>/<meta> tags inside the post body: SEO residue.

OLD:
```
<h2><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgA0baqOVPPSAA6XkiuwKdjhOAX05FXMzP4ylG96exGdIyMKIJ8TK7afUvmPaPc6uD0L4rVo8Ds_RsZ3XsDG1fWNt2F8HQV6Wkdj_gZhV0ucwvw4-hbjqPsLtQ0dTjakAXDAYU0-FQ056mtHGpnbkLJx9Zk15MMDEBFUda6whMzcqg25lRJ0wlP0vpYlKQ/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF1.png" /></h2>
```
NEW:
```

```
Evidence: Picture 46_00 contradicts the text: at row 273 the left segment runs from about x = 178 to 317 (139 px) and the right one from 317 to 648 (331 px). They are really unequal. The second picture (46_01) shows the classic figure correctly.

OLD:
```
Δύο ευθύγραμμα τμήματα έχουν <strong>ακριβώς το ίδιο μήκος</strong>.
Κι όμως, το ένα φαίνεται μεγαλύτερο από το άλλο.
```
NEW:
```
Την περιέγραψε το 1889 ο Γερμανός κοινωνιολόγος <strong>Franz Carl Müller-Lyer</strong> (1857–1916).
Δύο ευθύγραμμα τμήματα έχουν <strong>το ίδιο μήκος</strong>.
Κι όμως, το ένα φαίνεται μεγαλύτερο από το άλλο.
```
Evidence: “The illusion was devised by Franz Carl Müller-Lyer (1857–1916), a German sociologist, in 1889” (https://en.wikipedia.org/wiki/M%C3%BCller-Lyer_illusion)

OLD:
```
<li>Όταν οι ακίδες δείχνουν προς τα έξω, το τμήμα φαίνεται μεγαλύτερο.</li>
<li>Όταν δείχνουν προς τα μέσα, φαίνεται μικρότερο.</li>
```
NEW:
```
<li>Όταν οι ακίδες ανοίγουν προς τα έξω, σαν ουρές βέλους (τα αριστερά τμήματα της εικόνας), το τμήμα φαίνεται μεγαλύτερο.</li>
<li>Όταν διπλώνουν προς τα μέσα, σαν μύτες βέλους (τα δεξιά τμήματα), φαίνεται μικρότερο.</li>
```
Evidence: “δείχνουν προς τα έξω” is ambiguous (arrowheads point outwards on the SHORT-looking segment). Futility Closet 2026/02/17: “The horizontal segments on the left appear longer than those on the right, but in fact they’re all the same length.”

OLD:
```
Στην πραγματικότητα όμως, τα ευθύγραμμα τμήματα είναι ίσα.

```
NEW:
```
Στην πραγματικότητα όμως, τα ευθύγραμμα τμήματα είναι ίσα: στην κάτω σειρά της εικόνας έχουν μήκος περίπου 270 και 266 pixel, όσο επιτρέπει η ακρίβεια του σχεδίου.

```
Evidence: Row 379 of 46_01.jpg (960 px wide): segments x = 171–440 (270 px) and 591–856 (266 px).

OLD:
```
<li>Τα μπλε και τα μαύρα τμήματα παραμένουν σταθερά.</li>
```
NEW:
```
<li>Τα μπλε και τα μαύρα τμήματα είναι ίσα και παραμένουν σταθερά.</li>
```
Evidence: 44-frame GIF: vertical spoke, blue x≈250 rows 70–143 in every frame, black rows 143–218: 73 and 75 px.

OLD:
```
δημιούργησε μια δυναμική εκδοχή της ψευδαίσθησης.
```
NEW:
```
δημιούργησε μια δυναμική εκδοχή της ψευδαίσθησης, που πήρε το τρίτο βραβείο στον διαγωνισμό Best Illusion of the Year του 2017.
```
Evidence: https://illusionoftheyear.com/2017/10/dynamic-muller-lyer-illusion/: “Dynamic Müller-Lyer Illusion 2017 Third prize Gianni A. Sarcone”; “The radial version of the illusion is even more impressive”.

OLD:
```
<strong>λειτουργεί ακόμη και σε άτομα χωρίς όραση</strong>,
όταν τα σχήματα εξετάζονται απτικά.
```
NEW:
```
<strong>εμφανίζεται ακόμη και σε άτομα τυφλά εκ γενετής</strong>,
όταν τα σχήματα εξετάζονται με την αφή. Αυτό έδειξε το 2002 μια μελέτη του M. A. Heller και των συνεργατών του.
```
Evidence: Heller et al., Perception 31 (2002) 1263–74, abstract (PubMed 12430951): groups “blind-folded-sighted, late-blind, congenitally blind, and low-vision”; “An illusion was found…”, “spatial distortion in the haptic Müller-Lyer illusion does not depend upon visual imagery or visual experience”.

OLD:
```
long-story-1.png" /></a>
```
NEW:
```
long-story-1.png" alt="Οριζόντια ευθύγραμμα τμήματα με ακίδες στα άκρα, που άλλοτε ανοίγουν προς τα έξω και άλλοτε διπλώνουν προς τα μέσα" /></a>
```
Evidence: No alt.

OLD:
```
long-story-2.gif" /></a>
```
NEW:
```
long-story-2.gif" alt="Κινούμενη εικόνα: δέκα ακτίνες, καθεμία με ένα μπλε και ένα μαύρο τμήμα και κινούμενες ακίδες στα άκρα τους" /></a>
```
Evidence: No alt; ten spokes counted.

OLD:
```
<h2>Ένα Εντυπωσιακό Γεγονός</h2>
```
NEW:
```
<h2>Η ψευδαίσθηση με την αφή</h2>
```
Evidence: Hype heading.

## 47 — Το ψηλό καπέλο του Luckiesh (1922): Είναι μεγαλύτερο το ύψος ή το πλάτος του;
OLD:
```
και παρουσιάζει μια εντυπωσιακή οπτική ψευδαίσθηση.
```
NEW:
```
και παρουσιάζει μια οπτική ψευδαίσθηση.
```
Evidence: Hype word.

OLD:
```
<strong data-end="389" data-start="342">το ύψος και το πλάτος του είναι ακριβώς ίσα</strong>.
```
NEW:
```
<strong data-end="389" data-start="342">το ύψος και το πλάτος του είναι ίσα</strong>. Στην εικόνα το ύψος στη μέση του καπέλου είναι 387 pixel και το πλάτος του γείσου 391.
```
Evidence: Measured in 47_00.jpg: column 205 ink from y = 6 to 392 (387 px); hat from x = 6 to 396 (391 px). Difference 1%. Luckiesh (quoted at futilitycloset.com, 2 March 2026): “The height of this silk hat appears much greater than its width, but the two are the same.”

OLD:
```
<strong data-end="531" data-start="490">κατακόρυφες και οριζόντιες αποστάσεις</strong>.
```
NEW:
```
<strong data-end="531" data-start="490">κατακόρυφες και οριζόντιες αποστάσεις</strong> και λέγεται ψευδαίσθηση κατακόρυφου–οριζοντίου (vertical–horizontal illusion).
```
Evidence: https://en.wikipedia.org/wiki/Vertical%E2%80%93horizontal_illusion: “the tendency for observers to overestimate the length of a vertical line relative to a horizontal line of the same length”.

OLD:
```
ένα δέντρο όταν στέκεται όρθιο
```
NEW:
```
ένα δέντρο όταν στέκεται όρθιο,
```
Evidence: Punctuation of the list.

OLD:
```
με το ίδιο δέντρο όταν βρίσκεται πεσμένο στο έδαφος
```
NEW:
```
με το ίδιο δέντρο όταν βρίσκεται πεσμένο στο έδαφος.
```
Evidence: Punctuation of the list.

OLD:
```
με την κάθετη απόσταση των δύο πρώτων σημείων
```
NEW:
```
με την κατακόρυφη απόσταση των δύο πρώτων σημείων
```
Evidence: vertical = κατακόρυφη.

OLD:
```
θα διαπιστώσετε ότι η εκτίμησή σας ήταν λανθασμένη.
```
NEW:
```
θα δείτε πόσο έπεσε έξω η εκτίμησή σας.
```
Evidence: Luckiesh: “On turning the paper through ninety degrees or by actual measurement, the extent of the illusion will become apparent.”

OLD:
```
alt="Η Ψευδαίσθηση του Καπέλου (Top Hat Illusion)"
```
NEW:
```
alt="Σχέδιο με ψηλό ημίψηλο καπέλο και πλατύ καμπύλο γείσο"
```
Evidence: Image viewed.

## 48 — Προσαρμογή αριθμητικότητας: Ποιος κύκλος έχει περισσότερες κουκκίδες;
OLD:
```
Κοίτα προσεκτικά την παρακάτω εικόνα.
```
NEW:
```
Κοίτα προσεκτικά την παραπάνω εικόνα.
```
Evidence: The picture stands above the text.

OLD:
```
👉 Στη συνέχεια, κοίτα τη δεύτερη σειρά.
```
NEW:
```
👉 Στη συνέχεια, κοίτα το “+” της δεύτερης σειράς. Ποιος κύκλος φαίνεται να έχει περισσότερες κουκκίδες;
```
Evidence: The lower figure has its own fixation cross (seen in the picture).

OLD:
```
<h2 data-end="485" data-section-id="1p1j341" data-start="468">🤯 Τι θα δεις;</h2>
```
NEW:
```
<h2>Τι θα δεις;</h2>
```
Evidence: Hype emoji.

OLD:
```
<strong data-end="557" data-start="522">ακριβώς τον ίδιο αριθμό σημείων</strong>,
```
NEW:
```
<strong data-end="557" data-start="522">ακριβώς τον ίδιο αριθμό σημείων</strong>, από 40 ο καθένας,
```
Evidence: Connected components in 48_00.jpg: 40 dots in the lower left circle, 40 in the lower right (mirror images); upper: 10 and 99. https://en.wikipedia.org/wiki/Numerosity_adaptation_effect: “two circles with each of them contain 40 dots”.

OLD:
```
👉 ο αριστερός φαίνεται να έχει περισσότερα.
```
NEW:
```
👉 ο αριστερός φαίνεται στους περισσότερους να έχει περισσότερα. Στην πρώτη σειρά ο αριστερός κύκλος είχε 10 σημεία και ο δεξιός περίπου 100: το μάτι προσαρμόστηκε στα λίγα αριστερά και στα πολλά δεξιά.
```
Evidence: Counts 10 / 99 by script; Wikipedia gives 10 and 100. Futility Closet 2026/03/29: “those on the left appear more numerous”.

OLD:
```
<p data-end="1042" data-start="1021">Η έρευνα δείχνει ότι:</p>
```
NEW:
```
<p>Το φαινόμενο περιέγραψαν το 2008 οι ψυχολόγοι David Burr και John Ross στο περιοδικό Current Biology. Η πρότασή τους είναι ότι:</p>
```
Evidence: D. Burr, J. Ross, “A Visual Sense of Number”, Current Biology 18:6 (25 March 2008) 425–428: “We propose that just as we have a direct visual sense of the reddishness of half a dozen ripe cherries, so we do of their sixishness.”

OLD:
```
“νιώθουμε” τον αριθμό
</li>
</ul>
```
NEW:
```
“νιώθουμε” τον αριθμό
</li>
</ul>
<p>Άλλοι ερευνητές υποστήριξαν ότι η προσαρμογή αφορά περισσότερο την πυκνότητα των σημείων παρά το πλήθος τους.</p>
```
Evidence: https://en.wikipedia.org/wiki/Numerosity_adaptation_effect: “It was argued that they are heavily dependent on density and less on numerosity.”

OLD:
```
alt="Ένα εντυπωσιακό πείραμα δείχνει ότι ο εγκέφαλος “μετρά” λάθος. Δοκίμασέ το!"
```
NEW:
```
alt="Δύο σειρές με ζεύγη λευκών κύκλων σε κόκκινο φόντο, με μαύρες κουκκίδες και ένα σταυρό ανάμεσά τους"
```
Evidence: Image viewed; the old alt was the hype title.

## 49 — Δακτύλιος του Koffka: Έχει το ίδιο γκρι στο πάνω και στο κάτω μισό;
OLD:
```
<strong data-end="267" data-start="242">ακριβώς το ίδιο χρώμα</strong>.
```
NEW:
```
<strong data-end="267" data-start="242">ακριβώς το ίδιο χρώμα</strong>, RGB (225, 225, 225), πάνω και κάτω.
```
Evidence: Modal colour of the ring in 49_00.jpg, upper and lower half of each of the three figures: (225,225,225).

OLD:
```
Στη δεύτερη και στην τρίτη εικόνα<br data-end="316" data-start="313" />
```
NEW:
```
Στη δεύτερη εικόνα, όπου μια λεπτή γραμμή χωρίζει τον δακτύλιο, και στην τρίτη, όπου τα δύο μισά έχουν μετατοπιστεί,<br data-end="316" data-start="313" />
```
Evidence: Seen in the picture; https://en.wikipedia.org/wiki/Koffka_ring: figures separated by a line / shifted halves.

OLD:
```
Αυτό δημιουργεί μια ισχυρή οπτική ψευδαίσθηση, παρόλο που το χρώμα δεν αλλάζει.
```
NEW:
```
Στην πρώτη εικόνα ο δακτύλιος είναι ενιαίος και φαίνεται σχεδόν ομοιόμορφος. Η διαφορά γίνεται αισθητή μόλις σπάσει η συνέχειά του.
```
Evidence: https://en.wikipedia.org/wiki/Koffka_ring: “this dividing line is missing. As a result, the contrast illusion almost completely disappears”; “The more pronounced the separation of the areas, the stronger the contrast illusion.”

OLD:
```
Το φαινόμενο περιγράφηκε για πρώτη φορά το 1935 από τον Γερμανό ψυχολόγο<br data-end="856" data-start="853" />
<span class="hover:entity-accent entity-underline inline cursor-pointer align-baseline">Kurt Koffka</span>
```
NEW:
```
Το φαινόμενο περιγράφεται στο βιβλίο <em>Principles of Gestalt Psychology</em> (1935) του Γερμανού ψυχολόγου
<strong>Kurt Koffka</strong>
```
Evidence: “Over 70 years ago Gestalt psychologist Kurt Koffka (1935) described a striking effect” (Huang et al. 2011, cwlab.ss.uci.edu); the book: https://en.wikipedia.org/wiki/Koffka_ring. “For the first time” is not in the sources.

OLD:
```
Σχόλιο για το EisatoponAI:
```
NEW:
```
Συμπέρασμα:
```
Evidence: Leftover instruction-like heading.

OLD:
```
alt="Η Ψευδαίσθηση Koffka – Γιατί το Μυαλό Βλέπει Διαφορετική Φωτεινότητα"
```
NEW:
```
alt="Τρία σχέδια με γκρι δακτύλιο, μισό σε λευκό και μισό σε μαύρο φόντο: ενιαίος, χωρισμένος με γραμμή και με μετατοπισμένα μισά"
```
Evidence: Image viewed.

## 50 — Ψευδαίσθηση Oppel–Kundt: Ποιο τμήμα είναι μεγαλύτερο, το γεμάτο ή το άδειο;
OLD:
```
είναι ένα εντυπωσιακό παράδειγμα του πώς
```
NEW:
```
είναι ένα παράδειγμα του πώς
```
Evidence: Hype word.

OLD:
```
Ωστόσο, και τα δύο αυτά δεν μπορούν να ισχύουν ταυτόχρονα.
```
NEW:
```
Ωστόσο, και τα δύο αυτά δεν μπορούν να ισχύουν ταυτόχρονα, αφού τα σημάδια των δύο σχημάτων βρίσκονται ακριβώς το ένα κάτω από το άλλο. Στην πραγματικότητα όλα τα τμήματα είναι ίσα: στην εικόνα έχουν μήκος 326,5 pixel το καθένα.
```
Evidence: Centres of the marks in 50_00.jpg: upper row x = 71.5, 398, 724.5; lower row x = 71.5, 398, 724.5; 398−71.5 = 326.5, 724.5−398 = 326.5.

OLD:
```
<h3 data-end="679" data-section-id="155wr3d" data-start="659"><span role="text">💡 <strong data-end="679" data-start="666">Ερμηνεία:</strong></span></h3>
```
NEW:
```
<h3><strong>Ερμηνεία:</strong></h3>
<p>Γενικά αποδεκτή εξήγηση δεν υπάρχει ακόμη. Περιγραφικά, αυτό που παρατηρείται είναι το εξής:</p>
```
Evidence: https://en.wikipedia.org/wiki/Oppel%E2%80%93Kundt_illusion: “there is still no generally accepted explanation for the occurrence of this visual phenomenon.”

OLD:
```
<strong data-end="906" data-start="868">γνωστική προκατάληψη της αντίληψης</strong>
```
NEW:
```
<strong data-end="906" data-start="868">σφάλμα της αντίληψης</strong>
```
Evidence: “Cognitive bias” is a different notion; explanation is open (same source).

OLD:
```
<strong data-end="1064" data-start="1048">August Kundt</strong>.
```
NEW:
```
<strong data-end="1064" data-start="1048">August Kundt</strong>. Ο Kundt έκανε το 1863 την πρώτη συστηματική μελέτη της.
```
Evidence: Same source: “August Kundt (first performed a systematic study of the illusion in 1863)”; both German physicists.

OLD:
```
Σχόλιο για το EisatoponAI:
```
NEW:
```
Συμπέρασμα:
```
Evidence: Leftover instruction-like heading.

OLD:
```
alt="Η Ψευδαίσθηση Oppel–Kundt – Όταν το Μάτι Κάνει Λάθος στα Μήκη"
```
NEW:
```
alt="Επάνω κατακόρυφες γραμμές, πυκνές στο δεξί μισό. Κάτω τρεις κουκκίδες, με μια οριζόντια γραμμή ανάμεσα στις δύο αριστερές"
```
Evidence: Image viewed.

## 51 — Ψευδαίσθηση Anstis: Κινούνται με την ίδια ταχύτητα το μπλε και το κίτρινο ορθογώνιο;
OLD:
```
<div style="text-align: center;"><img border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjGUSYl2nta6TdmQKkbdgsrX8oZvscsK8z86R-79rMXJx7u43FPxvhTn4iEUDWb1_BAkSnvPsxWzfjwwRLupGQj0n4jiLZ8nHLveUY-bA4ug8HPlo9TYHevx4IoGPsO_raIwpJJ6L6BOY8mJOHkSy1eMqgmim23-2_n2KJMkHE3lNE9CqhchZHGh-9XNLE/s16000/2026-04-28-the-stepping-feet-illusion.gif" alt="Το Πείραμα"/></div>
```
NEW:
```

```
Evidence: The same GIF is shown twice; the second copy goes.

OLD:
```
alt="Η Ψευδαίσθηση Anstis: Όταν η Ταχύτητα Είναι Ψευδαίσθηση"
```
NEW:
```
alt="Κινούμενη εικόνα: ένα κίτρινο και ένα μπλε ορθογώνιο κινούνται οριζόντια πάνω σε κατακόρυφες ασπρόμαυρες ρίγες"
```
Evidence: GIF viewed, 100 frames.

OLD:
```
ο παρατηρητής έχει την εντύπωση ότι η ταχύτητά τους μεταβάλλεται συνεχώς.
```
NEW:
```
ο παρατηρητής έχει την εντύπωση ότι προχωρούν με βηματάκια, εναλλάξ, σαν δύο πόδια που περπατούν. Από εκεί και το όνομα «stepping feet» (πόδια που βηματίζουν). Στο τελευταίο τρίτο της κινούμενης εικόνας οι ρίγες σβήνουν και τα δύο ορθογώνια κινούνται ολοφάνερα μαζί.
```
Evidence: Tracked over the 100 frames of the GIF: left edges of the yellow and the blue bar differ by at most 1 px in every frame; mean step 3.96 px; the stripes are replaced by grey from frame 68 on. Name: https://en.wikipedia.org/wiki/Stepping_feet_illusion

OLD:
```
Όταν το μπλε αντικείμενο περνά πάνω από λευκή λωρίδα, η αντίθεση είναι υψηλή:
```
NEW:
```
Όταν τα άκρα του μπλε ορθογωνίου βρίσκονται πάνω σε λευκή λωρίδα, η αντίθεση είναι υψηλή:
```
Evidence: Bar 42 px long, stripe period 21.5 px (edges at 1, 12, 22, 33, 44 …): the bar always covers about two periods, only its ends matter. Anstis 2001: “A dark bar appears to slow down on a black stripe, where its edges have low contrast”.

OLD:
```
Όταν περνά πάνω από μαύρη λωρίδα:
```
NEW:
```
Όταν τα άκρα του βρίσκονται πάνω σε μαύρη λωρίδα:
```
Evidence: As above.

OLD:
```
Είναι πιο ορατό στις μαύρες λωρίδες και λιγότερο ορατό στις λευκές.
```
NEW:
```
Τα άκρα του ξεχωρίζουν καλύτερα πάνω στις μαύρες λωρίδες και λιγότερο πάνω στις λευκές.
```
Evidence: As above: “A light-grey bar appears to slow down on a white stripe and to accelerate on a black stripe.”

OLD:
```
✔ η αντίθεση παραμένει σταθερή  
    ✔ η ψευδαίσθηση εξαφανίζεται  
    ✔ η κίνηση φαίνεται ομαλή
```
NEW:
```
✔ η αντίθεση παραμένει σταθερή<br />
    ✔ η ψευδαίσθηση εξαφανίζεται<br />
    ✔ η κίνηση φαίνεται ομαλή
```
Evidence: The list ran together on one line.

OLD:
```
• την αντίθεση  
    • την κίνηση  
    • την ορατότητα
```
NEW:
```
• την αντίθεση<br />
    • την κίνηση<br />
    • την ορατότητα
```
Evidence: The list ran together on one line.

OLD:
```
Η ψευδαίσθηση παρουσιάστηκε το 2003 από τον ψυχολόγο Stuart Anstis.
```
NEW:
```
Την ψευδαίσθηση περιέγραψε ο ψυχολόγος Stuart Anstis το 2001, στο άρθρο «Footsteps and inchworms» του περιοδικού Perception. Για την ακριβή εξήγησή της η συζήτηση συνεχίζεται.
```
Evidence: PubMed 11515952: Anstis S., “Footsteps and inchworms: illusions show that contrast affects apparent speed”, Perception 2001;30(7):785–94. The 2003 date belongs to a later paper (Neural Networks 16, 933–938). Howe et al. 2006 (J. Vision 6(12)) argue for another contribution to the effect.

OLD:
```
Η ψευδαίσθηση Anstis αποδεικνύει ότι
```
NEW:
```
Η ψευδαίσθηση Anstis δείχνει ότι
```
Evidence: Overstated.

## 52 — Σημαία του Καναδά και βάζο του Rubin: Φύλλο σφενδάμου ή δύο πρόσωπα;
OLD:
```
δύο πρόσωπα είτε ένα βάζο — αλλά ποτέ και τα δύο ταυτόχρονα.
```
NEW:
```
δύο πρόσωπα είτε ένα βάζο — αλλά όχι και τα δύο ταυτόχρονα. Η εικόνα οφείλει το όνομά της στον Δανό ψυχολόγο Edgar Rubin, που τη μελέτησε γύρω στο 1915.
```
Evidence: https://en.wikipedia.org/wiki/Rubin_vase: “developed around 1915 by the Danish psychologist Edgar Rubin … but not both”.

OLD:
```
Αρκετοί άνθρωποι έχουν παρατηρήσει το ίδιο φαινόμενο στη σύγχρονη σημαία του Καναδά, που υιοθετήθηκε το 1965: το λευκό τμήμα ανάμεσα στις δύο κόκκινες λωρίδες μπορεί να ερμηνευτεί είτε ως το γνωστό φύλλο σφενδάμου, είτε — αν εστιάσουμε στο αρνητικό περίγραμμα — ως δύο ανθρώπινες φιγούρες που μοιάζουν να μαλώνουν.
```
NEW:
```
Κάτι παρόμοιο μπορεί να δει κανείς στη σημαία του Καναδά, που καθιερώθηκε στις 15 Φεβρουαρίου 1965. Συνήθως βλέπουμε το κόκκινο φύλλο σφενδάμου. Αν όμως προσέξουμε το λευκό φόντο δεξιά και αριστερά από το πάνω μέρος του φύλλου, το περίγραμμα θυμίζει δύο προφίλ που κοιτάζονται, σαν να λογομαχούν. Στην εικόνα τα δύο προφίλ έχουν τονιστεί με αχνές γραμμές· στην πραγματική σημαία δεν υπάρχουν.
```
Evidence: Adoption 15 Feb 1965: https://en.wikipedia.org/wiki/Flag_of_Canada (“adoption = 1965|2|15”). The leaf is the RED part, not the white one as the text said. Picture 52_00: thin grey face outlines have been added in the white field; the real flag has none. The two-profiles reading is used in the NFB film “Canada Vignettes: The Maple Leaf”.

OLD:
```
Η ύπαρξη αυτής της ασυνείδητης διφορούμενης μορφής στο πιο επίσημο εθνικό σύμβολο μιας χώρας είναι μια ενδιαφέρουσα σύμπτωση σχεδιασμού — πιθανότατα ακούσια, αφού η σημαία σχεδιάστηκε γύρω από το φύλλο σφενδάμου ως θετικό σχήμα, χωρίς πρόθεση να δημιουργηθεί κρυμμένη δεύτερη εικόνα.
```
NEW:
```
Τα δύο προφίλ στη σημαία είναι πιθανότατα μια σύμπτωση του σχεδίου, αφού το θέμα της είναι το φύλλο σφενδάμου, παραδοσιακό σύμβολο της χώρας.
```
Evidence: Unsupported claims about the designers’ intention softened. https://en.wikipedia.org/wiki/Flag_of_Canada: “featuring the maple leaf, a longstanding national symbol”.

OLD:
```
ακόμα και όταν ο σχεδιαστής δεν το είχε καν σκεφτεί.</p></div></div>
```
NEW:
```
ακόμα και όταν ο σχεδιαστής δεν το είχε καν σκεφτεί.</p></div></div></div>
```
Evidence: Tag count: 6 <div> against 5 </div>; one closing tag was missing.

OLD:
```
alt="Το βάζο του Rubin πάνω και η σημαία του Καναδά κάτω, όπου το λευκό ανάμεσα στις κόκκινες λωρίδες σχηματίζει δύο ανθρώπινες φιγούρες που κοιτιούνται, παράδειγμα της αρχής μορφής και φόντου"
```
NEW:
```
alt="Επάνω ένα σκούρο μπλε βάζο του Rubin και κάτω η σημαία του Καναδά, με αχνές γραμμές προσώπων στο λευκό μέρος της"
```
Evidence: Old alt described it wrongly and gave the answer.

## 53 — Ψευδαίσθηση Asahi: Είναι το κέντρο της εικόνας πιο φωτεινό από το φόντο;
OLD:
```
Δεν είναι. Η φωτεινότητα είναι <strong>ακριβώς ίδια</strong> με την υπόλοιπη εικόνα. Το μυαλό σας δημιουργεί αυτή τη λάμψη.
```
NEW:
```
Δεν είναι. Το κέντρο έχει <strong>ακριβώς το ίδιο λευκό</strong> με το φόντο γύρω από το σχέδιο, RGB (255, 255, 255). Τη λάμψη τη δημιουργεί η αντίληψή μας, εξαιτίας των 18 «πετάλων» που γίνονται σταδιακά πιο φωτεινά προς το κέντρο.
```
Evidence: 53_00.jpg: every pixel of the central patch (550–650, 370–430) is 255; corner patch mean (255,255,255). The petals are of course darker, so “the rest of the picture” was wrong. Petals counted by script: 18. https://en.wikipedia.org/wiki/Asahi_illusion: “petals … very dark on the outside and become increasingly lighter in a gradient towards the middle”.

OLD:
```
Αυτό είναι η <strong>ψευδαίσθηση Asahi</strong>.
```
NEW:
```
Αυτή είναι η <strong>ψευδαίσθηση Asahi</strong> (στα ιαπωνικά «πρωινός ήλιος»), γνωστή από τα σχέδια του Akiyoshi Kitaoka. Αν οι διαβαθμίσεις αντικατασταθούν από ένα ενιαίο χρώμα, η λάμψη χάνεται.
```
Evidence: https://en.wikipedia.org/wiki/Asahi_illusion: “asahi = morning sun”; “The illusion disappears when all petals have the same color but without the smooth transitions”. Laeng & Endestad, PNAS 2012 (PMC3277565): “Akiyoshi Kitaoka's [Trick Eyes, 2005] examples”.

OLD:
```
<strong>δεν είναι μοναδικό στους ανθρώπους</strong>.</p>
```
NEW:
```
<strong>δεν παρατηρείται μόνο στους ανθρώπους</strong>. Όταν κοιτάζουμε το κέντρο της εικόνας, οι κόρες των ματιών μας στενεύουν, σαν να υπήρχε πράγματι δυνατό φως.</p>
```
Evidence: Same Wikipedia page: “causing the pupils to constrict when looking at the central background”; Laeng & Endestad, “Bright illusions reduce the eye’s pupil”, PNAS 2012.

OLD:
```
<p>Πρωτεύοντα θηλαστικά και αρουραίοι αντιδρούν με τον ίδιο τρόπο σε παρόμοια οπτικά ερεθίσματα.</p>
```
NEW:
```
<p>Παρόμοια συστολή της κόρης έχει μετρηθεί σε αρουραίους (Vasilev, Raposo και Totah, 2023) και σε πιθήκους μακάκους (Durand και συνεργάτες, 2024).</p>
```
Evidence: PubMed 36958811 (Cereb. Cortex 33, 7952–7959): “the same brightness illusion that evokes pupil constriction in humans also does so in rats”. PubMed 39046721 (J. Vision 24(7):14): “differential pupil responses that are very similar in macaques and human participants”.

OLD:
```
<h3 style="color: #166534; margin-top: 0px;">🧠 Μια κοινή αντίληψη</h3>
```
NEW:
```
<h3 style="color: #166534; margin-top: 0px;">Και στα ζώα</h3>
```
Evidence: Heading.

OLD:
```
alt="Η Ψευδαίσθηση Asahi — Όταν το Μυαλό Δημιουργεί Φως"
```
NEW:
```
alt="Κύκλος από πέταλα, μαύρα στην εξωτερική άκρη και κίτρινα προς το κέντρο, πάνω σε λευκό φόντο"
```
Evidence: Image viewed.

## 54 — Κρυμμένος αριθμός: Τι γράφει μέσα στον ρόμβο με τις ασπρόμαυρες ρίγες;
OLD:
```
<p>Μέχρι στιγμής, κανείς δεν έχει βρει τον αριθμό που κρύβεται μέσα στο κουτί. Κοιτάξτε προσεκτικά την παραπάνω εικόνα.</p>
```
NEW:
```
<p>Μέσα στον κεντρικό ρόμβο της εικόνας κρύβεται ένας αριθμός. Μπορείτε να τον διαβάσετε;</p>
```
Evidence: False claim (“nobody has found it”): the number is legible.

OLD:
```
<p>Ανάμεσα στις διαγώνιες μαύρο-άσπρες ρίγες υπάρχει ένας αριθμός… κρυμμένος με τέτοιο τρόπο που το μάτι δυσκολεύεται να τον «πιάσει» αμέσως.</p>
```
NEW:
```
<p>Οι έντονες ασπρόμαυρες ρίγες τραβούν το βλέμμα, και ο αριθμός, γραμμένος με γκρι λίγο πιο ανοιχτό από το φόντο, περνά απαρατήρητος.</p>
```
Evidence: Greys measured in 54_00.jpg: background grey mode 178; grey levels around the digit 0: peaks [178, 189].

OLD:
```
<li>Στένεψε τα μάτια σου (μικρή μυωπία βοηθάει)</li>
```
NEW:
```
<li>Μισόκλεισε τα μάτια σου</li>
```
Evidence: “slight myopia helps”: wording.

OLD:
```
<li>Ή απλά περίμενε λίγα δευτερόλεπτα — ο εγκέφαλος σταδιακά «ξεκλειδώνει» το μοτίβο</li>
```
NEW:
```
<li>Ψάξε τα γκρι κενά ανάμεσα στις ρίγες, όχι τις ίδιες τις ρίγες</li>
```
Evidence: Unsupported claim replaced by the place where the digits are.

OLD:
```
<h3 style="color: #a16207; margin-top: 0px;">🤫 Η απάντηση</h3>
<p>Η απάντηση παραμένει κρυμμένη… για όσους θέλουν να τη βρουν μόνοι τους.</p>
<p>Αν τελικά την ανακαλύψεις, γράψε την στα σχόλια — χωρίς spoilers για τους υπόλοιπους!</p>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Ο αριθμός είναι ο <strong>2208</strong>. Απλώνεται στη μέση του ρόμβου, από αριστερά προς τα δεξιά. Αν αυξήσετε πολύ την αντίθεση της εικόνας, τα τέσσερα ψηφία ξεχωρίζουν καθαρά.</p>
</details>
```
Evidence: Contrast stretched by script (il3C_54b.png): digits 2-2-0-8, about x = 275–750, y = 440–580.

OLD:
```
alt="Οπτική ψευδαίσθηση με διαγώνιες ρίγες και έναν κρυμμένο αριθμό μέσα σε γκρι ρόμβο"
```
NEW:
```
alt="Γκρι ρόμβος πάνω σε γκρι φόντο, γεμάτος διαγώνιες ασπρόμαυρες ρίγες"
```
Evidence: Shorter alt.

OLD:
```
 title="Οπτική ψευδαίσθηση με διαγώνιες μαύρο-άσπρες ρίγες και έναν κρυμμένο αριθμό μέσα σε γκρι ρόμβο"
```
NEW:
```

```
Evidence: title attribute repeats the alt.

## 55 — Ανεβαίνουν ή κατεβαίνουν τη σκάλα; Ένα αδύνατο σχήμα στο GeoGebra
OLD:
```
alt="Μια καθαρή, μοντέρνα διανυσματική (vector) απεικόνιση με ανοιχτό γαλάζιο φόντο, που παρουσιάζει την κλασική οπτική απάτη της «σκάλας του Σρέντερ» (Schröder’s stair). Δύο στυλιζαρισμένες φιγούρες που κρατούν χαρτοφύλακες περπατούν στα σκαλιά, έχοντας από ένα χρωματιστό ερωτηματικό πάνω από το κεφάλι τους — ένα πράσινο στα αριστερά και ένα κόκκινο στα δεξιά. Η προοπτική δημιουργεί ένα εντυπωσιακό οπτικό εφέ, κάνοντας τη σκάλα να φαίνεται είτε κανονική είτε ανάποδη."
```
NEW:
```
alt="Σκάλα σε γαλάζιο χρώμα με δύο φιγούρες που κρατούν χαρτοφύλακες και βαδίζουν προς τα δεξιά, με ένα ερωτηματικό πάνω από την καθεμία"
```
Evidence: The alt named it Schröder’s stairs, but the drawing is another figure (see below).

OLD:
```
<strong>Ανεβαίνει ή κατεβαίνει;</strong>
</p>
```
NEW:
```
<strong>Όποιος βαδίζει προς τα δεξιά, ανεβαίνει ή κατεβαίνει;</strong>
</p>
```
Evidence: Question made precise: both figures walk to the right.

OLD:
```
Μην απαντήσεις πολύ γρήγορα. Συνέχισε να την παρατηρείς και ίσως, ξαφνικά, αυτό που έβλεπες ως άνοδο να μετατραπεί σε κάθοδο — χωρίς να έχει αλλάξει τίποτε στο ίδιο το σχήμα.
```
NEW:
```
Μην απαντήσεις πολύ γρήγορα. Κοίταξε πρώτα την πίσω άκρη της σκάλας, επάνω αριστερά, και μετά την μπροστινή, κάτω. Αυτό που έβλεπες ως άνοδο γίνεται κάθοδος — χωρίς να έχει αλλάξει τίποτε στο ίδιο το σχήμα.
```
Evidence: Vertices read in 55_00.jpg: back edge (220,369)→(218,320)→(283,268) …(559,70): each step goes UP to the right; front edge: every step begins with a DROP, (570,672)→(580,705), (648,683)→(656,721), (737,699)→(743,730).

OLD:
```
Η συγκεκριμένη γεωμετρική κατασκευή δεν δίνει αρκετές πληροφορίες ώστε να αποφασίσουμε με βεβαιότητα ποιο τμήμα βρίσκεται μπροστά και ποιο πίσω.
```
NEW:
```
Στην πίσω άκρη κάθε σκαλοπάτι προς τα δεξιά είναι ψηλότερα από το προηγούμενο. Στην μπροστινή άκρη κάθε σκαλοπάτι αρχίζει με μια πτώση, άρα προς τα δεξιά κατεβαίνουμε.
```
Evidence: As above.

OLD:
```
Έτσι είναι δυνατές <strong>δύο διαφορετικές ερμηνείες της ίδιας ακριβώς εικόνας</strong>. Στη μία η σκάλα φαίνεται να ανεβαίνει· στην άλλη φαίνεται να κατεβαίνει.
```
NEW:
```
Κάθε άκρη μόνη της είναι μια κανονική σκάλα. <strong>Οι δύο μαζί όμως δεν ταιριάζουν</strong>: αν τα πατήματα είναι οριζόντια, κάθε σκαλοπάτι έχει το ίδιο ύψος μπροστά και πίσω, οπότε η σκάλα δεν μπορεί να ανεβαίνει από τη μία πλευρά και να κατεβαίνει από την άλλη. Το σχήμα είναι λοιπόν ένα <strong>αδύνατο αντικείμενο</strong>.
```
Evidence: A horizontal tread has equal height at both ends, so the order of heights along the back edge and along the front edge must agree; in the drawing it is opposite. The GeoGebra thumbnail (geogebra.org/m/veysvc5e) shows the same construction.

OLD:
```
<strong>Μπορείς να κάνεις το μάτι σου να αλλάζει ανάμεσα στις δύο εικόνες;</strong><br /><br />
Ανεβαίνει → Κατεβαίνει → Ανεβαίνει...
```
NEW:
```
<strong>Η πίσω φιγούρα ανεβαίνει, η μπροστινή κατεβαίνει.</strong><br /><br />
Κι όμως βαδίζουν στην ίδια σκάλα, προς την ίδια κατεύθυνση.
```
Evidence: Seen in the picture; title of the construction: “Go up and down the stairs at the same time”.

OLD:
```
Τέτοιες εικόνες ονομάζονται <strong>αμφίσημες οπτικές ψευδαισθήσεις</strong>. Δεν πρόκειται απλώς για ένα «τρικ» του ματιού. Μας δείχνουν
```
NEW:
```
Συγγενική, αλλά διαφορετική, είναι η <strong>σκάλα του Schröder</strong> (1858): εκείνη είναι αμφίσημη εικόνα και τη βλέπουμε άλλοτε κανονική και άλλοτε ανάποδη. Τέτοιες εικόνες μάς δείχνουν
```
Evidence: https://en.wikipedia.org/wiki/Schroeder_stairs: “either as a drawing of a staircase leading from left to right downwards or the same staircase only turned upside down … Heinrich G. F. Schröder, who published it in 1858”.

OLD:
```
Όταν όμως τα ίδια γεωμετρικά στοιχεία επιτρέπουν περισσότερες από μία λογικές ερμηνείες, η αντίληψή μας μπορεί να μεταπηδά από τη μία στην άλλη.
```
NEW:
```
Όταν όμως τα μέρη ενός σχεδίου δεν ταιριάζουν μεταξύ τους, το μάτι δέχεται κάθε μέρος χωριστά και αργεί να προσέξει την αντίφαση.
```
Evidence: Follows from the correction above.

## 56 — Τρίγωνο και τετράγωνο Kanizsa: Γιατί βλέπουμε πλευρές που δεν έχουν σχεδιαστεί;
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhkz_sCRsmKFRpT2Ghz7FSD52YfA6e56P3aCxIQgw9rIKTBLLWezkb9wD-HWtp-AvsN_RCT386OsL4OJQ082nom4EWx-QnvokiOfKdtHoZo-9l8VmeXaYssKIxVbukeqd2nzpAOBrIKkTT7oG_0wHLY_58TBmbFTe8o9gyQgnGw0gGtUTxkTiEX9g-5oMc/s1366/Gemini_Generated_Image%20(52).jpeg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Δίπτυχος γεωμετρικός πίνακας οπτικής ψευδαίσθησης σε καθαρή, συμμετρική σύνθεση υψηλής αντίθεσης. Στο αριστερό τμήμα, σε απαλό κρεμ φόντο, τρεις ομάδες ομόκεντρων μαύρων κύκλων σχηματίζουν με τις διακοπές τους την αντιληπτική εντύπωση ενός λευκού ισόπλευρου τριγώνου στο κέντρο, ενώ στο δεξί τμήμα, σε βαθύ μαύρο φόντο, τέσσερις ομάδες ομόκεντρων λευκών κύκλων στις γωνίες δημιουργούν την ψευδαίσθηση ενός σκοτεινού τετραγώνου στο κέντρο." border="0" data-original-height="704" data-original-width="1366" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhkz_sCRsmKFRpT2Ghz7FSD52YfA6e56P3aCxIQgw9rIKTBLLWezkb9wD-HWtp-AvsN_RCT386OsL4OJQ082nom4EWx-QnvokiOfKdtHoZo-9l8VmeXaYssKIxVbukeqd2nzpAOBrIKkTT7oG_0wHLY_58TBmbFTe8o9gyQgnGw0gGtUTxkTiEX9g-5oMc/s1600/Gemini_Generated_Image%20(52).jpeg" /></a></div>
```
NEW:
```
<div style="text-align: center;"><svg viewBox="0 0 700 340" role="img" aria-label="Αριστερά τρεις ομάδες ομόκεντρων τόξων σε λευκό φόντο, δεξιά τέσσερις ομάδες ομόκεντρων τόξων σε μαύρο φόντο" style="width: 100%; max-width: 700px; height: auto;" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="345" height="340" fill="#ffffff" stroke="#b0bec5"></rect>
<rect x="355" y="0" width="345" height="340" fill="#111111"></rect>
<path d="M166.50 98.39A12 12 0 1 1 178.50 98.39M161.50 107.05A22 22 0 1 1 183.50 107.05M156.50 115.71A32 32 0 1 1 188.50 115.71M151.50 124.37A42 42 0 1 1 193.50 124.37M146.50 133.03A52 52 0 1 1 198.50 133.03M141.50 141.69A62 62 0 1 1 203.50 141.69M136.50 150.35A72 72 0 1 1 208.50 150.35M261.50 242.15A12 12 0 1 1 255.50 252.54M256.50 233.49A22 22 0 1 1 245.50 252.54M251.50 224.83A32 32 0 1 1 235.50 252.54M246.50 216.17A42 42 0 1 1 225.50 252.54M241.50 207.51A52 52 0 1 1 215.50 252.54M236.50 198.85A62 62 0 1 1 205.50 252.54M231.50 190.19A72 72 0 1 1 195.50 252.54M89.50 252.54A12 12 0 1 1 83.50 242.15M99.50 252.54A22 22 0 1 1 88.50 233.49M109.50 252.54A32 32 0 1 1 93.50 224.83M119.50 252.54A42 42 0 1 1 98.50 216.17M129.50 252.54A52 52 0 1 1 103.50 207.51M139.50 252.54A62 62 0 1 1 108.50 198.85M149.50 252.54A72 72 0 1 1 113.50 190.19" fill="none" stroke="#111111" stroke-width="3"></path>
<path d="M442.50 97.00A12 12 0 1 1 454.50 85.00M442.50 107.00A22 22 0 1 1 464.50 85.00M442.50 117.00A32 32 0 1 1 474.50 85.00M442.50 127.00A42 42 0 1 1 484.50 85.00M442.50 137.00A52 52 0 1 1 494.50 85.00M442.50 147.00A62 62 0 1 1 504.50 85.00M442.50 157.00A72 72 0 1 1 514.50 85.00M600.50 85.00A12 12 0 1 1 612.50 97.00M590.50 85.00A22 22 0 1 1 612.50 107.00M580.50 85.00A32 32 0 1 1 612.50 117.00M570.50 85.00A42 42 0 1 1 612.50 127.00M560.50 85.00A52 52 0 1 1 612.50 137.00M550.50 85.00A62 62 0 1 1 612.50 147.00M540.50 85.00A72 72 0 1 1 612.50 157.00M612.50 243.00A12 12 0 1 1 600.50 255.00M612.50 233.00A22 22 0 1 1 590.50 255.00M612.50 223.00A32 32 0 1 1 580.50 255.00M612.50 213.00A42 42 0 1 1 570.50 255.00M612.50 203.00A52 52 0 1 1 560.50 255.00M612.50 193.00A62 62 0 1 1 550.50 255.00M612.50 183.00A72 72 0 1 1 540.50 255.00M454.50 255.00A12 12 0 1 1 442.50 243.00M464.50 255.00A22 22 0 1 1 442.50 233.00M474.50 255.00A32 32 0 1 1 442.50 223.00M484.50 255.00A42 42 0 1 1 442.50 213.00M494.50 255.00A52 52 0 1 1 442.50 203.00M504.50 255.00A62 62 0 1 1 442.50 193.00M514.50 255.00A72 72 0 1 1 442.50 183.00" fill="none" stroke="#ffffff" stroke-width="3"></path>
</svg></div>
```
Evidence: AI picture 56_00: inside of the triangle RGB (255,255,255), background around it (251,247,236): the triangle is really painted in another colour with a visible edge, against the text (“no side has been drawn”, “same shade”). Replaced by an exact inline SVG: equilateral triangle of side 190 and square of side 170 whose vertices are the centres of 7 concentric arcs of 300° and 270°; one background colour per panel, no side drawn. Rendered in Chromium and checked.

OLD:
```
Παρατηρήστε προσεκτικά την παρακάτω εικόνα.
```
NEW:
```
Παρατηρήστε προσεκτικά την παραπάνω εικόνα.
```
Evidence: The picture stands above the text.

OLD:
```
που παρουσίασε το 1955 το περίφημο τρίγωνο Kanizsa.
```
NEW:
```
που παρουσίασε το 1955 το τρίγωνο Kanizsa.
```
Evidence: 1955 confirmed: Kanizsa G., “Margini quasi-percettivi in campi con stimolazione omogenea”, Rivista di Psicologia 49(1), 7–30 (reference list of https://www.illusionsindex.org/i/kanizsa-triangle). Hype word removed.

OLD:
```
<!--ΕΔΩ ΤΟΠΟΘΕΤΗΣΤΕ ΤΗΝ ΕΙΚΟΝΑ-->

```
NEW:
```

```
Evidence: Instruction to the author.

## TITLE 38: Τι είναι το μοτίβο μουαρέ και πώς υπολογίζεται η απόσταση των ζωνών του
## TITLE 39: Ζευγάρι σε πικνίκ ή πορτρέτο του Einstein; Η διπλή εικόνα του Gianni Sarcone
## TITLE 40: Το βάζο του Rubin: Βλέπετε ένα μαύρο βάζο ή δύο λευκά πρόσωπα;
## TITLE 41: Οι πράσινοι δίσκοι του Kitaoka: Γυρίζουν οι τέσσερις δακτύλιοι ή είναι ακίνητοι;
## TITLE 42: Ευθείες ακμές που φαίνονται καμπύλες σε σχέδιο με πράσινα οκτάγωνα
## TITLE 43: Κρατήρας με λάβα μέσα σε ορυχείο: Τι είναι ζωγραφιά και τι αληθινός βράχος;
## TITLE 44: Πράσινα οκτάγωνα και μαύρα τετράγωνα: Είναι ευθείες οι γραμμές που κυματίζουν;
## TITLE 45: Μπλε ζώνες της Victoria Skye: Γέρνουν ή είναι παράλληλες;
## TITLE 46: Ψευδαίσθηση Müller-Lyer: Ποιο τμήμα είναι μεγαλύτερο; Η κινούμενη εκδοχή του Sarcone
## TITLE 47: Το ψηλό καπέλο του Luckiesh (1922): Είναι μεγαλύτερο το ύψος ή το πλάτος του;
## TITLE 48: Προσαρμογή αριθμητικότητας: Ποιος κύκλος έχει περισσότερες κουκκίδες;
## TITLE 49: Δακτύλιος του Koffka: Έχει το ίδιο γκρι στο πάνω και στο κάτω μισό;
## TITLE 50: Ψευδαίσθηση Oppel–Kundt: Ποιο τμήμα είναι μεγαλύτερο, το γεμάτο ή το άδειο;
## TITLE 51: Ψευδαίσθηση Anstis: Κινούνται με την ίδια ταχύτητα το μπλε και το κίτρινο ορθογώνιο;
## TITLE 52: Σημαία του Καναδά και βάζο του Rubin: Φύλλο σφενδάμου ή δύο πρόσωπα;
## TITLE 53: Ψευδαίσθηση Asahi: Είναι το κέντρο της εικόνας πιο φωτεινό από το φόντο;
## TITLE 54: Κρυμμένος αριθμός: Τι γράφει μέσα στον ρόμβο με τις ασπρόμαυρες ρίγες;
## TITLE 55: Ανεβαίνουν ή κατεβαίνουν τη σκάλα; Ένα αδύνατο σχήμα στο GeoGebra
## TITLE 56: Τρίγωνο και τετράγωνο Kanizsa: Γιατί βλέπουμε πλευρές που δεν έχουν σχεδιαστεί;

## IMG 46: picture 46_00 (yellowish, “Müller-Lyer Illusion”) shows really unequal segments (139 and 331 px); removed by an edit. The other two pictures are right.
## IMG 56: AI picture with a triangle painted in a different white (255,255,255 on 251,247,236); replaced by an exact inline SVG by an edit.

## UNVERIFIED
- 39: the title «Einstein Confusion» of the picture. Searched the web twice (Sarcone + Einstein + couple/picnic; exact phrase) and giannisarcone.com (behind a verification page): nothing. The signature “G. SARCONE” is legible in the picture, so the existing credit stays.
- 43: the place. A search result lists a 3D picture of Edgar Müller “in the tufa open pit mine Mendig” on metanamorph.com; the page answered 503, so the text says only “υπαίθριο ορυχείο τόφου” (Futility Closet).
- 44: the author of the drawing; neither the file nor its source page (Futility Closet, 14 Sept 2025) names one.

## NOTES
- 52: the picture is an edited flag: thin grey faces have been drawn in the white field; now said in the text. The leaf is a slightly stylised copy.
- 55: the AI picture follows the GeoGebra construction of D. Mentrard (compared with the thumbnail) and shows its point; the drawing of the front steps is a little irregular (colours of treads and risers alternate wrongly there), kept. The old alt called it Schröder’s stairs, which it is not. GeoGebra link alive (200).
- 45 and il3#5: same drawing of Victoria Skye; 45 stays (GIF with the moving frame), agreed in il_dup.txt. 40, 52, 56, 47 against il1#13, il1#55, il1#33, il1#0, il3#33: different drawings, no duplicates.
- 45, 47, 49: Math Chaser and Portify banners left as they are.
- 48: the upper right circle has 99 separable dots by script (Wikipedia: 100); the text says «περίπου 100».

## DESC
- 38: Πώς σχηματίζονται οι ζώνες μουαρέ όταν δύο πλέγματα επικαλύπτονται, οι τύποι για την απόστασή τους, παραδείγματα, χρήσεις και τρόποι αποφυγής.
- 39: Μια εικόνα με την υπογραφή του Sarcone που από κοντά δείχνει ένα ζευγάρι σε κουβέρτα και από μακριά ένα πολύ γνωστό πρόσωπο.
- 40: Η κλασική αμφίσημη εικόνα του Δανού ψυχολόγου Edgar Rubin και η σχέση μορφής και φόντου που την εξηγεί.
- 41: Τέσσερις δακτύλιοι από πράσινους δίσκους σε μοβ φόντο που μοιάζουν να κινούνται, και η πιθανότερη εξήγηση του φαινομένου.
- 42: Ένα σχέδιο με πράσινα οκτάγωνα του οποίου οι ακμές φαίνονται καμπύλες και κεκλιμένες.
- 43: Φωτογραφία από ορυχείο τόφου με το έργο του Edgar Müller, και πώς η αναμόρφωση δημιουργεί την εντύπωση του βάθους.
- 44: Σχέδιο με οκτάγωνα και μικρά μαύρα τετράγωνα που μοιάζει να κυματίζει, με εξήγηση στα ελληνικά και στα αγγλικά.
- 45: Κινούμενη εικόνα που ελέγχει αν οι μπλε ζώνες στο σχέδιο της Victoria Skye γέρνουν, και ο ρόλος που παίζουν τα μικρά τετραγωνάκια.
- 46: Η ψευδαίσθηση που περιέγραψε ο Müller-Lyer το 1889, η κινούμενη εκδοχή του Sarcone και το πείραμα με την αφή σε τυφλούς.
- 47: Το σχέδιο του καπέλου από το βιβλίο Visual Illusions του Luckiesh, οι μετρήσεις του και ένα απλό πείραμα με τρία σημεία.
- 48: Ένα πείραμα 30 δευτερολέπτων για την αίσθηση του πλήθους, που περιέγραψαν το 2008 οι Burr και Ross.
- 49: Τρεις εκδοχές ενός γκρι δακτυλίου σε λευκό και μαύρο φόντο και το φαινόμενο που περιγράφει ο Kurt Koffka στο βιβλίο του 1935.
- 50: Διαστήματα με γραμμές και διαστήματα κενά: η ψευδαίσθηση που μελέτησαν τον 19ο αιώνα οι φυσικοί Oppel και Kundt.
- 51: Δύο ορθογώνια κινούνται πάνω σε ασπρόμαυρες ρίγες και μοιάζουν να βηματίζουν: ο ρόλος της αντίθεσης στην αντιληπτή ταχύτητα.
- 52: Η σχέση μορφής και φόντου στο βάζο του Rubin και τα δύο προφίλ που θυμίζει το λευκό μέρος της καναδικής σημαίας.
- 53: Πέταλα με διαβάθμιση από το μαύρο στο κίτρινο, η λάμψη που φαίνεται στο κέντρο και τα πειράματα με την κόρη του ματιού.
- 54: Ένας αριθμός γραμμένος με γκρι κρύβεται ανάμεσα σε διαγώνιες ρίγες. Συμβουλές για να τον βρείτε και η απάντηση.
- 55: Δύο φιγούρες βαδίζουν στην ίδια σκάλα προς την ίδια κατεύθυνση: τι δεν ταιριάζει στην κατασκευή του Daniel Mentrard στο GeoGebra.
- 56: Ομόκεντρα τόξα που μας κάνουν να βλέπουμε ένα τρίγωνο και ένα τετράγωνο: τα ψευδαισθητικά περιγράμματα και ο Gaetano Kanizsa.
