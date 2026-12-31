# il1 group A (0-18)
No DUP, DRAFT or DEADLINK in 0-18.

## 0 — Τρίγωνο Kanizsa: Πόσα τρίγωνα είναι πράγματι σχεδιασμένα;
OLD:
```
Το τρίγωνο σχεδιάστηκε το 1995 από τον Ιταλό ψυχολόγο και  καλλιτέχνη Gaetano Kanizsa (<a href="http://en.wikipedia.org/wiki/1913">1913</a>-<a href="http://en.wikipedia.org/wiki/1993">1993</a>).
```
NEW:
```
Κοιτάξτε το κέντρο της εικόνας. Πόσα τρίγωνα βλέπετε και πόσα είναι πράγματι σχεδιασμένα;
```
Evidence: Wrong year: Wikipedia «Illusory contour»: "Kanizsa, G |year=1955 |title=Margini quasi-percettivi in campi con stimolazione omogenea. Rivista di Psicologia 49 (1) 7–30". The sentence (corrected) moves into the answer.

OLD:
```
alt="Τρίγωνο Kanizsa"
```
NEW:
```
alt="Τρεις μαύροι δίσκοι με κομμένη γωνία και τρεις μαύρες γωνίες από λεπτές γραμμές"
```
Evidence: Alt text describes the picture.

OLD:
```
<div style="text-align: justify;">Είναι μια οπτική ψευδαίσθηση της ύπαρξης ενός τριγώνου χωρίς αυτό να έχει κατασκευαστεί. Ένα λευκό τρίγωνο φαίνεται να καλύπτει ένα άλλο τρίγωνο και 3 μαύρους κύκλους.</div>
```
NEW:
```
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Κανένα τρίγωνο δεν είναι ολόκληρο. Υπάρχουν μόνο τρεις μαύροι δίσκοι, από τους οποίους λείπει μια γωνία περίπου 60°, και τρεις γωνίες από λεπτές γραμμές. Κι όμως, ένα λευκό τρίγωνο με την κορυφή προς τα κάτω φαίνεται να καλύπτει τους δίσκους και ένα δεύτερο τρίγωνο με μαύρο περίγραμμα.</p>
<p style="text-align: justify;">Το «λευκό» τρίγωνο συχνά μοιάζει φωτεινότερο από το φόντο, αλλά το χρώμα μέσα και έξω είναι ακριβώς το ίδιο. Είναι το <strong>τρίγωνο Kanizsa</strong>, που παρουσίασε το 1955 ο Ιταλός ψυχολόγος Gaetano Kanizsa (1913–1993). Τέτοιες πλευρές, που τις βλέπουμε χωρίς να είναι σχεδιασμένες, λέγονται <em>ψευδαισθητικά περιγράμματα</em>.</p>
</details>
```
Evidence: Measured: RGB inside the «white triangle» (254,254,254) = outside (254,254,254); discs 49 px wide, missing sector about 65–69° counted by pixels (outline included), nominal 60° (Wikipedia: "a 60° segment was removed from three circles"; "the shape seems brighter than the background, even though the luminance is in reality homogeneous").

## 1 — Ψευδαίσθηση Ebbinghaus: Ποιος από τους δύο πορτοκαλί κύκλους είναι μεγαλύτερος;
OLD:
```
Οι δύο κόκκινοι κύκλοι στην παρακάτω εικόνα φαίνεται να έχουν διαφορετικές ακτίνες . Και όμως οι ακτίνες τους είναι ίσες !
```
NEW:
```
Συγκρίνετε τους δύο πορτοκαλί κύκλους: αριστερά γύρω από τον έναν υπάρχουν 6 μεγάλοι γκρίζοι κύκλοι, δεξιά γύρω από τον άλλον 8 μικροί. Ποιος πορτοκαλί κύκλος είναι μεγαλύτερος;
```
Evidence: Text gave the answer away; colour is orange (RGB about 232,92,8). Counted by labelling: 6 large + 8 small gray discs.

OLD:
```
width:340px;
```
NEW:
```
width:636px;
```
Evidence: The picture is 636x410; shown at only 340 px.

OLD:
```
alt="Οπτική Απάτη - 1"/></a></div>
```
NEW:
```
alt="Δύο πορτοκαλί κύκλοι: ο αριστερός ανάμεσα σε έξι μεγάλους γκρίζους, ο δεξιός ανάμεσα σε οκτώ μικρούς"/></a></div>
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Κανένας: είναι ίσοι. Στην εικόνα και οι δύο έχουν διάμετρο 66 εικονοστοιχεία (pixel). Οι γκρίζοι κύκλοι αριστερά έχουν διάμετρο περίπου 126 και δεξιά περίπου 28 εικονοστοιχεία.</p>
<p style="text-align: justify;">Είναι η <strong>ψευδαίσθηση Ebbinghaus</strong>, από τον Γερμανό ψυχολόγο Hermann Ebbinghaus (1850–1909). Λέγεται και «κύκλοι του Titchener», επειδή έγινε γνωστή στον αγγλόφωνο κόσμο από ένα βιβλίο του Edward B. Titchener το 1901. Το μέγεθος το κρίνουμε σε σχέση με όσα υπάρχουν γύρω· φαίνεται ότι παίζει ρόλο και η απόσταση των γύρω κύκλων από τον κεντρικό.</p>
</details>
```
Evidence: Measured: orange discs 66x66 px both; gray 126–127 px (6 discs) and 28–29 px (8 discs). https://en.wikipedia.org/wiki/Ebbinghaus_illusion : "Named for its discoverer, the German psychologist Hermann Ebbinghaus (1850–1909), the illusion was popularized in the English-speaking world by Edward B. Titchener in a 1901 textbook"; "critical factors … are the distance of the surrounding circles".

OLD:
```
<div class="MsoNormal"><span style="font-family: Cambria, serif; font-size: 14pt;"><b style="mso-bidi-font-weight: normal;"><span style="background-attachment: initial; background-clip: initial; background-color: #f1f1de; background-image: initial; background-origin: initial;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgoKSB_M3eCdB3V2RSKUr73lsIH3jEMb4XJw0S5JUlNGNrnR_DxpssoJwzAmJYK3KJp8b5cmOzvxzPFh_ANYxZHIvTt_E5bRd-IPKwXAKqLss9icM62gaIbrX22vBxeIPW9YIOhZBG8SzH0/s1600/%25CF%2582%25CF%2582%25CF%2582%25CF%2582%25CF%2582.png"><o:p></o:p></a></span></b></span></div>
```
NEW:
```

```
Evidence: Empty residue block (Word markup, empty link).

## 2 — Ψευδαίσθηση Hering: Είναι ευθείες οι δύο κόκκινες γραμμές πάνω στις ακτίνες;
OLD:
```
Οι κόκκινες ευθείες στην παρακάτω εικόνα είναι παράλληλες !
```
NEW:
```
Κοιτάξτε τις δύο κόκκινες γραμμές, στη μέση της εικόνας και στις άκρες. Είναι ευθείες ή καμπυλώνουν;
```
Evidence: The text gave the answer away.

