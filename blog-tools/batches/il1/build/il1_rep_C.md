## 38 — Καμπυλωμένο πλαίσιο
OLD:
```
Όλα τα ζάρια είναι τετράγωνα. Η σύνθεση τους, όμως, έχει ένα κυματισμό.<br />
```
NEW:
```
Το πλαίσιο αποτελείται από ασπρόμαυρα τετράγωνα πλακίδια, σαν ζάρια, με μικρά τετραγωνάκια μέσα τους. Κοιτάξτε τις πλευρές του λευκού τετραγώνου στο κέντρο: είναι ευθείες ή καμπυλώνουν;<br />
```
Evidence: the old text says the composition "has a ripple", which is only apparent; see the measurement below
OLD:
```
alt="Straight Dice"
```
NEW:
```
alt="Πλαίσιο από ασπρόμαυρα τετράγωνα πλακίδια με μικρά τετραγωνάκια, γύρω από λευκό κέντρο"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Είναι ευθείες. Στην εικόνα των 333 × 333 pixels μετρήσαμε τη θέση κάθε πλευράς του λευκού τετραγώνου σε 220 διαδοχικά σημεία: δεν μετακινείται ούτε κατά ένα pixel. Και τα πλακίδια είναι τετράγωνα.<br />Την καμπύλωση την προκαλούν τα μικρά τετραγωνάκια στις γωνίες των πλακιδίων, που αλλάζουν θέση από τη μία μεριά στην άλλη. Αν καλύψετε με ένα χαρτί τα πλακίδια κατά μήκος μιας πλευράς, η ακμή ισιώνει.</div>
</details>
</article>
```
Evidence: PIL: inner edges L=51, R=281, T=51, B=281 constant at all 220 sampled rows/columns; https://brainden.com/line-illusions.htm "Straight Dice All the dice are perfect squares. Switching of black and white color is just tricking us into seeing bent lines although all the lines are straight."

## 39 — Ρόδα λούνα παρκ
OLD:
```
alt="▪ Κινούμενη (;) ρόδα"
```
NEW:
```
alt="Ρόδα λούνα παρκ με μοβ δίσκους στις άκρες των ακτίνων, σε κίτρινο φόντο"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Αφήστε το βλέμμα σας να περιπλανηθεί στην εικόνα, χωρίς να καρφωθεί σε ένα σημείο. Γυρίζει η ρόδα;</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Όχι. Είναι μία ακίνητη εικόνα με 26 ακτίνες, και σε κάθε άκρη τους ένας δίσκος. Κάθε δίσκος έχει λευκό χείλος από τη μία μεριά και σκούρα σκιά από την άλλη, με τη διάταξη αυτή να στρέφεται γύρω από το κέντρο.<br />Τέτοιες διαβαθμίσεις από το σκούρο στο ανοιχτό δίνουν εντύπωση κίνησης, κυρίως στην περιφέρεια του οπτικού πεδίου. Το φαινόμενο λέγεται περιφερειακή ολίσθηση (peripheral drift) και το περιέγραψαν το 1999 οι Faubert και Herbert. Αν κοιτάξετε σταθερά έναν δίσκο, εκείνος σταματά.</div>
</details>
</article>
```
Evidence: image is a single-frame PNG (n_frames=1); discs counted on the enlarged picture: top 1 + bottom 1 + 12 right + 12 left = 26. https://en.wikipedia.org/wiki/Peripheral_drift_illusion: "This illusion was first described by Faubert and Herbert (1999), although a similar effect called the escalator illusion was reported by Fraser and Wilcox (1979)". https://brainden.com/eye-illusions.htm "Ferris Wheel ... there is nothing moving on this ferris wheel"

## 40 — Μπλε λωρίδες
OLD:
```
Kι όμως είναι!<br />
```
NEW:
```
Σκεφτείτε το πριν ανοίξετε την απάντηση.<br />
```
Evidence: the answer was given in the question line (and K was Latin); it moves into the details
OLD:
```
alt="Cafe Wall Variation"
```
NEW:
```
alt="Τέσσερις μπλε λωρίδες ανάμεσα σε σειρές από μαύρα τετράγωνα με μικρούς ρόμβους στις γωνίες"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Ναι, είναι παράλληλες. Στην εικόνα οι λωρίδες πιάνουν τις γραμμές 49–92, 148–192, 248–291 και 347–391 (σε pixels), με τα ίδια όρια από τη μία άκρη ως την άλλη: δεν υπάρχει καμία κλίση.<br />Η εικόνα είναι παραλλαγή της ψευδαίσθησης του τοίχου του καφενείου (café wall). Μια μορφή της περιέγραψε ο Hugo Münsterberg το 1894 και το σημερινό όνομα το έδωσε ο Richard Gregory το 1973, από τα πλακάκια ενός καφέ στο Μπρίστολ. Τις κλίσεις εδώ τις προκαλούν οι μικροί ασπρόμαυροι ρόμβοι στις γωνίες.</div>
</details>
</article>
```
Evidence: PIL: straight edges of the blue bands at rows 49/92, 148(149)/191(192), 248/291, 347/390(391), the same at x=15 and in the whole width. Wikipedia Café wall illusion: "A version of the illusion was first described by Hugo Münsterberg in 1894 ... under its current name in 1973 by Richard Gregory"; https://en.wikipedia.org/wiki/Caf%C3%A9_wall_illusion. https://brainden.com/line-illusions.htm "Cafe Wall Variation. Are the lines made out of the blue squares parallel? You bet they are."

## 41 — Floating Star
OLD:
```
Κινείται;<br />
```
NEW:
```
Κινείται το αστέρι; Μετακινήστε αργά το βλέμμα σας πάνω στην εικόνα.<br />
```
Evidence: clearer question
OLD:
```
alt="▪ Αστέρι"
```
NEW:
```
alt="Πράσινο αστέρι με πέντε ακτίνες μέσα σε τυχαίο μοτίβο από πορτοκαλί και μπλε κηλίδες"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Όχι, η εικόνα είναι ακίνητη. Λέγεται «Floating Star», έχει την υπογραφή «© Kaia Nao» και ήταν στους φιναλίστ του διαγωνισμού Best Illusion of the Year το 2012.<br />Στηρίζεται στο φαινόμενο της περιφερειακής ολίσθησης (peripheral drift): κάθε κηλίδα έχει λευκή άκρη από τη μία μεριά και μαύρη από την άλλη, και το μάτι ερμηνεύει τέτοιες διαβαθμίσεις ως κίνηση. Η καινούργια ιδέα είναι ότι οι κηλίδες δεν σχηματίζουν κανονικό μοτίβο, αλλά τυχαίο.</div>
</details>
</article>
```
Evidence: signature in the lower left corner of the picture; http://illusionoftheyear.com/2012/05/floating-star/ : "Floating Star, Kaia Nao (© 2012 Kaia Nao). The peripheral drift effect is applied to a random pattern to give the illusion of motion in different areas of an underlying figure, in this case a star"; the image address is /finalists_2012/nao/; JPEG, one frame