OLD:
```
alt="Οπτική Απάτη - 2"
```
NEW:
```
alt="Δύο κατακόρυφες κόκκινες γραμμές πάνω σε μπλε ακτίνες που ξεκινούν από ένα κοινό κέντρο"
```
Evidence: Alt text.

OLD:
```
<div style="text-align: justify;">Ewald Hering (<a href="http://en.wikipedia.org/wiki/1834">1834</a> - <a href="http://en.wikipedia.org/wiki/1918">1918</a>)</div>
```
NEW:
```
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι ευθείες και παράλληλες. Από πάνω ως κάτω η απόστασή τους στην εικόνα μένει σταθερή, 62 εικονοστοιχεία, ενώ φαίνονται να ανοίγουν προς τα έξω στο ύψος του κέντρου.</p>
<p style="text-align: justify;">Είναι η <strong>ψευδαίσθηση Hering</strong>, που περιέγραψε το 1861 ο Γερμανός φυσιολόγος Ewald Hering (1834–1918). Ο ίδιος την απέδωσε στο ότι υπερεκτιμούμε τις γωνίες που σχηματίζουν οι γραμμές με τις ακτίνες. Έχουν προταθεί και άλλες εξηγήσεις, και το ζήτημα δεν θεωρείται κλειστό.</p>
</details>
```
Evidence: Measured: centre of left line x = 92–93 px, right 154–155 px in every row (372 and 361 rows), slopes -7e-5 and 8e-5. https://en.wikipedia.org/wiki/Hering_illusion : "discovered by the German physiologist Ewald Hering in 1861"; "the lines appear as if they were bowed outwards"; "ascribed by Hering to an overestimation of the angle made at the points of intersection"; "There are several possible explanations".

## 3 — Ψευδαίσθηση Zöllner: Είναι παράλληλες οι λοξές μαύρες γραμμές;
OLD:
```
Οπτική απάτη του Zöllner . Οι μαύρες ευθείες είναι μεταξύ τους παράλληλες.
```
NEW:
```
Κοιτάξτε τις μακριές λοξές μαύρες γραμμές που κατεβαίνουν προς τα δεξιά. Είναι παράλληλες ή συγκλίνουν ανά δύο;
```
Evidence: The text gave the answer away.

OLD:
```
width:340px;
```
NEW:
```
width:483px;
```
Evidence: Natural size 483x345.

OLD:
```
alt="Οπτική Απάτη - 3"
```
NEW:
```
alt="Λοξές μαύρες γραμμές που τις κόβουν μικρές παράλληλες γραμμές, εναλλάξ οριζόντιες και κατακόρυφες"
```
Evidence: Alt text.

OLD:
```
<div style="text-align: justify;">Johann Karl Friedrich Zöllner, γερμανός αστροφυσικός</div><div style="text-align: justify;"><br /></div>
```
NEW:
```
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι όλες παράλληλες: έχουν κλίση 45° και απέχουν μεταξύ τους περίπου 50 εικονοστοιχεία. Οι μικρές γραμμές που τις κόβουν είναι στη μία οριζόντιες και στην επόμενη κατακόρυφες, και αυτή η εναλλαγή δίνει την εντύπωση ότι οι μακριές γραμμές γέρνουν η μία προς την άλλη.</p>
<p style="text-align: justify;">Είναι η <strong>ψευδαίσθηση Zöllner</strong>. Ο Γερμανός αστροφυσικός Johann Karl Friedrich Zöllner (1834–1882) τη δημοσίευσε το 1860 στο περιοδικό <em>Annalen der Physik und Chemie</em>. Ο εκδότης του, ο Poggendorff, παρατήρησε στο ίδιο σχέδιο μια δεύτερη ψευδαίσθηση, που πήρε το δικό του όνομα.</p>
</details>
```
Evidence: Measured: projection profile sharpest at 45.0°; long bars at offsets -151, -100, -49, 1, 49, 98, 148, 199, 250 px, i.e. equal steps of about 50 px. https://en.wikipedia.org/wiki/Z%C3%B6llner_illusion : "In 1860, Zöllner sent his discovery in a letter to physicist and scholar Johann Christian Poggendorff, editor of Annalen der Physik und Chemie, who subsequently discovered the related Poggendorff illusion in Zöllner's original drawing"; dates 8 Nov 1834 – 25 Apr 1882 in his article.

## 4 — Σχέδια που ζωντανεύουν κάτω από ένα φύλλο με γραμμές: Τι είναι το scanimation (βίντεο)
OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div>
<div style="text-align: justify; margin-top: 14px;">Το βίντεο «Amazing Animated Optical Illusions!» του καναλιού brusspup δείχνει τυπωμένα σχέδια που μοιάζουν να ζωντανεύουν, όταν γλιστρά πάνω τους ένα φύλλο με κατακόρυφες γραμμές. Τι από όλα αυτά κινείται στ’ αλήθεια;</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Μόνο το φύλλο με τις γραμμές. Κάθε σχέδιο είναι φτιαγμένο από λεπτές λωρίδες διαφορετικών εικόνων, βαλμένες εναλλάξ. Οι μαύρες γραμμές του φύλλου κρύβουν κάθε στιγμή όλες τις εικόνες εκτός από μία· όταν το φύλλο μετακινείται, οι εικόνες εμφανίζονται διαδοχικά και ο εγκέφαλος τις ενώνει σε κίνηση, όπως στα καρέ μιας ταινίας. Η τεχνική λέγεται <strong>scanimation</strong> ή kinegram.</p>
<p style="text-align: justify;">Το βίντεο κυκλοφορούσε ήδη τον Δεκέμβριο του 2009 και βασίζεται στο βιβλίο <em>Magic Moving Images</em>.</p>
</details>
```
Evidence: oEmbed: title "Amazing Animated Optical Illusions!", author brusspup, alive. laughingsquid.com/amazing-animated-optical-illusions (30 Dec 2009, same video id T5xtRdLOopU): "created some amazing animated optical illusions based on the book Magic Moving Images"; makezine.com (same id): "made these … by carefully combining slices of different drawings, then sliding an image of vertical lines over the top"; name: michaelbach.de/ot/mot-scanimation "Kinegram (Scanimation)".

## 5 — Δύο κόκκινες γραμμές σε ακτινωτό φόντο: Μια παραλλαγή της ψευδαίσθησης Hering
OLD:
```
<p style="text-align:justify">Οι κόκκινες γραμμές φαίνονται να αποκλίνουν εξαιτίας του γύρω μοτίβου. Παρατηρήστε τες ξανά: είναι παράλληλες μεταξύ τους.</p><div style="text-align: justify;">Οι κόκκινες γραμμές είναι παράλληλες μεταξύ τους!</div>
```
NEW:
```
<div style="text-align: justify;">Δύο κόκκινες γραμμές περνούν δεξιά και αριστερά από το κέντρο μιας δέσμης μαύρων ακτίνων. Είναι παράλληλες ή απομακρύνονται στη μέση;</div>
```
Evidence: Same statement written twice, and it gives the answer away.

OLD:
```
width:340px;
```
NEW:
```
width:426px;
```
Evidence: Natural size 426x420.

OLD:
```
alt="Εικόνα για Παράλληλες κόκκινες γραμμές: μια οπτική ψευδαίσθηση" /></a></div>
```
NEW:
```
alt="Δύο λοξές κόκκινες γραμμές, ενωμένες στα άκρα με πράσινα τόξα, πάνω σε δέσμη μαύρων ακτίνων" /></a></div>
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι ευθείες και παράλληλες: έχουν και οι δύο κλίση 45° και η απόστασή τους είναι παντού περίπου 51 εικονοστοιχεία. Οι ακτίνες που τις κόβουν τις κάνουν να μοιάζουν καμπύλες, ανοιχτές προς τα έξω στη μέση, και τα πράσινα τόξα στα άκρα ενισχύουν την εντύπωση ότι πρόκειται για μια κλειστή καμπύλη.</p>
<p style="text-align: justify;">Είναι μια παραλλαγή της <strong>ψευδαίσθησης Hering</strong> (Ewald Hering, 1861): παράλληλες ευθείες πάνω σε ακτινωτό φόντο. Η εξήγηση που έδωσε ο ίδιος είναι ότι υπερεκτιμούμε τις γωνίες ανάμεσα στις γραμμές και στις ακτίνες.</p>
</details>
```
Evidence: Measured (line fits on the red pixels): four pieces with angles 44.99°, 44.95°, 44.94°, 44.95°; intercepts 394.9 and 466.5, distance (466.5-394.9)/sqrt2 = 50.6 px; max deviation 1.4 px (line thickness). https://en.wikipedia.org/wiki/Hering_illusion : "two straight and parallel lines … in front of a radial background … appear as if they were bowed outwards".

## 6 — Εννέα βέλη σε εννέα κύκλους: Ποιο φτάνει ακριβώς στο κέντρο;
OLD:
```
Ποιο από τα παρακάτω εννέα βέλη δείχνουν ακριβώς το κέντρο του αντίστοιχου κύκλου;</div>
```
NEW:
```
Εννέα βέλη μπαίνουν σε εννέα ίσους κύκλους. Σε ποια περίπτωση η μύτη του βέλους βρίσκεται ακριβώς στο κέντρο του κύκλου; Διαλέξτε πρώτα με το μάτι και μετά ελέγξτε με χάρακα.</div>
```
Evidence: Grammar («Ποιο … δείχνουν»); an arrow along a diameter always points towards the centre, so the question must be about the tip.

OLD:
```
width:340px;
```
NEW:
```
width:347px;
```
Evidence: Natural size 347x266.

OLD:
```
alt="▪ Κέντρο κύκλου"
```
NEW:
```
alt="Εννέα κύκλοι με τα γράμματα a, b, c, d, e, f, g, h, j και ένα οριζόντιο βέλος στον καθένα"
```
Evidence: Alt text.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Η Απάντηση</div><div class="separator" style="clear: both; text-align: left;">d</div>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Στο <strong>d</strong>. Στην εικόνα οι κύκλοι έχουν ακτίνα περίπου 31 εικονοστοιχεία. Στο d η μύτη του βέλους συμπίπτει με το κέντρο με ακρίβεια ενός εικονοστοιχείου. Στα c και h το ξεπερνά κατά περίπου 2, στα a, b, e και j κατά 4 έως 11, ενώ στα f και g σταματά περίπου 4 πριν από αυτό.</p>
<p style="text-align: justify;">Για έλεγχο με χάρακα: η μύτη είναι στο κέντρο όταν απέχει το ίδιο από το αριστερό και από το δεξί άκρο του κύκλου. Το γεμάτο τρίγωνο στην άκρη του βέλους ίσως δυσκολεύει το μάτι, γιατί τραβά την προσοχή στο σώμα του και όχι στη μύτη.</p>
</details>
```
Evidence: Measured tip minus centre (px): a +5.0, b +7.4, c +1.4 (2.2 with the antialiased edge), d -1.0 (-0.2 with the antialiased edge), e +10.7, f -4.6, g -4.0, h +1.7 (2.5), j +4.4; radius 31. The answer d is right.