## 42 — Αδύνατο Ε
OLD:
```
alt="▪ Αδύνατο $E$"
```
NEW:
```
alt="Γαλάζιο γράμμα Ε ξαπλωμένο στο επίπεδο, με μια μακριά διαγώνια δοκό πάνω στα σκέλη του"
```
Evidence: raw LaTeX in alt
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Ένα γράμμα Ε είναι ξαπλωμένο στο τραπέζι και μια μακριά δοκός το διασχίζει διαγώνια. Μπορεί να φτιαχτεί αυτή η κατασκευή;</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Όχι όπως φαίνεται. Ακολουθήστε τη δοκό: στο πάνω και στο κάτω σκέλος του Ε περνά από πάνω τους και τα κρύβει, άρα βρίσκεται ψηλότερα. Στο μεσαίο σκέλος όμως δεν υπάρχει καμία γραμμή που να τα χωρίζει: η επιφάνειά του συνεχίζεται στην επιφάνεια της δοκού, άρα είναι στο ίδιο ύψος. Τα τρία σκέλη ανήκουν στην ίδια επίπεδη πλάκα, οπότε οι δύο πληροφορίες δεν συμβιβάζονται.<br />Κάθε κομμάτι της εικόνας είναι σωστό μόνο του· το σύνολο είναι ένα αδύνατο αντικείμενο. Πρωτοπόρος τέτοιων σχεδίων θεωρείται ο Σουηδός Oscar Reutersvärd, με το αδύνατο τρίγωνό του το 1934.</div>
</details>
</article>
```
Evidence: enlarged picture: the bar edge line is drawn over the upper arm and over the lower arm, but is missing between y=178 and y=222, where the middle arm joins it. https://en.wikipedia.org/wiki/Impossible_object: "Swedish artist Oscar Reutersvärd was one of the first to deliberately design many impossible objects. He has been called the father of impossible figures"; "In 1934, he drew the Penrose triangle"

## 43 — Πορτοκαλί ορθογώνια
OLD:
```
Ίδιο χρώμα πορτοκαλί;<br />
```
NEW:
```
Έχουν το ίδιο πορτοκαλί χρώμα τα τρία ορθογώνια αριστερά και τα τρία δεξιά;<br />
```
Evidence: clearer question
OLD:
```
alt="▪ Πορτοκαλί"
```
NEW:
```
alt="Πράσινες και λευκές οριζόντιες λωρίδες με τρία πορτοκαλί ορθογώνια αριστερά και τρία δεξιά"
```
Evidence: the picture, viewed
OLD:
```
H Απάντηση <br />
```
NEW:
```
<details style="text-align:left;"><summary>Απάντηση</summary>
```
Evidence: Latin H; the answer goes into details (closed by the last edit of this post)
OLD:
```
alt="▪ Πορτοκαλί - Εικόνα 2"
```
NEW:
```
alt="Τα πορτοκαλί ορθογώνια χωρίς τις λωρίδες, μερικά κολλημένα μεταξύ τους"
```
Evidence: the picture, viewed
OLD:
```
</div>
</article>
```
NEW:
```
<div>Ναι. Και τα έξι έχουν το ίδιο χρώμα, RGB (254, 153, 51), και το ίδιο μέγεθος. Στη δεύτερη εικόνα οι λωρίδες έχουν αφαιρεθεί: όταν δύο ορθογώνια ακουμπούν, δεν φαίνεται καμία διαφορά.<br />Είναι η ψευδαίσθηση Munker–White. Ο H. Munker μελέτησε τα έγχρωμα πλέγματα το 1970 και ο Michael White την ασπρόμαυρη εκδοχή το 1979. Κάθε ορθογώνιο παίρνει κάτι από το χρώμα των λωρίδων που το ακουμπούν από πάνω και από κάτω: αριστερά είναι λευκές και το πορτοκαλί φαίνεται πιο ανοιχτό, δεξιά είναι πράσινες και φαίνεται πιο σκούρο.</div></details></div>
</article>
```
Evidence: PIL: all six rectangles in the first picture have RGB (254,153,51) at their centres and size 143 × 49–50 px. https://en.wikipedia.org/wiki/White%27s_illusion: "The brightness of the gray rectangles appears to be closer to the brightness of the top and bottom bordering stripes ... when the horizontal stripes have different colors; this is known as the Munker–White illusion or the Munker illusion". https://michaelbach.de/ot/col-Munker/index.html : "Munker H (1970) Farbige Gitter"; "The keyword here is assimilation"; https://michaelbach.de/ot/lum-white/index.html : "White M (1979) A new effect on perceived lightness"

## 44 — Λέξη LIFT
OLD:
```
alt="▪ Τι βλέπετε;"
```
NEW:
```
alt="Πέντε ακανόνιστα μαύρα σχήματα στη σειρά, σε λευκό φόντο"
```
Evidence: the picture, viewed
OLD:
```
Η Απάντηση<br />
```
NEW:
```
<div style="text-align:left;">Τι βλέπετε; Τα πέντε μαύρα σχήματα μοιάζουν τυχαία, όμως κρύβουν μια αγγλική λέξη με τέσσερα γράμματα.</div>
<details style="text-align:left;"><summary>Απάντηση</summary>
```
Evidence: question in words; answer hidden (closed by the last edit)
OLD:
```
alt="▪ Τι βλέπετε; - Εικόνα 2"
```
NEW:
```
alt="Η ίδια εικόνα με δύο μαύρες λωρίδες πάνω και κάτω, ώστε να διαβάζονται τα λευκά γράμματα"
```
Evidence: the picture, viewed
OLD:
```
</div>
</article>
```
NEW:
```
<div>Γράφει LIFT (ανελκυστήρας), με λευκά γράμματα. Τα γράμματα είναι τα κενά ανάμεσα στα μαύρα σχήματα. Στη δεύτερη εικόνα δύο λεπτές μαύρες γραμμές, πάνω και κάτω, κλείνουν το πλαίσιο και η λέξη εμφανίζεται αμέσως.<br />Το μάτι ξεχωρίζει συνήθως μια μορφή από το φόντο της. Εδώ παίρνει τα μαύρα κομμάτια για μορφή και το λευκό για φόντο, ενώ ισχύει το αντίθετο. Τη σχέση μορφής και φόντου μελέτησε ο Δανός ψυχολόγος Edgar Rubin το 1915.</div></details></div>
</article>
```
Evidence: read in the pictures (second one viewed: white LIFT between two black borders). https://en.wikipedia.org/wiki/Rubin_vase: "Rubin presented in his doctoral thesis (1915) a detailed description of the visual figure-ground relationship"

## 45 — Δύο πρόσωπα
OLD:
```
Βλέπετε δύο πρόσωπα;<br />
```
NEW:
```
Βλέπετε δύο πρόσωπα; Το ένα είναι νεανικό, το άλλο ανήκει σε έναν ηλικιωμένο με μουστάκι.<br />
```
Evidence: found in the picture
OLD:
```
alt="▪ Δύο πρόσωπα"
```
NEW:
```
alt="Σκίτσο με λίγες μαύρες γραμμές: ένα κεφάλι με σηκωμένα μαλλιά πάνω από δύο ώμους"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div><b>Το νεανικό πρόσωπο</b> κοιτάζει αριστερά, γυρισμένο λίγο από την άλλη μεριά. Στο αριστερό περίγραμμα φαίνονται οι βλεφαρίδες, η άκρη της μύτης και το πιγούνι· το αυτί είναι στη μέση.<br /><b>Ο ηλικιωμένος</b> σκύβει προς τα κάτω δεξιά. Η στρογγυλή μύτη του είναι κάτω δεξιά, ακριβώς από κάτω της το μουστάκι και μετά το κάτω χείλος. Το αυτί του νέου γίνεται το μάτι του.<br />Οι ίδιες γραμμές ανήκουν και στα δύο πρόσωπα, και τα βλέπουμε εναλλάξ. Το σκίτσο ανήκει στην ίδια οικογένεια με το «Η γυναίκα μου και η πεθερά μου», που είναι γνωστό από μια γερμανική κάρτα του 1888.</div>
</details>
</article>
```
Evidence: located on the enlarged drawing (640×423): lashes (265,175), nose tip (257,210), chin (262,315), ear (362,185); bulb nose (440,320), moustache (420,365), lower lip (430,395). https://mathworld.wolfram.com/YoungGirl-OldWomanIllusion.html : "An anonymous German postcard from 1888 depicts the image in its earliest known form"; the same page lists "Botwinick, J. Husband and Father-in-Law: A Reversible Figure, 1961"

## 46 — Μπάλες σε ισομετρικό σχέδιο
OLD:
```
Οι δύο μπάλες βρίσκονται στο ίδιο επιπεδο;
```
NEW:
```
Οι δύο μπάλες βρίσκονται στο ίδιο επίπεδο;
```
Evidence: missing accent (the word in the picture question)
OLD:
```
alt="▪Συνεπίπεδες;"
```
NEW:
```
alt="Διάδρομος από πλακίδια και δύο κύβους σε ισομετρικό σχέδιο, με μια κόκκινη και μια μπλε μπάλα στις άκρες του"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Όχι. Ξεκινήστε από την κόκκινη μπάλα και ακολουθήστε τον διάδρομο: στη στροφή ανεβαίνει έναν κύβο και αμέσως μετά άλλον έναν, και συνεχίζει οριζόντια ως την μπλε μπάλα. Άρα η μπλε μπάλα είναι ψηλότερα κατά δύο ακμές κύβου.<br />Η εικόνα ξεγελά επειδή είναι ισομετρική προβολή: τα αντικείμενα δεν μικραίνουν με την απόσταση, οπότε το «πιο ψηλά» και το «πιο μακριά» σχεδιάζονται με τον ίδιο τρόπο. Αν ο διάδρομος της μπλε μπάλας είχε ένα πλακίδιο ακόμη, θα έμοιαζε να ακουμπά στο πλακίδιο της κόκκινης.<br />Το σχέδιο είναι των Algr και Icey από τη Wikipedia (2006, άδεια CC BY-SA 3.0).</div>
</details>
</article>
```
Evidence: coordinates on the picture: tile steps (79, ±45.7) px, cube edge 91 px; red tile (85,228) + 4 steps + 2 steps + 2 cube heights = (559,137) = top of the light cube; then 2 steps back and 2 steps left = (243,137) = blue tile. https://en.wikipedia.org/wiki/File:IsometricFlaw.png : "The blue figure is two levels above the red one, but this can't be seen locally. If the pier that the blue figure is on were extended by one square, it would align perfectly with the square the red figure is on "; the sphere version is https://commons.wikimedia.org/wiki/File:IsometricFlaw_2.svg : "The blue sphere is two levels above the red one", date 2006-08-16, original by Algr, "Recreated ... and vectorised by Icey", license "Cc-by-sa-3.0-migrated"

## 47 — Αγκαθωτή σφαίρα
OLD:
```
alt="▪ Τι βλέπετε;"
```
NEW:
```
alt="Δώδεκα μαύρα μυτερά σχήματα γύρω από ένα κενό, σε λευκό φόντο"
```
Evidence: the picture, viewed; 12 spikes counted
OLD:
```
Η Απάντηση<br />
```
NEW:
```
<div style="text-align:left;">Τι βλέπετε στη μέση, εκεί όπου δεν υπάρχει κανένα σχέδιο;</div>
<details style="text-align:left;"><summary>Απάντηση</summary>
```
Evidence: question in words; answer hidden (closed by the last edit)
OLD:
```
alt="▪ Τι βλέπετε; - Εικόνα 2"
```
NEW:
```
alt="Τα ίδια μαύρα αγκάθια με το κενό χρωματισμένο γαλάζιο"
```
Evidence: the picture, viewed
OLD:
```
</div>
</article>
```
NEW:
```
<div>Μια σφαίρα με αγκάθια, σαν αχινό. Η πρώτη εικόνα έχει μόνο δώδεκα μαύρα σχήματα: το περίγραμμα της σφαίρας δεν υπάρχει πουθενά. Στη δεύτερη εικόνα το κενό έχει βαφτεί γαλάζιο.<br />Τέσσερα αγκάθια έχουν στρογγυλεμένη βάση και μοιάζουν να βγαίνουν προς το μέρος μας. Τα υπόλοιπα οκτώ έχουν βάση κομμένη προς τα μέσα, σαν να τα κρύβει η σφαίρα. Από αυτές τις ενδείξεις ο εγκέφαλος συμπληρώνει το στερεό. Τα όρια που βλέπουμε χωρίς να είναι σχεδιασμένα λέγονται απατηλά περιγράμματα, όπως στο τρίγωνο Kanizsa.</div></details></div>
</article>
```
Evidence: spikes counted in both pictures: 12, of which 4 with a rounded base (top, upper left, lower left, lower right). https://en.wikipedia.org/wiki/Gestalt_psychology : "Reification: the mind fills in spatial information that is not explicitly present in the stimulus, such as the hidden triangle in A or the sphere in C ... Reification can be explained by progress in the study of illusory contours"

## 48 — Αδύνατα ράφια
OLD:
```
alt="▪ Αδύνατη διακόσμηση"
```
NEW:
```
alt="Μπλε κατασκευή με οριζόντιες δοκούς σε διαφορετικά ύψη και μια κάθετη πράσινη κολόνα δεξιά"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Κοιτάξτε πρώτα τη δεξιά πλευρά και μετά την αριστερή. Σε πόσα ύψη βρίσκονται οι μπλε επιφάνειες;</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Δεξιά φαίνονται τρία διαφορετικά ύψη: η κολόνα πατά στην κάτω δοκό, συνεχίζει πάνω από τη μεσαία και στηρίζει την επάνω. Αριστερά όμως οι τρεις δοκοί ενώνονται σε μία συνεχή μπλε επιφάνεια, χωρίς κανένα σκαλοπάτι, άρα θα έπρεπε να βρίσκονται όλες στο ίδιο ύψος.<br />Κάθε πλευρά είναι λογική μόνη της, όμως οι δύο μαζί δεν γίνονται. Είναι ένα αδύνατο αντικείμενο, της ίδιας οικογένειας με το τρίγωνο και τις σκάλες που δημοσίευσαν ο Lionel και ο Roger Penrose το 1958.</div>
</details>
</article>
```
Evidence: enlarged picture: the top blue face runs without any edge line from the lower bar through (230,478) to the middle bar and on to the top bar, while the vertical plate at the right stands on the lower bar, passes the middle one and carries the upper one. https://en.wikipedia.org/wiki/Impossible_object : "The article was published in 1958 ... illustrated with the Penrose triangle and Penrose stairs"

## 49 — Τρία αυτοκίνητα
OLD:
```
Είναι τα τρία αυτοκίνητα ίδιου μεγέθους;<br />
```
NEW:
```
Έχουν τα τρία αυτοκίνητα το ίδιο μέγεθος στην εικόνα;<br />
```
Evidence: precise question: the size on the picture is meant
OLD:
```
alt="▪ Ίδια"
```
NEW:
```
alt="Τρία μαύρα αυτοκίνητα παρκαρισμένα διαγώνια σε δρόμο με γρασίδι και σπίτια"
```
Evidence: the picture, viewed
OLD:
```
H Απάντηση<br />
```
NEW:
```
<details style="text-align:left;"><summary>Απάντηση</summary>
```
Evidence: Latin H; answer hidden (closed by the last edit)
OLD:
```
alt="▪ Ίδια - Εικόνα 2"
```
NEW:
```
alt="Τα τρία αυτοκίνητα χωρίς φόντο, ανάμεσα σε δύο παράλληλες κόκκινες γραμμές"
```
Evidence: the picture, viewed
OLD:
```
</div>
</article>
```
NEW:
```
<div>Ναι. Είναι το ίδιο αυτοκίνητο, αντιγραμμένο τρεις φορές στη φωτογραφία. Συγκρίναμε τα τρία αντίγραφα: ταιριάζουν καλύτερα χωρίς καμία μεγέθυνση ή σμίκρυνση, και το καθένα απέχει από το επόμενο 63 pixels σε ύψος. Στη δεύτερη εικόνα οι κόκκινες γραμμές που τα περικλείουν είναι παράλληλες.<br />Ο δρόμος και τα σπίτια δείχνουν βάθος. Το πίσω αυτοκίνητο φαίνεται πιο μακριά, οπότε στην εικόνα θα έπρεπε να είναι μικρότερο. Αφού δεν είναι, ο εγκέφαλος το κρίνει μεγαλύτερο. Στην ίδια ιδέα στηρίζεται η ψευδαίσθηση Ponzo.</div></details></div>
</article>
```
Evidence: template matching (175×130 px part of the front car, scales 0.90–1.10): best correlation at scale 1.00 for both others (0.94 middle, 0.91 back; next best 0.87 and 0.84 at 0.95), positions (395,250), (203,187), (17,124): vertical steps 63 and 63. https://michaelbach.de/ot/sze-sizeConstancy/ : "a variant of the Ponzo Illusion ... I inserted 3 identical car images. Because they are not perspectively distorted, but our brain assumes they are ... the cars grow in size"

## 50 — Πλέγμα Hermann
OLD:
```
Αναβοσβήνουν γκρίζες τελίτσες στις διασταυρώσεις;<br />
```
NEW:
```
Αναβοσβήνουν γκρίζες κηλίδες στις διασταυρώσεις των μαύρων λωρίδων; Κοιτάξτε μετά κατευθείαν μία από αυτές.<br />
```
Evidence: clearer question
OLD:
```
alt="▪Διασταυρώσεις"
```
NEW:
```
alt="Λευκά τετράγωνα σε 4 σειρές και 6 στήλες, χωρισμένα με μαύρες λωρίδες"
```
Evidence: the picture, viewed; 4 × 6 squares
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Δεν υπάρχουν κηλίδες. Η εικόνα έχει 24 λευκά τετράγωνα και 15 εσωτερικές διασταυρώσεις, και σε όλες το χρώμα είναι το ίδιο καθαρό μαύρο, RGB (0, 0, 0). Οι κηλίδες εμφανίζονται στην άκρη του βλέμματος και χάνονται μόλις κοιτάξουμε τη διασταύρωση.<br />Είναι το πλέγμα Hermann, εδώ με αντεστραμμένα χρώματα: ο Ludimar Hermann το περιέγραψε το 1870 με λευκές λωρίδες σε μαύρο φόντο. Για χρόνια αποδιδόταν στην πλευρική αναστολή των κυττάρων του αμφιβληστροειδούς. Η εξήγηση αυτή αμφισβητείται, γιατί το φαινόμενο χάνεται όταν οι λωρίδες γίνουν κυματιστές.</div>
</details>
</article>
```
Evidence: PIL: only (255,255,255) and (0,0,0) occur; 7 vertical and 5 horizontal bars, 10 px wide, so 5 × 3 = 15 inner crossings, all pixels (0,0,0). https://en.wikipedia.org/wiki/Grid_illusion: "an optical illusion reported by Ludimar Hermann in 1870 ... The grey blobs disappear when looking directly at an intersection"; "There is strong evidence that the retinal ganglion cell theory is untenable. For example, making the lines of the grid wavy rather than straight eliminates" it. https://michaelbach.de/ot/lum-herGrid/index.html : "The classical explanation (which is wrong, see here)"