## 7 — Ψευδαίσθηση Coffer: Βρείτε τους 16 κύκλους ανάμεσα στα ορθογώνια
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Βλέπετε μόνο ορθογώνια; Κι όμως υπάρχουν <b>16 κύκλοι</b>.
```
NEW:
```
<div style="text-align: justify;">Στην πρώτη ματιά φαίνονται μόνο ορθογώνια πλαίσια. Κι όμως υπάρχουν και <b>16 κύκλοι</b>. Πού είναι;
```
Evidence: Rewording as a question.

OLD:
```
alt="▪ 16 κύκλοι"/></a></div>
```
NEW:
```
alt="Γκρίζο μοτίβο από ριγέ ορθογώνια πλαίσια, σαν φατνώματα πόρτας, με ένα λευκό x στο κέντρο"/></a></div>
<div style="text-align: justify; margin-top: 14px;">Βοήθεια: κοιτάξτε σταθερά το x στο κέντρο και μην προσέχετε τα πλαίσια, αλλά τα διαστήματα ανάμεσά τους.</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι κύκλοι βρίσκονται ανάμεσα σε κάθε πλαίσιο και στο επόμενο από κάτω, σε 4 στήλες και 4 σειρές. Μέσα σε κάθε κύκλο οι γραμμές είναι οριζόντιες, ενώ γύρω του είναι κατακόρυφες. Κάθε κύκλος έχει διάμετρο περίπου 90 εικονοστοιχεία, σε εικόνα πλάτους 600.</p>
<p style="text-align: justify;">Είναι η <strong>ψευδαίσθηση Coffer</strong> («φάτνωμα») του Anthony Norcia, από τον διαγωνισμό Best Illusion of the Year του 2006. Η συνηθισμένη εξήγηση είναι ότι έχουμε ισχυρή τάση να διαβάζουμε την εικόνα ως σειρά από τρισδιάστατα φατνώματα με κλειστό περίγραμμα, και γι’ αυτό οι κύκλοι δεν ξεχωρίζουν αμέσως. Μόλις τους δείτε, μπορείτε να περνάτε από τη μία ερμηνεία στην άλλη.</p>
</details>
```
Evidence: Measured: regions with horizontal grating = exactly 16 blobs of 6456–6666 px, about 90–97 px in size, centres x = 83, 228, 374, 519 and y = 76, 222, 368, 515. illusionoftheyear.com/2006/05/coffer-illusion: "First time viewers of this display invariably do not see the 16 circles … a very strong prior to interpret the image as a series of 3-D structures 'coffers' with closed boundaries", © 2006 Anthony Norcia; illusionsindex.org/i/coffer-illusion: "created by Anthony Norcia".

## 8 — Αδύνατος κυλινδρικός πύργος: Ποιοι κάθονται μέσα και ποιοι έξω;
OLD:
```
alt="▪ Ποιος κάθεται, που;"/></div>
```
NEW:
```
alt="Κυλινδρικός πύργος από τούβλα με ανθρώπους καθισμένους στα παράθυρα, ανάμεσα σε χρωματιστούς κύβους που αιωρούνται"/></div>
<div style="text-align: justify; margin-top: 14px;">Επτά άνθρωποι κάθονται στα παράθυρα ενός πύργου από τούβλα. Ποιοι βρίσκονται στη μέσα πλευρά του τοίχου και ποιοι στην έξω; Ακολουθήστε με το μάτι τον τοίχο από πάνω προς τα κάτω.</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Δεν υπάρχει απάντηση που να ταιριάζει σε όλη την εικόνα, γιατί ο πύργος είναι ένα <strong>αδύνατο αντικείμενο</strong>.</p>
<p style="text-align: justify;">Κρύψτε με το χέρι το κάτω μισό: οι σειρές των τούβλων καμπυλώνουν προς τα πάνω και οι τέσσερις άνθρωποι φαίνονται καθισμένοι στο εσωτερικό του τοίχου. Κρύψτε τώρα το πάνω μισό: οι σειρές καμπυλώνουν προς τα κάτω και οι τρεις άνθρωποι κάθονται στην έξω πλευρά. Κάθε μισό μόνο του είναι κομμάτι ενός συνηθισμένου κυλίνδρου. Όμως ο πλαϊνός τοίχος συνεχίζει χωρίς διακοπή από το ένα μισό στο άλλο, οπότε το «μέσα» γίνεται «έξω» χωρίς να περάσουμε από καμία άκρη.</p>
</details>
```
Evidence: Counted in the enlarged picture (497x689): 4 people above (at about (120,190), (305,155), (190,255), (380,245)), 3 below ((252,440), (155,515), (345,505)); brick courses arc upwards above and downwards below; the outer left wall is continuous. Author not found (WebSearch «impossible cylinder tower brick … neredeler»), so none is named.

## 9 — Ψευδαίσθηση Ehrenstein: Είναι ευθείες οι πλευρές των τετραγώνων πάνω στους κύκλους;
OLD:
```
alt="▪ Είναι ευθείες;"/></a></div>
```
NEW:
```
alt="Εννέα ομάδες ομόκεντρων κύκλων και πάνω τους κόκκινα τετράγωνα στηριγμένα στη μία κορυφή"/></a></div>
<div style="text-align: justify; margin-top: 14px;">Σε κάθε ομάδα ομόκεντρων κύκλων είναι σχεδιασμένο ένα κόκκινο τετράγωνο που στέκεται στη μία κορυφή του. Οι πλευρές του είναι ευθείες ή λυγίζουν προς τα μέσα;</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι ευθείες. Μάλιστα οι πλευρές των εννέα τετραγώνων βρίσκονται πάνω σε οκτώ μόνο ευθείες, τέσσερις προς κάθε κατεύθυνση, με κλίση 45° και ίσες αποστάσεις. Αν βάλετε έναν χάρακα στην οθόνη, θα δείτε ότι καθεμιά περνά από τη μία άκρη του σχεδίου ως την άλλη χωρίς να λυγίζει.</p>
<p style="text-align: justify;">Το τετράγωνο πάνω σε ομόκεντρους κύκλους είναι γνωστό ως <strong>ψευδαίσθηση Ehrenstein</strong>. Ανήκει στην ίδια οικογένεια με την ψευδαίσθηση Orbison (William Orbison, 1939), όπου ένα σχήμα παραμορφώνεται πάνω σε ακτίνες ή ομόκεντρους κύκλους. Όπως και στην ψευδαίσθηση Hering, η αιτία αναζητείται στον τρόπο που κρίνουμε τις γωνίες εκεί όπου η πλευρά κόβει τις γραμμές του φόντου.</p>
</details>
```
Evidence: Measured: the red pixels lie on 8 lines x+y = 182, 297, 412, 527 and x-y = -174, -60, 55, 171 (steps 114–116 px), fitted angles 44.9–45.0°; 91% of the red pixels within 2 px of these lines (the rest is antialiasing at crossings/line width). michaelbach.de/ot/ang-hering: "The combination of circles and squares is also known as Ehrenstein illusion"; https://en.wikipedia.org/wiki/Ehrenstein_illusion : "The square appears curved when placed inside concentric circles"; https://en.wikipedia.org/wiki/Orbison_illusion : "first described by American psychologist William Orbison … in 1939", "superimposed over a background of radial lines or concentric circles", figure caption "Square distortion by concentric circles"; Hering article: Orbison is a variant of Hering.

## 10 — Μαντίλι από χρωματιστά τρίγωνα: Γιατί μοιάζει να κυματίζει μια ακίνητη εικόνα;
OLD:
```
Η εικόνα φαίνεται να κυματίζει αλλά είναι απολύτως σταθερή.
```
NEW:
```
Αφήστε το βλέμμα να περιπλανηθεί στην εικόνα. Κινείται κάτι ή όχι;
```
Evidence: The text gave the answer away.

OLD:
```
alt="▪ Κύματα"/></div>
```
NEW:
```
alt="Τετράγωνο γεμάτο λοξά ζιγκ ζαγκ από μαύρα, μπλε, λευκά και κιτρινοπράσινα τρίγωνα"/></div>
<div style="text-align: justify; margin-top: 14px;">Δοκιμάστε και το αντίθετο: κρατήστε το βλέμμα ακίνητο σε ένα σημείο για λίγα δευτερόλεπτα.</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Τίποτα δεν κινείται: το αρχείο περιέχει ένα μόνο, σταθερό καρέ, με τέσσερα βασικά χρώματα (μαύρο, μπλε, λευκό, κιτρινοπράσινο). Κι όμως πολλοί το βλέπουν να κυματίζει σαν μαντίλι, κυρίως στις περιοχές που δεν κοιτάζουν απευθείας, και η κίνηση εξασθενεί όταν το βλέμμα μένει ακίνητο.</p>
<p style="text-align: justify;">Η εικόνα ανήκει στις <strong>ψευδαισθήσεις περιφερειακής ολίσθησης</strong> (peripheral drift), που περιέγραψαν οι Faubert και Herbert το 1999· παρόμοιο φαινόμενο είχαν αναφέρει οι Fraser και Wilcox το 1979. Η επικρατέστερη εξήγηση είναι ότι τα σκούρα και τα φωτεινά χρώματα υποβάλλονται σε επεξεργασία με λίγο διαφορετικό χρόνο, και η διαφορά ξεγελά το σύστημα που ανιχνεύει κίνηση. Με τα ίδια τρίγωνα και τα ίδια χρώματα έχει φτιάξει «μαντίλια» ο Ιάπωνας Akiyoshi Kitaoka (2004).</p>
</details>
```
Evidence: PIL: GIF, n_frames = 1; colours (255,255,255), (0,0,0), (0,102,255), (210,210,0). https://en.wikipedia.org/wiki/Peripheral_drift_illusion : "first described by Faubert and Herbert (1999), although a similar effect called the 'escalator illusion' was reported by Fraser and Wilcox (1979)"; "based on temporal differences in luminance processing producing a signal that tricks the motion system"; "easily seen when fixating off to the side of it". Kitaoka: ritsumei.ac.jp/~akitaoka/expconte.html "An expanding handkerchief", "A shrinking handkerchief", Copyright A.Kitaoka 2004 (May 1): the same triangles and colours, but another arrangement; this exact picture was not found there, so it is not attributed to him. «Εξασθενεί»: same article (motion driven by eye movements, microsaccades).

## 11 — Διάφανο τραπεζομάντιλο με ένα μήλο: Πού είναι το τραπέζι;
OLD:
```
alt="ψευδαίσθηση-τραπέζι"
```
NEW:
```
alt="Διάφανο τραπεζομάντιλο με πτυχές που κρατά το σχήμα στρογγυλού τραπεζιού, με ένα μήλο επάνω"
```
Evidence: Alt text.

OLD:
```
h=391" /></div>
```
NEW:
```
h=391" /></div>
<div style="text-align: justify; margin-top: 14px;">Ένα διάφανο τραπεζομάντιλο πέφτει με πτυχές γύρω από ένα στρογγυλό τραπέζι, και πάνω του ακουμπά ένα μήλο. Πού είναι όμως το τραπέζι;</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Δεν υπάρχει τραπέζι κάτω από το ύφασμα, ούτε ύφασμα. Το «τραπεζομάντιλο» είναι ένα σκληρό διάφανο φύλλο ακρυλικού (πλεξιγκλάς), διαμορφωμένο με πτυχές, και στέκεται στις τέσσερις γωνίες του. Είναι το ίδιο το τραπέζι.</p>
<p style="text-align: justify;">Πρόκειται για το τραπεζάκι <strong>Illusion</strong> του σχεδιαστή John Brauer για την εταιρεία Essey. Όπως διηγείται ο ίδιος, η ιδέα ήρθε από ένα καφέ της Κοπεγχάγης, όπου τα τετράγωνα τραπεζομάντιλα στα στρογγυλά τραπέζια έφταναν σχεδόν ως το πάτωμα. Το μάτι ξεγελιέται επειδή συμπληρώνει από συνήθεια το στήριγμα που περιμένει να υπάρχει.</p>
</details>
```
Evidence: Product page worldbrand.co.nz "Essey: Illusion Table Clear": "One day I was passing a Café in Copenhagen. There were round tables with white tablecloths. Each cloth was square and almost touched the floor … asked if it was possible to make such an object in plastic … The result was Illusion … John Brauer", "Design: John Brauer"; search results of retailers: acrylic (PMMA) 3 mm, "able to stand on the tips of the four corners of the tablecloth". Picture still served (200, 21,780 bytes).

## 12 — Αδύνατη πύλη, κύκλοι και πάτωμα: Τρεις οπτικές ψευδαισθήσεις σε μία εικόνα
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Τρεις οπτικές ψευδαισθήσεις σε μία εικόνα.
```
NEW:
```
<div style="text-align: justify;">Στην εικόνα κρύβονται τρεις διαφορετικές οπτικές ψευδαισθήσεις: μία στην πύλη, μία στους κύκλους και μία στο πάτωμα. Τι περίεργο βλέπετε στην καθεμία;
```
Evidence: Says what to look at.

OLD:
```
alt="▪ Τρία σε ένα"/></a></div>
```
NEW:
```
alt="Πέτρινη πύλη πάνω σε ασπρόμαυρο πλακόστρωτο πάτωμα και στον τοίχο δαχτυλίδια από μικρά τετράγωνα"/></a></div>
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<ul>
<li><strong>Η πύλη</strong> έχει κάτω τρεις στρογγυλές κολόνες, αλλά πάνω μόνο δύο ορθογώνια σκέλη. Είναι η «αδύνατη τρίαινα» (blivet), γνωστή από δημοσιεύσεις του 1964: ένα σχέδιο που δεν αντιστοιχεί σε στερεό σώμα.</li>
<li><strong>Οι κύκλοι</strong> μοιάζουν να μπλέκονται ή να σχηματίζουν σπείρα. Είναι όμως τέσσερις ομόκεντροι κύκλοι, με ακτίνες περίπου 14, 28, 41 και 55 εικονοστοιχεία. Μας ξεγελούν τα μικρά τετράγωνα, που είναι γυρισμένα λοξά και εναλλάξ άσπρα και μαύρα (ψευδαίσθηση των Pinna και Gregory, 2002).</li>
<li><strong>Το πάτωμα</strong> μοιάζει να φουσκώνει. Οι γραμμές ανάμεσα στις σειρές των πλακιδίων είναι ευθείες και οριζόντιες. Την εντύπωση τη δίνουν τα μικρά τετραγωνάκια στις γωνίες των πλακιδίων, όπως στο έργο «A bulge» του Akiyoshi Kitaoka (1998).</li>
</ul>
</details>
```
Evidence: Measured: rings fitted with common centre (241.8–242.4, 57.1–57.3), radii 13.7, 27.5, 41.3, 55.0 px. Floor row boundaries at the same heights y = 217, 222, 228, 234, 240, 247, 254, 262, 271, 280, 289 (±1 px) at x = 5, 60, 110, 160, 210, 260, 290. https://en.wikipedia.org/wiki/Impossible_trident : "three cylindrical prongs at one end which then mysteriously transform into two rectangular prongs"; D. H. Schuster Dec 1964, Analog June 1964. livescience.com/23094: "intertwining illusion", "four perfectly round, concentric circles", "Image credit: Pinna & Gregory, 2002". Kitaoka cushione.html: "A bulge … The floor appears to bulge out, even though all the squares in the figure …" Copyright A.Kitaoka 1998.

## 13 — Κιονίσκοι μπαλκονιού ή κάτι άλλο; Τι σχηματίζουν τα λευκά κενά ανάμεσά τους
OLD:
```
alt="ilusionoptica"
```
NEW:
```
alt="Σχέδιο με κουκκίδες: επτά κιονίσκοι ενός μπαλκονιού, δύο διαφορετικών σχημάτων εναλλάξ"
```
Evidence: Alt text.