## 51 — Κόκκινες σκάλες
OLD:
```
alt="▪ Σκάλες;"
```
NEW:
```
alt="Κόκκινες τεθλασμένες ζώνες σε μαύρο φόντο, από ανοιχτό κόκκινο αριστερά ως σκούρο δεξιά"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Κοιτάξτε για λίγο τις κόκκινες ζώνες. Είναι σκαλοπάτια; Τα βλέπετε από πάνω ή από κάτω;</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Στο χαρτί υπάρχουν μόνο εννέα επίπεδες κόκκινες ζώνες με τσακίσματα και ένα μικρό τρίγωνο δεξιά. Το σχέδιο είναι συμμετρικό ως προς τον οριζόντιο άξονά του: το πάνω μισό είναι κατοπτρικό του κάτω.<br />Με τις λοξές έδρες και τις αποχρώσεις ο εγκέφαλος «χτίζει» σκαλοπάτια. Στο κάτω μισό μοιάζουν να φαίνονται από πάνω, στο πάνω μισό από κάτω, και με λίγη επιμονή το βάθος αντιστρέφεται. Το σχέδιο δεν ορίζει ποια ερμηνεία είναι η σωστή. Πιο γνωστό παράδειγμα τέτοιας αντιστροφής είναι η σκάλα του Schröder, που δημοσιεύτηκε το 1858.</div>
</details>
</article>
```
Evidence: PIL: 9 red bands and 1 triangle along the middle row; the picture and its vertical mirror image agree in 98.3 % of the pixels. https://en.wikipedia.org/wiki/Schroeder_stairs : "may be perceived either as a drawing of a staircase leading from left to right downwards or the same staircase only turned upside down, a classical example of perspective reversal ... Heinrich G. F. Schröder, who published it in 1858"