OLD:
```
h=351" /></div>
```
NEW:
```
h=351" /></div>
<div style="text-align: justify; margin-top: 14px;">Βλέπετε επτά κιονίσκους ενός κιγκλιδώματος. Κοιτάξτε τώρα τα λευκά κενά ανάμεσά τους. Τι σχηματίζουν;</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Στα κενά στέκονται <strong>έξι ανθρώπινες σιλουέτες</strong> σε προφίλ, με το κεφάλι ακριβώς κάτω από την κουπαστή. Οι κιονίσκοι με το πλατύ «κύπελλο» σχηματίζουν τα πρόσωπα και τα στήθη, οι λείοι κιονίσκοι τις πλάτες. Έτσι οι μορφές κοιτάζονται ανά δύο, με έναν κιονίσκο ανάμεσά τους.</p>
<p style="text-align: justify;">Η εικόνα στηρίζεται στην εναλλαγή <strong>μορφής και φόντου</strong>, όπως το βάζο του Rubin, που μελέτησε ο Δανός ψυχολόγος Edgar Rubin γύρω στο 1915. Το ίδιο περίγραμμα ανήκει κάθε φορά είτε στον κιονίσκο είτε στην ανθρώπινη μορφή, και γι’ αυτό δύσκολα βλέπουμε και τα δύο μαζί.</p>
</details>
```
Evidence: Counted in the 2.5x enlargement: 7 balusters (4 with wide bowl, 3 smooth), 6 gaps, each gap a standing profile. https://en.wikipedia.org/wiki/Rubin_vase : "developed around 1915 by the Danish psychologist Edgar Rubin", "the bounding contour will be seen as belonging to the figure shape". The same balustrade idea: opticalillusion.net/?p=461 "Figure/ground Balustrade Illusion". Artist not found, not named. Picture still served (200, 64,236 bytes).

## 14 — Μαύρα σχήματα σε λευκό φόντο: Τι δείχνουν όλα μαζί;
OLD:
```
Mια περίεργη εικόνα ..<br />
```
NEW:
```
Λίγα μαύρα σχήματα σε λευκό φόντο. Μαζί δείχνουν κάτι πολύ γνωστό. Τι είναι;<br />
```
Evidence: Latin M in «Mια»; the post had no real question.

OLD:
```
alt="▪ Τι είναι αυτό;"/></a></div><div></div>
```
NEW:
```
alt="Μαύρα λοξά σχήματα διαφορετικού μεγέθους σε λευκό φόντο"/></a></div>
<div style="text-align: justify; margin-top: 14px;">Βοήθεια: μην κοιτάζετε τα μαύρα σχήματα, αλλά το λευκό ανάμεσά τους.</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Είναι ένα <strong>ανοιχτό χέρι</strong>. Τα μαύρα σχήματα είναι μόνο οι σκιές. Οι τρεις στενές λωρίδες και το επάνω μέρος της μεγάλης σκιάς πέφτουν δεξιά από τα τέσσερα δάχτυλα, και το άκρο τους καμπυλώνει γύρω από κάθε δάχτυλο. Το φαρδύ κομμάτι της μεγάλης σκιάς είναι ανάμεσα στον δείκτη και στον αντίχειρα.</p>
<p style="text-align: justify;">Κανένα περίγραμμα του χεριού δεν είναι σχεδιασμένο. Το συμπληρώνει ο εγκέφαλος από τις σκιές, σαν να πέφτει το φως από τα αριστερά. Τέτοιες ακμές, που τις βλέπουμε χωρίς να υπάρχουν, λέγονται ψευδαισθητικά περιγράμματα· το πιο γνωστό παράδειγμα είναι το τρίγωνο Kanizsa.</p>
</details>
```
Evidence: Own reading of the picture, supported by measurement: the hooks at the top of the three strips and of the big shape are at (42,49), (125,18), (193,19), (250,77); projected on the direction of the strips the heights are -25, 40, 70, 44 and -83 for the hook at lower right, i.e. the proportions little finger < ring < middle > index, thumb much lower. https://en.wikipedia.org/wiki/Illusory_contour : "evokes the perception of an edge without a luminance or color change across that edge".

## 15 — Μαύρο κύπελλο: Τι σχηματίζουν οι λευκές περιοχές δεξιά και αριστερά του;
OLD:
```
alt="▪ Tι βλέπετε;"/></a></div>
```
NEW:
```
alt="Μαύρο σχήμα σαν ψηλό κύπελλο με βάση, ανάμεσα σε δύο λευκές περιοχές"/></a></div>
<div style="text-align: justify; margin-top: 14px;">Τι βλέπετε πρώτα: κάτι μαύρο ή κάτι λευκό; Κοιτάξτε προσεκτικά το σημείο όπου το μαύρο σχήμα στενεύει περισσότερο.</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Αν κοιτάξετε το μαύρο, βλέπετε ένα ψηλό κύπελλο με στενό λαιμό και φαρδιά βάση. Αν κοιτάξετε το λευκό, βλέπετε <strong>δύο πρόσωπα</strong> σε προφίλ, το ένα απέναντι στο άλλο. Οι μύτες τους σχεδόν ακουμπούν στο πιο στενό σημείο, στη μέση της εικόνας· από κάτω είναι τα χείλη, το πιγούνι, ο λαιμός και οι ώμοι.</p>
<p style="text-align: justify;">Είναι παραλλαγή στο <strong>βάζο του Rubin</strong>, που παρουσίασε ο Δανός ψυχολόγος Edgar Rubin γύρω στο 1915. Το κοινό περίγραμμα το αποδίδουμε κάθε στιγμή μόνο στη μία πλευρά: αυτή γίνεται «μορφή» και η άλλη «φόντο».</p>
</details>
```
Evidence: Picture (262x450) enlarged 2x: narrowest point of the black figure at about (138,225), lips/chin steps at y = 240–300, shoulders at y = 340. https://en.wikipedia.org/wiki/Rubin_vase : "can be seen as the black profiles of two people looking towards each other or as a white vase, but not both"; "developed around 1915 by the Danish psychologist Edgar Rubin".

## 16 — Αδύνατη στοά πάνω από τη λίμνη: Τι δεν πάει καλά με τις τέσσερις κολόνες;
OLD:
```
alt="▪Οφθαλμαπάτη"/></a></div><br />
```
NEW:
```
alt="Στοά με τέσσερις κολόνες και τρεις καμάρες πάνω από μια μικρή λίμνη, με τη θάλασσα στο βάθος"/></a></div>
<div style="text-align: justify; margin-top: 14px;">Μια στοά με τέσσερις κολόνες και τρεις καμάρες στέκεται πάνω από μια μικρή λίμνη. Κοιτάξτε πρώτα τις βάσεις των κολόνων και ύστερα την κορυφή τους. Θα μπορούσε να χτιστεί;</div>
<details style="margin-top: 12px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Όχι όπως φαίνεται. Κάτω, δύο κολόνες πατούν μπροστά από τη λίμνη και δύο πίσω της. Πάνω όμως και οι τέσσερις καταλήγουν στον ίδιο ίσιο τοίχο με τις καμάρες, στο ίδιο ύψος και στην ίδια απόσταση από εμάς. Μια κατακόρυφη κολόνα δεν μπορεί να ξεκινά από πίσω και να τελειώνει μπροστά.</p>
<p style="text-align: justify;">Είναι ένα <strong>αδύνατο αντικείμενο</strong>. Με παρόμοιο τρόπο μπλέκει τις μπροστινές και τις πίσω κολόνες ο M. C. Escher στη λιθογραφία <em>Belvedere</em> (1958). Το μάτι δέχεται την εικόνα γιατί κάθε κομμάτι της, εξεταζόμενο μόνο του, είναι σωστά σχεδιασμένο.</p>
</details>
```
Evidence: Measured in the picture (400x262): capitals of all four pillars at the same height y = 65; bases end at y = 203–205 (two rear pillars, x = 107 and 232) and y = 246 (two front pillars, x = 170 and 297); 3 arches. https://en.wikipedia.org/wiki/Belvedere_(M._C._Escher) : lithograph "first printed in May 1958 … impossible object"; "the front pillars seem to support the back side of the top floor and the rear pillars seem to support the front side". Author of this picture not found, not named.

## 17 — Αναστρέψιμοι κύβοι: Πόσους κύβους βλέπετε στη στοίβα;
OLD:
```
Ανάλογα με την οπτική γωνία μπορεί κανείς να δει επτά ή οκτώ κύβους.<br />
```
NEW:
```
Μετρήστε τους κύβους. Μετά κοιτάξτε ξανά την εικόνα, σαν να τη βλέπετε από κάτω, και μετρήστε άλλη μια φορά. Βρήκατε τον ίδιο αριθμό;<br />
```
Evidence: The text gave the answer away.

OLD:
```
alt="▪ 7 ή 8"/></a></div>
```
NEW:
```
alt="Στοίβα από κύβους φτιαγμένη με μαύρους, γκρίζους και ανοιχτόχρωμους ρόμβους"/></a></div>
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;">Οκτώ ή επτά, ανάλογα με το πώς διαβάζετε την εικόνα.</p>
<ul>
<li>Αν οι μαύροι ρόμβοι είναι οι <strong>πάνω</strong> έδρες, βλέπουμε τους κύβους από ψηλά. Οι μαύροι ρόμβοι είναι 2 + 4 + 2 = 8, άρα 8 κύβοι.</li>
<li>Αν οι ανοιχτόχρωμοι ρόμβοι είναι οι <strong>κάτω</strong> έδρες, βλέπουμε τους κύβους από χαμηλά. Οι ανοιχτόχρωμοι ρόμβοι είναι 3 + 3 + 1 = 7, άρα 7 κύβοι.</li>
</ul>
<p style="text-align: justify;">Το σχέδιο είναι κομμάτι μιας πλακόστρωσης με ρόμβους 60°, γνωστής ως <strong>αναστρέψιμοι κύβοι</strong> (reversible cubes). Διαβάζεται ως ισομετρική προβολή κύβων με δύο τρόπους και συγγενεύει με τον κύβο του Necker: η επίπεδη εικόνα δεν λέει ποια κορυφή είναι πιο κοντά μας.</p>
</details>
```
Evidence: Counted by labelling the regions by gray level: 8 black rhombi, 7 light rhombi, 9 + 9 side rhombi (8 cubes use 16 of the 18 sides, 7 cubes use 14). https://en.wikipedia.org/wiki/Rhombille_tiling : "can be interpreted as an isometric projection view of a set of cubes in two different ways, forming a reversible figure related to the Necker cube. In this context it is known as the 'reversible cubes' illusion".