## 52 — Τετράγωνο με λοξές γραμμές
OLD:
```
alt="▪Τετραγωνισμένο τετράγωνο?"
```
NEW:
```
alt="Πλέγμα 6 × 6 με λοξές παράλληλες γραμμές στα 16 κεντρικά τετράγωνα"
```
Evidence: Latin question mark; the picture, viewed
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Στα 16 κεντρικά κελιά ενός πλέγματος 6 × 6 έχουν τραβηχτεί λοξές γραμμές. Είναι το γραμμοσκιασμένο σχήμα τετράγωνο ή έχει στραβώσει;</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Είναι κανονικό τετράγωνο. Μετρήσαμε στην εικόνα τις γραμμές του πλέγματος: είναι όλες ακριβώς οριζόντιες ή κατακόρυφες και απέχουν 79–80 pixels μεταξύ τους. Το κεντρικό τετράγωνο έχει πλευρά 318 pixels και στις δύο διευθύνσεις.<br />Οι πολλές λοξές γραμμές επηρεάζουν τον προσανατολισμό που αντιλαμβανόμαστε και οι ευθείες που τις τέμνουν φαίνονται να γέρνουν. Συγγενικό φαινόμενο είναι η ψευδαίσθηση Zöllner, που περιγράφηκε το 1860. Για να πειστείτε, βάλτε έναν χάρακα πάνω στις γραμμές.</div>
</details>
</article>
```
Evidence: PIL (on white): grid lines at x = 4, 84, 163, 243, 323, 402, 482 and y = 0, 80, 159, 239, 319, 398, 478, straight over the full length; 402−84 = 318, 398−80 = 318. https://en.wikipedia.org/wiki/Z%C3%B6llner_illusion : "In 1860, Zöllner sent his discovery in a letter to ... Poggendorff"; "All these illusions demonstrate how lines can seem to be distorted by their background"

## 53 — Unfinished Puzzle
OLD:
```
alt="▪ Χαλί....με βάθος!"
```
NEW:
```
alt="Πίνακας: δύο παιδιά φτιάχνουν στο πάτωμα ένα μεγάλο παζλ με σπίτι και κήπο, όπου παίζουν άλλα παιδιά"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Μοιάζει με χαλί, αλλά είναι παζλ. Δύο παιδιά το συναρμολογούν στο πάτωμα του δωματίου. Βρείτε το σημείο όπου η επίπεδη εικόνα γίνεται αληθινός κήπος.</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Τέτοιο σημείο δεν υπάρχει: η μετάβαση γίνεται σταδιακά. Στον ουρανό και κάτω αριστερά φαίνονται τα κομμάτια που λείπουν και το ξύλινο πάτωμα από κάτω, άρα εκεί το παζλ είναι επίπεδο. Στο μονοπάτι, όμως, τρία άλλα παιδιά τρέχουν και ρίχνουν σκιά, σαν να βρίσκονται σε πραγματικό χώρο.<br />Ο πίνακας λέγεται «Unfinished Puzzle» (Ημιτελές παζλ) και είναι του Καναδού ζωγράφου Rob Gonsalves (1959–2017), που σπούδασε αρχιτεκτονική και ένωνε συχνά δύο σκηνές σε μία εικόνα.</div>
</details>
</article>
```
Evidence: https://marcusashley.com/artists/rob-gonsalves/unfinished-puzzle/ : "This Rob Gonsalves giclée print titled Unfinished Puzzle ... two children engage in assembling a jigsaw puzzle, which spills out from its box into the room, forming a three-dimensional Victorian house and landscape ... other children playing around the house". https://en.wikipedia.org/wiki/Rob_Gonsalves : "Robert Rob Gonsalves (July 10, 1959 – June 14, 2017) was a Canadian painter of magic realism"; "He studied Architecture ... His paintings typically depict two scenes with visually similar features that gradually fade into each other". Three more children counted in the picture

## 54 — The Sun Sets Sail
OLD:
```
Τι βλέπετε, μία γέφυρα ή καράβια?<br />
```
NEW:
```
Τι βλέπετε, μια γέφυρα ή καράβια; Ακολουθήστε την εικόνα από τα αριστερά προς τα δεξιά.<br />
```
Evidence: Latin question mark
OLD:
```
alt="▪ Γέφυρα - καράβια"
```
NEW:
```
alt="Πίνακας με θάλασσα: αριστερά μια γέφυρα με καμάρες, δεξιά ιστιοφόρα με λευκά πανιά"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Και τα δύο. Αριστερά υπάρχει μια πέτρινη γέφυρα και μέσα από τις καμάρες της φαίνονται σύννεφα. Προς τα δεξιά τα σύννεφα γίνονται πανιά και τα κενά της γέφυρας γίνονται καράβια, ενώ οι κολόνες σβήνουν μέσα στο γαλάζιο του ουρανού. Αυτό που στην αρχή ήταν φόντο γίνεται στο τέλος μορφή.<br />Ο πίνακας λέγεται «The Sun Sets Sail» (2001) και είναι του Καναδού ζωγράφου Rob Gonsalves (1959–2017). Ο τίτλος είναι λογοπαίγνιο: «the sun sets» σημαίνει «ο ήλιος δύει» και «sets sail» σημαίνει «σαλπάρει».</div>
</details>
</article>
```
Evidence: https://en.wikipedia.org/wiki/Rob_Gonsalves : "Robert Rob Gonsalves (July 10, 1959 – June 14, 2017) was a Canadian painter of magic realism"; "One of his most popular artworks is the piece The Sun Sets Sail (2001). The piece ... depicts a large bridge over a body of water slowly morphing into a line of full-rigged Tall Ships"

## 55 — Βάζο του Ιωβηλαίου
OLD:
```
Τι βλέπετε, ένα βάζο ή δύο πρόσωπα?<br />
```
NEW:
```
Τι βλέπετε, ένα βάζο ή δύο πρόσωπα; Κοιτάξτε το σκούρο φόντο δεξιά και αριστερά από τον λαιμό του βάζου.<br />
```
Evidence: Latin question mark
OLD:
```
alt="▪ Βάζο?"
```
NEW:
```
alt="Λευκό βάζο με χρυσό βρετανικό βασιλικό θυρεό, σε σκούρο φόντο"
```
Evidence: Latin question mark; the picture, viewed
OLD:
```
</article>
```
NEW:
```
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Και τα δύο. Είναι φωτογραφία ενός αληθινού πορσελάνινου βάζου, που φτιάχτηκε για το Ασημένιο Ιωβηλαίο της βασίλισσας Ελισάβετ Β΄ το 1977. Στο περίγραμμά του σχηματίζονται, στο σκούρο φόντο, δύο προφίλ που κοιτάζονται: της Ελισάβετ και του πρίγκιπα Φιλίππου. Στην κοιλιά του βάζου διακρίνεται μέρος της επιγραφής «SILVER JUBILEE».<br />Η ιδέα είναι του βάζου που παρουσίασε γύρω στο 1915 ο Δανός ψυχολόγος Edgar Rubin. Το ίδιο όριο ανήκει ή στο βάζο ή στα πρόσωπα, και δεν μπορούμε να δούμε και τα δύο ως μορφή την ίδια στιγμή.</div>
</details>
</article>
```
Evidence: inscription read on the enlarged picture. https://www.futilitycloset.com/2010/10/19/shadow-governments/ : "for the Silver Jubilee in 1977, a vase was produced that evoked the profiles of both Prince Philip and Elizabeth II"; Science Museum Group co532374 "The Royal Silhouette Vase", Kaiser Porcelain, 1977 (search result; the page answers 403 to scripts). https://en.wikipedia.org/wiki/Rubin_vase : "developed around 1915 by the Danish psychologist Edgar Rubin ... but only one of which can be maintained at a given moment"

## 56 — Mouth of Flower
OLD:
```
alt="▪ Ένα ωραίο γυναικείο πρόσωπο ή λουλούδια;"
```
NEW:
```
alt="Πίνακας με ροζ λουλούδια, ψηλούς μίσχους, φύλλα και μια καφετιά πεταλούδα σε απαλό φόντο"
```
Evidence: the picture, viewed
OLD:
```
</article>
```
NEW:
```
<div style="text-align:left;margin-top:14px;">Βλέπετε λουλούδια ή ένα γυναικείο πρόσωπο; Βρείτε τι αντιστοιχεί στα μάτια, στη μύτη και στο στόμα.</div>
<details style="text-align:left;margin-top:12px;"><summary>Απάντηση</summary>
<div>Και τα δύο. Το μεγάλο ροζ λουλούδι κάτω αριστερά είναι το στόμα και η πεταλούδα από πάνω του η μύτη. Τα δύο φύλλα που γέρνουν ψηλά σχηματίζουν το φρύδι και το κλειστό μάτι, και ο καμπύλος μίσχος δεξιά το περίγραμμα του προσώπου. Το δεύτερο λουλούδι μοιάζει με σκουλαρίκι.<br />Ο πίνακας λέγεται «Mouth of Flower» και είναι του Μεξικανού ζωγράφου Octavio Ocampo, που γεννήθηκε το 1943. Ο ίδιος ονομάζει «μεταμορφικό» το ύφος του: μικρές ρεαλιστικές λεπτομέρειες συνθέτουν μια μεγαλύτερη εικόνα.</div>
</details>
</article>
```
Evidence: https://www.artchive.com/artwork/mouth-of-flower-octavio-ocampo/ : "Title Mouth of Flower, Artist Octavio Ocampo ... create the illusion of a mouth ... flanked by leaves and a stem that faintly resemble the outline of a face ... a single butterfly"; https://brainden.com/face-illusions.htm "Flowers and Female Face ... The yellow butterfly is the nose". https://en.wikipedia.org/wiki/Octavio_Ocampo : "born 28 February 1943 in Celaya ... This is what Octavio Ocampo terms his metamorphic style"

## TITLE 38: Πλαίσιο από ασπρόμαυρα τετράγωνα: Είναι ίσιες ή καμπύλες οι πλευρές του;
## TITLE 39: Ρόδα λούνα παρκ με 26 δίσκους: Γυρίζει ή είναι ακίνητη;
## TITLE 40: Μπλε λωρίδες και μαύρα τετράγωνα: Είναι οριζόντιες και παράλληλες;
## TITLE 41: Floating Star (Kaia Nao, 2012): Κινείται το πράσινο αστέρι;
## TITLE 42: Αδύνατο σχήμα με το γράμμα Ε: Πού περνά η διαγώνια δοκός;
## TITLE 43: Ψευδαίσθηση Munker–White: Έχουν τα πορτοκαλί ορθογώνια το ίδιο χρώμα;
## TITLE 44: Πέντε μαύρα σχήματα στη σειρά: Ποια αγγλική λέξη κρύβουν;
## TITLE 45: Ένα σκίτσο, δύο πρόσωπα: Πού είναι ο νέος και πού ο γέρος με το μουστάκι;
## TITLE 46: Κόκκινη και μπλε μπάλα σε ισομετρικό σχέδιο: Είναι στο ίδιο ύψος;
## TITLE 47: Δώδεκα μαύρα αγκάθια σε κύκλο: Ποιο στερεό βλέπετε στη μέση;
## TITLE 48: Αδύνατη κατασκευή με ράφια και κολόνα: Πόσους ορόφους έχει;
## TITLE 49: Τρία παρκαρισμένα αυτοκίνητα: Ποιο είναι το μεγαλύτερο στην εικόνα;
## TITLE 50: Πλέγμα Hermann: Υπάρχουν γκρίζες κηλίδες στις διασταυρώσεις;
## TITLE 51: Κόκκινες τεθλασμένες ζώνες: Βλέπετε σκάλες από πάνω ή από κάτω;
## TITLE 52: Τετράγωνο με λοξές γραμμές σε πλέγμα 6 × 6: Είναι ίσιες οι πλευρές του;
## TITLE 53: Unfinished Puzzle του Rob Gonsalves: Πού τελειώνει το παζλ και πού αρχίζει ο κήπος;
## TITLE 54: The Sun Sets Sail του Rob Gonsalves: Βλέπετε γέφυρα ή καράβια;
## TITLE 55: Βάζο για το Ασημένιο Ιωβηλαίο του 1977: Ποια δύο πρόσωπα κρύβονται γύρω του;
## TITLE 56: Mouth of Flower του Octavio Ocampo: Γυναικείο πρόσωπο ή λουλούδια;

## UNVERIFIED
- 47: the author of the spiky sphere (usually said to be M. Idesawa) could not be confirmed (two web searches, S. Lehar's Gestalt pages, Wikipedia Gestalt psychology); the text names no author.
- 45: the draughtsman of the sketch was not found (search for "Husband and Father-in-law", Botwinick 1961: no picture seen); no name is given.
- 39, 42, 44, 48, 49, 51, 52: no source with an author; none is given.

## NOTES
- No DUP, DRAFT, DEADLINK or IMG in this group. il3#13/#33/#40/#52 and il1#13 are the drawn Rubin vase; 55 is the photograph of a real 1977 vase and stays. 50 (Hermann grid) and il2#55 (12 dots) are different figures and both stay.
- 38, 40, 41 load their pictures from brainden.com / illusionoftheyear.com over http; all three answer 200 today, also over https. Local copies in the blog's own storage would be safer.
- 43, 44, 47, 49: the answer picture is now inside <details>, opened in the "Απάντηση" edit and closed in the last edit: apply both or neither.
- 41: the gender of Kaia Nao is not known from a source, so text and title use no article.

## DESC
- 38: Ένα πλαίσιο από ασπρόμαυρα τετράγωνα πλακίδια με μικρά τετραγωνάκια μέσα τους μοιάζει να κυματίζει· ελέγχουμε αν οι πλευρές του είναι ευθείες.
- 39: Η εικόνα δείχνει μια ρόδα λούνα παρκ με 26 δίσκους που μοιάζει να περιστρέφεται, και εξηγεί από πού προέρχεται η φαινομενική κίνηση.
- 40: Τέσσερις μπλε λωρίδες ανάμεσα σε μαύρα τετράγωνα μοιάζουν να γέρνουν· μια παραλλαγή της ψευδαίσθησης του τοίχου του καφενείου (café wall).
- 41: Ένα πράσινο αστέρι σε τυχαίο πορτοκαλί και μπλε μοτίβο μοιάζει να επιπλέει· έργο με την υπογραφή Kaia Nao στον διαγωνισμό Best Illusion of the Year 2012.
- 42: Ένα επίπεδο γράμμα Ε και μια διαγώνια δοκός σχηματίζουν ένα αδύνατο αντικείμενο· ψάχνουμε πού βρίσκεται η αντίφαση.
- 43: Έξι πορτοκαλί ορθογώνια πάνω σε πράσινες και λευκές λωρίδες φαίνονται σε δύο αποχρώσεις· η μέτρηση των χρωμάτων δίνει την απάντηση.
- 44: Πέντε μαύρα σχήματα που μοιάζουν ακανόνιστα κρύβουν μια αγγλική λέξη· φαίνεται μόλις κοιτάξουμε τα κενά ανάμεσά τους.
- 45: Διφορούμενο σκίτσο με λίγες γραμμές που κρύβει δύο πρόσωπα, ένα νεανικό και ένα ηλικιωμένο με μουστάκι· εξηγείται πώς τα βρίσκουμε.
- 46: Μια κόκκινη και μια μπλε μπάλα πάνω σε διάδρομο από πλακίδια και κύβους· μετράμε τα σκαλοπάτια για να δούμε αν είναι στο ίδιο ύψος.
- 47: Δώδεκα μαύρα αγκάθια γύρω από ένα κενό σχηματίζουν ένα στερεό που δεν έχει σχεδιαστεί· παράδειγμα απατηλών περιγραμμάτων.
- 48: Μια μπλε κατασκευή με ράφια και μια κάθετη κολόνα φαίνεται στερεή, αλλά δεν μπορεί να φτιαχτεί· εξηγείται πού βρίσκεται η αντίφαση.
- 49: Τρία μαύρα αυτοκίνητα παρκαρισμένα στη σειρά φαίνονται να έχουν διαφορετικό μέγεθος· η μέτρηση και η προοπτική δίνουν την εξήγηση.
- 50: Λευκά τετράγωνα ανάμεσα σε μαύρες λωρίδες: στις διασταυρώσεις μοιάζουν να αναβοσβήνουν γκρίζες κηλίδες. Τι είναι το πλέγμα Hermann;
- 51: Κόκκινες τεθλασμένες ζώνες σε μαύρο φόντο μοιάζουν με σκάλες που αλλάζουν βάθος, όπως στην ψευδαίσθηση της σκάλας Schröder.
- 52: Λοξές γραμμές γεμίζουν το κέντρο ενός πλέγματος 6 × 6 και κάνουν το τετράγωνο να φαίνεται στραβό· η μέτρηση δείχνει τι ισχύει.
- 53: Στον πίνακα «Unfinished Puzzle» του Rob Gonsalves ένα παζλ στο πάτωμα μετατρέπεται σε αληθινό κήπο με σπίτι και παιδιά.
- 54: Στον πίνακα «The Sun Sets Sail» του Rob Gonsalves οι καμάρες μιας γέφυρας μεταμορφώνονται σιγά σιγά σε ιστιοφόρα.
- 55: Φωτογραφία αληθινού βάζου του 1977 που λειτουργεί σαν βάζο του Rubin: στο περίγραμμά του διακρίνονται δύο γνωστά προφίλ.
- 56: Στον πίνακα «Mouth of Flower» του Μεξικανού Octavio Ocampo λουλούδια, φύλλα και μια πεταλούδα σχηματίζουν ένα γυναικείο πρόσωπο.