## 18 — Τρία μπλεγμένα αδύνατα τρίγωνα: Είναι δεμένα ανά δύο ή μόνο όλα μαζί;
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Γίνεται?
```
NEW:
```
<div style="text-align: justify;">Τρία τρίγωνα, μπλε, πράσινο και κόκκινο, είναι μπλεγμένα μεταξύ τους. Μπορεί να υπάρξει στ’ αλήθεια ένα τέτοιο τρίγωνο; Και αν αφαιρέσουμε το ένα, μένουν δεμένα τα άλλα δύο;
```
Evidence: The post had only «Γίνεται?» (Latin question mark, no question).

OLD:
```
alt="▪ Μπλέξιμο"/></a></div>
```
NEW:
```
alt="Τρία τριγωνικά πλαίσια από δοκάρια, μπλε, πράσινο και κόκκινο, περασμένα το ένα μέσα στο άλλο"/></a></div>
<details style="margin-top: 14px;"><summary>Απάντηση</summary>
<p style="text-align: justify;"><strong>Κάθε τρίγωνο μόνο του</strong> είναι αδύνατο. Οι αποχρώσεις του δείχνουν τρεις όψεις που αλλάζουν ρόλο από δοκάρι σε δοκάρι, όπως στο <strong>τρίγωνο Penrose</strong>. Το σχεδίασε πρώτος ο Σουηδός Oscar Reutersvärd το 1934 και το έκαναν γνωστό τη δεκαετία του 1950 ο Lionel και ο Roger Penrose.</p>
<p style="text-align: justify;"><strong>Το μπλέξιμο</strong> όμως γίνεται. Στην εικόνα το μπλε περνά παντού πάνω από το κόκκινο, το κόκκινο πάνω από το πράσινο και το πράσινο πάνω από το μπλε. Άρα κανένα ζευγάρι δεν είναι δεμένο: αν βγάλουμε οποιοδήποτε τρίγωνο, τα άλλα δύο χωρίζουν, ενώ και τα τρία μαζί δεν λύνονται. Είναι οι <strong>δακτύλιοι του Borromeo</strong>. Με επίπεδους, απόλυτα στρογγυλούς κύκλους δεν κατασκευάζονται, αλλά με τρία συνηθισμένα τρίγωνα γίνονται.</p>
</details>
```
Evidence: Colour in an 11x11 px window at the six crossings: G/B (219,113) green 110 px; G/B (208,257) green 104; R/B (133,283) blue 109; R/B (240,222) blue 97; R/G (203,206) red 99; R/G (308,284) red 92. So blue over red twice, red over green twice, green over blue twice = cyclic, pairwise unlinked. Shades: each bar shows two of three shades, each shade L-shaped (Penrose tribar). https://en.wikipedia.org/wiki/Penrose_triangle : "first created by the Swedish artist Oscar Reutersvärd in 1934", "devised and popularized in the 1950s by psychiatrist Lionel Penrose and his son … Roger Penrose"; https://en.wikipedia.org/wiki/Borromean_rings : "It is impossible to realize them using circles in three-dimensional space"; "the Borromean rings can be realized by three triangles".

## TITLE 0: Τρίγωνο Kanizsa: Πόσα τρίγωνα είναι πράγματι σχεδιασμένα;
## TITLE 1: Ψευδαίσθηση Ebbinghaus: Ποιος από τους δύο πορτοκαλί κύκλους είναι μεγαλύτερος;
## TITLE 2: Ψευδαίσθηση Hering: Είναι ευθείες οι δύο κόκκινες γραμμές πάνω στις ακτίνες;
## TITLE 3: Ψευδαίσθηση Zöllner: Είναι παράλληλες οι λοξές μαύρες γραμμές;
## TITLE 4: Σχέδια που ζωντανεύουν κάτω από ένα φύλλο με γραμμές: Τι είναι το scanimation (βίντεο)
## TITLE 5: Δύο κόκκινες γραμμές σε ακτινωτό φόντο: Μια παραλλαγή της ψευδαίσθησης Hering
## TITLE 6: Εννέα βέλη σε εννέα κύκλους: Ποιο φτάνει ακριβώς στο κέντρο;
## TITLE 7: Ψευδαίσθηση Coffer: Βρείτε τους 16 κύκλους ανάμεσα στα ορθογώνια
## TITLE 8: Αδύνατος κυλινδρικός πύργος: Ποιοι κάθονται μέσα και ποιοι έξω;
## TITLE 9: Ψευδαίσθηση Ehrenstein: Είναι ευθείες οι πλευρές των τετραγώνων πάνω στους κύκλους;
## TITLE 10: Μαντίλι από χρωματιστά τρίγωνα: Γιατί μοιάζει να κυματίζει μια ακίνητη εικόνα;
## TITLE 11: Διάφανο τραπεζομάντιλο με ένα μήλο: Πού είναι το τραπέζι;
## TITLE 12: Αδύνατη πύλη, κύκλοι και πάτωμα: Τρεις οπτικές ψευδαισθήσεις σε μία εικόνα
## TITLE 13: Κιονίσκοι μπαλκονιού ή κάτι άλλο; Τι σχηματίζουν τα λευκά κενά ανάμεσά τους
## TITLE 14: Μαύρα σχήματα σε λευκό φόντο: Τι δείχνουν όλα μαζί;
## TITLE 15: Μαύρο κύπελλο: Τι σχηματίζουν οι λευκές περιοχές δεξιά και αριστερά του;
## TITLE 16: Αδύνατη στοά πάνω από τη λίμνη: Τι δεν πάει καλά με τις τέσσερις κολόνες;
## TITLE 17: Αναστρέψιμοι κύβοι: Πόσους κύβους βλέπετε στη στοίβα;
## TITLE 18: Τρία μπλεγμένα αδύνατα τρίγωνα: Είναι δεμένα ανά δύο ή μόνο όλα μαζί;

## NOTES
- 0 and il3#56: both stay. 0 is the classic Kanizsa figure (discs and outline triangle); il3#56 is a longer text with another drawing (concentric arcs, an AI picture).
- 2 and 5: both Hering type, but different drawings; both stay. 8 and il1#22 (impossible cylinder), 13 and il3#25/33, 15 and il1#55/il3#33/40 (Rubin type), 18 and il2#46 (Borromean rings): clearly different drawings; all stay.
- 14: the reading «open hand» is my own (no source found); the measured positions of the strip ends support it.
- 10: same technique and colours as the 2004 handkerchiefs of Kitaoka, but this arrangement was not found on his pages; not attributed.
- 8, 13, 16: artists searched, not found, not named.
- 11, 13: pictures are hosted at opticalillusion.files.wordpress.com (alive today); better to copy them to the blog.

## DESC
- 0: Το κλασικό σχέδιο του Kanizsa με τους τρεις μαύρους δίσκους, η ερώτηση πόσα τρίγωνα υπάρχουν και η εξήγηση για τα ψευδαισθητικά περιγράμματα.
- 1: Δύο πορτοκαλί κύκλοι, ο ένας ανάμεσα σε μεγάλους και ο άλλος ανάμεσα σε μικρούς γκρίζους κύκλους: σύγκριση με μέτρηση και η ιστορία της ψευδαίσθησης.
- 2: Δύο κόκκινες γραμμές πάνω σε μπλε ακτίνες: τι δείχνει η μέτρηση στην εικόνα και ποια εξήγηση έδωσε ο Ewald Hering το 1861.
- 3: Λοξές μαύρες γραμμές που τις κόβουν μικρές οριζόντιες και κατακόρυφες: μέτρηση της κλίσης τους και η ιστορία της ψευδαίσθησης του 1860.
- 4: Βίντεο του καναλιού brusspup με τυπωμένα σχέδια που μοιάζουν να κινούνται όταν γλιστρά πάνω τους ένα φύλλο με γραμμές, και πώς λειτουργεί η τεχνική.
- 5: Δύο κόκκινες γραμμές περνούν δίπλα στο κέντρο μιας δέσμης ακτίνων: ερώτηση, μέτρηση στην εικόνα και σύνδεση με την ψευδαίσθηση Hering.
- 6: Εννέα βέλη μπαίνουν σε ίσους κύκλους και ζητείται σε ποιον η μύτη βρίσκεται στο κέντρο. Η απάντηση δίνεται με μετρήσεις στην εικόνα.
- 7: Ένα μοτίβο που μοιάζει με φατνώματα πόρτας κρύβει 16 κύκλους. Βοήθεια για να τους δείτε, η θέση τους και η προέλευση της εικόνας.
- 8: Σχέδιο ενός πύργου από τούβλα με επτά ανθρώπους στα παράθυρα: ποιοι είναι στη μέσα πλευρά του τοίχου και ποιοι στην έξω;
- 9: Κόκκινα τετράγωνα πάνω σε ομόκεντρους κύκλους: είναι ευθείες οι πλευρές τους; Μέτρηση στην εικόνα και το όνομα της ψευδαίσθησης.
- 10: Μοτίβο από μαύρα, μπλε, λευκά και κιτρινοπράσινα τρίγωνα που μοιάζει να κυματίζει, και η εξήγηση της περιφερειακής ολίσθησης.
- 11: Φωτογραφία ενός διάφανου τραπεζομάντιλου με ένα μήλο επάνω του: τι ακριβώς βλέπουμε και ποιος σχεδίασε το αντικείμενο.
- 12: Μια πύλη, τέσσερα δαχτυλίδια από τετράγωνα και ένα πλακόστρωτο πάτωμα: τρεις γνωστές ψευδαισθήσεις στην ίδια εικόνα, με εξήγηση για την καθεμία.
- 13: Σχέδιο με επτά κιονίσκους ενός κιγκλιδώματος, όπου τα κενά ανάμεσά τους σχηματίζουν κάτι δικό τους: εναλλαγή μορφής και φόντου.
- 14: Λίγα μαύρα σχήματα σε λευκό φόντο δείχνουν μαζί κάτι πολύ γνωστό. Βοήθεια, απάντηση και τι συμπληρώνει ο εγκέφαλος.
- 15: Ένα μαύρο σχήμα σαν κύπελλο και δύο λευκές περιοχές γύρω του: μια εικόνα με δύο αναγνώσεις, παραλλαγή στο βάζο του Rubin.
- 16: Στοά με τέσσερις κολόνες και τρεις καμάρες πάνω από μια λίμνη: αν ακολουθήσετε τις κολόνες από τη βάση ως την κορυφή, κάτι δεν ταιριάζει.
- 17: Μια στοίβα από ρόμβους διαβάζεται με δύο τρόπους και ο αριθμός των κύβων αλλάζει. Πόσοι είναι στην κάθε περίπτωση και γιατί.
- 18: Τρία τριγωνικά πλαίσια περασμένα το ένα μέσα στο άλλο: αν μπορούν να υπάρξουν και τι συμβαίνει όταν αφαιρέσουμε το ένα.
