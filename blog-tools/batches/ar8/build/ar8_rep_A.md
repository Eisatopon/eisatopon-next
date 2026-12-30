# ar8 group A: posts 0–24

## DUP ar8#6 8065767402765105085 live 3767767764483187328
DELETE ar8#6, KEEP live 3767767764483187328 (finished, HTTP 200). Same example (π from random points in the square) and same history of the name; the live post has the formulas typed, a worked number and the correct story (Ulam played solitaire; ar8#6 says chess). The list of applications is in the finished live 7675905194785794994. Nothing of its own remains.

## DUP ar8#7 8855878489606705664 live 2529530637074034306
DELETE ar8#7, KEEP live 2529530637074034306 (finished, HTTP 200): same subject (what Hamiltonian Monte Carlo is), the live post has the definitions, Hamilton's equations and an example.

## DUP ar8#8 5562063951059636013 live 2529530637074034306
DELETE ar8#8, KEEP live 2529530637074034306: same subject, only general sentences; same picture as the live post.

## DUP ar8#10 7638835280446474864 live 1571888413687988157
DELETE ar8#10, KEEP live 1571888413687988157 (finished, HTTP 200): same article (automatic flash, Bayes, decision); the live version is the corrected one with Poisson model and laboratory, while ar8#10 states as a fact that cameras compute these probabilities.

## DUP ar8#13 954637962281297656 ar8#12 854106668665045329
DELETE ar8#13, KEEP ar8#12: the same text word for word, ar8#12 is fuller and bilingual. The picture of ar8#13 (no false formulas) is moved to ar8#12 by an edit.

## DUP ar8#21 7680243249932763263 ar8#18 2609337209744138768
DELETE ar8#21, KEEP ar8#18: percentages against percentage points, cut axes, samples, logic are all in ar8#18 with worked numbers and sources.

## DUP ar8#22 3942059244825233473 ar8#23 1977183002566299368
DELETE ar8#22, KEEP ar8#23 and ar8#20: half of ar8#22 is a shorter ar8#20 (how language models work, SFT, RLHF, calibration), the other half a list that ar8#23 develops (networks, anomalies, probabilities).

Kept although close: ar8#4 (S = k log W, life, Boltzmann brains) and ar8#5 (the kinetic Boltzmann equation, arrow of time); ar8#11 (2008, model assumptions) and ar8#12 (which models are used for crises); ar8#19 (definition of mathematical literacy) and ar8#18 (reading of numbers in the news); ar8#0 (kinds of machine learning) and ar8#2 (AI in mathematics).

## 0 — machine learning
OLD:
```
>εκατομμύρια φορές<
```
NEW:
```
>πολλές φορές<
```
Evidence: The number of training passes depends on model and data; «millions» as a general statement has no source. Softened.

OLD:
```
κατηγοριοποίηση πελατών.
```
NEW:
```
ομαδοποίηση πελατών με παρόμοιες συνήθειες.
```
Evidence: Classification into known categories is supervised learning; the unsupervised example is clustering (https://scikit-learn.org/stable/modules/clustering.html : «Clustering of unlabeled data»).

OLD:
```
>Υπερεκπαίδευση (Overfitting)<
```
NEW:
```
>Υπερπροσαρμογή (Overfitting)<
```
Evidence: Usual Greek term for overfitting; wording only.

OLD:
```
>αγγίζουν κάθε πτυχή της ζωής μας<
```
NEW:
```
>αγγίζουν πολλές πτυχές της ζωής μας<
```
Evidence: Overstatement softened; wording only.

OLD:
```
alt="1. Τι είναι η μηχανική μάθηση;"
```
NEW:
```
alt="Ψηφιακός εγκέφαλος από κόμβους και γραμμές, με τον τίτλο «Μηχανική Μάθηση: Πώς οι υπολογιστές μαθαίνουν από τα δεδομένα»"
```
Evidence: Alt text says what is seen (image 00_00).

## 1 — biometrics
OLD:
```
— αποτελούν πλέον ένα από τα πιο αξιόπιστα μέσα <
```
NEW:
```
— χρησιμοποιούνται πλέον ευρύτατα ως μέσα <
```
Evidence: Reliability differs between methods and algorithms and is measured by error rates (NIST FRTE, https://pages.nist.gov/frvt/html/frvt11.html); superlative without a source, softened.

OLD:
```
>γεωμετρικές μετασχηματίσεις<
```
NEW:
```
>γεωμετρικοί μετασχηματισμοί<
```
Evidence: Wrong Greek word form.

OLD:
```
>μοναδική καμπυλότητα<
```
NEW:
```
>ροή<
```
Evidence: See next edit (same sentence).

OLD:
```
</strong> των ραβδώσεων.</p>
```
NEW:
```
</strong> των ραβδώσεων, καθώς και τα σημεία όπου μια ράβδωση τελειώνει ή διακλαδίζεται.</p>
```
Evidence: Fingerprint matching compares minutiae (ridge endings and bifurcations) with position and angle, not a «unique curvature»: NIST Biometric Image Software, MINDTCT «automatically locates and records ridge ending and bifurcations in a fingerprint image», https://www.nist.gov/services-resources/software/nist-biometric-image-software-nbis

OLD:
```
για να ανιχνεύσει τα λεπτά μοτίβα των ινών της ίριδας.
```
NEW:
```
για να περιγράψει τα λεπτά μοτίβα της ίριδας. Στη μέθοδο του John Daugman το αποτέλεσμα είναι ένας κώδικας 2.048 bit.
```
Evidence: J. Daugman, How Iris Recognition Works, https://www.cl.cam.ac.uk/~jgd1000/irisrecog.pdf : 2-D Gabor wavelets, «A total of 2,048 such phase bits (256 bytes) are computed for each iris».

OLD:
```
απομονώνουν τα σταθερά χαρακτηριστικά της φωνής, ανεξάρτητα από τον τόνο ή τη διάθεση.
```
NEW:
```
αναζητούν τα σχετικά σταθερά χαρακτηριστικά της φωνής, αν και ο θόρυβος, η υγεία ή η διάθεση μπορούν να επηρεάσουν το αποτέλεσμα.
```
Evidence: «Independent of tone or mood» is an overstatement; speaker recognition degrades with emotion, health, channel and noise (WebSearch found no source for independence). Softened.

OLD:
```
>δεν αποθηκεύονται ως εικόνες<
```
NEW:
```
>συνήθως δεν συγκρίνονται ως εικόνες<
```
Evidence: Not always true that no images are stored: biometric passports store the picture itself, https://en.wikipedia.org/w/index.php?title=Biometric_passport&action=raw : «Only the digital image (usually in JPEG or JPEG 2000 format) of each biometric feature is actually stored in the chip».

OLD:
```
συνάρτηση συσχέτισης</strong>.</p>
```
NEW:
```
ομοιότητα συνημιτόνου</strong>. Για τους δυαδικούς κώδικες της ίριδας χρησιμοποιείται η απόσταση Hamming, δηλαδή το ποσοστό των bit που διαφέρουν.</p>
```
Evidence: Daugman (same paper): the test of statistical independence is the fractional Hamming distance; face templates are compared by a similarity score of feature vectors (e.g. ArcFace, https://arxiv.org/abs/1801.07698 , cosine similarity of normalised vectors).

OLD:
```
που επιτρέπουν στα συστήματα να βελτιώνονται με κάθε νέα είσοδο δεδομένων.
```
NEW:
```
των οποίων οι παράμετροι ρυθμίζονται με μεγάλα σύνολα παραδειγμάτων κατά την εκπαίδευση.
```
Evidence: The networks are trained beforehand and then produce templates (NIST FRTE tests fixed algorithms, https://pages.nist.gov/frvt/html/frvt11.html); they do not learn from each new scan as a rule.

OLD:
```
<strong data-end="2949" data-start="2926">μαθηματική ακρίβεια</strong>, η <strong data-end="2973" data-start="2953">ψηφιακή ασφάλεια</strong> δεν θα μπορούσε να υπάρξει.
```
NEW:
```
<strong>μαθηματικά</strong>, οι τεχνολογίες αυτές δεν θα υπήρχαν. Καμία, όμως, δεν είναι αλάνθαστη: το κατώφλι σύγκρισης ρυθμίζει την ισορροπία ανάμεσα σε λανθασμένες αποδοχές και λανθασμένες απορρίψεις.
```
Evidence: FMR/FNMR trade-off at a threshold, NIST FRTE 1:1, https://pages.nist.gov/frvt/html/frvt11.html (columns FNMR at a fixed FMR).

OLD:
```
alt="Πώς οι Μαθηματικοί Τύποι Χρησιμοποιούνται στα Βιομετρικά Δεδομένα"
```
NEW:
```
alt="Πρόσωπο γυναίκας με φωτεινές γραμμές και σημεία που συμβολίζουν την ψηφιακή ανάλυση των χαρακτηριστικών του"
```
Evidence: Alt text says what is seen (image 01_00).

## 2 — AI and mathematics
OLD:
```
<div class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-adyw6z r-135wba7 r-b88u0q" dir="ltr" style="border: 0px solid black; box-sizing: border-box; font-feature-settings: normal; font-kerning: auto; font-optical-sizing: auto; font-size-adjust: none; font-stretch: normal; font-variant-alternates: normal; font-variant-east-asian: normal; font-variant-emoji: normal; font-variant-numeric: normal; font-variant-position: normal; font-variation-settings: normal; font-weight: 700; line-height: 24px; list-style: none; margin: 1.3em 0px 0.6em; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: justify; white-space-collapse: preserve;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Εφαρμογές</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">της</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ΤΝ</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">στα</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Μαθηματικά</span></span></span></span></div><div class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-16dba41 r-1adg3ll r-1b5gpbm r-a8ghvy" dir="ltr" style="border: 0px solid black; box-sizing: border-box; font-feature-settings: normal; font-kerning: auto; font-optical-sizing: auto; font-size-adjust: none; font-stretch: normal; font-variant-alternates: normal; font-variant-east-asian: normal; font-variant-emoji: normal; font-variant-numeric: normal; font-variant-position: normal; font-variation-settings: normal; line-height: normal; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: justify; white-space-collapse: preserve;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Η</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">εκπαίδευση</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">της</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ΤΝ</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">στα</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μαθηματικά</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ανοίγει</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">την</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">πόρτα</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">σε</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">εντυπωσιακές</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">εφαρμογές:</span></span></span></span></div><ol dir="ltr" start="1" style="margin-block: 0px 1.25em; padding-inline-start: 2em;"><li style="margin-top: 0px;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Επίλυση</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Πολύπλοκων</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Προβλημάτων</span></span></span></div><div class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" dir="ltr" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: normal; font-kerning: auto; font-optical-sizing: auto; font-size-adjust: none; font-stretch: normal; font-variant-alternates: normal; font-variant-east-asian: normal; font-variant-emoji: normal; font-variant-numeric: normal; font-variant-position: normal; font-variation-settings: normal; line-height: 20px; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space-collapse: preserve;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Από</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">διαφορικές</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">εξισώσεις</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μέχρι</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">βελτιστοποίηση,</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">η</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ΤΝ</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μπορεί</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">να</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">χειριστεί</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">εργασίες</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">που</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">απαιτούν</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">βαθιά</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ανάλυση</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ή</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">τεράστιους</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">υπολογισμούς.</span></span></span></div></div></li><li style="margin-top: 0.8em;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Ανάλυση</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">και</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Πρόβλεψη</span></span></span></div><div class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" dir="ltr" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: normal; font-kerning: auto; font-optical-sizing: auto; font-size-adjust: none; font-stretch: normal; font-variant-alternates: normal; font-variant-east-asian: normal; font-variant-emoji: normal; font-variant-numeric: normal; font-variant-position: normal; font-variation-settings: normal; line-height: 20px; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space-collapse: preserve;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Στα</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">χρηματοοικονομικά,</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">για</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">παράδειγμα,</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">η</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ΤΝ</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">προβλέπει</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">τάσεις</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">αγοράς</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ή</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">βελτιστοποιεί</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">χαρτοφυλάκια,</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">βασιζόμενη</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">σε</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μαθηματικά</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μοντέλα.</span></span></span></div></div></li><li style="margin-top: 0.8em;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Αυτοματοποιημένες</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Αποδείξεις</span></span></span></div><div class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" dir="ltr" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: normal; font-kerning: auto; font-optical-sizing: auto; font-size-adjust: none; font-stretch: normal; font-variant-alternates: normal; font-variant-east-asian: normal; font-variant-emoji: normal; font-variant-numeric: normal; font-variant-position: normal; font-variation-settings: normal; line-height: 20px; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space-collapse: preserve;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Εργαλεία</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">όπως</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">το</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Lean</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ή</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">το</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Coq</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">βοηθούν</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">την</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ΤΝ</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">να</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">αποδεικνύει</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">θεωρήματα,</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">εξοικονομώντας</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">χρόνο</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">από</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">τους</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μαθηματικούς.</span></span></span></div></div></li><li style="margin-top: 0.8em;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Εξατομικευμένη</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Εκπαίδευση</span></span></span></div><div class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41" dir="ltr" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: normal; font-kerning: auto; font-optical-sizing: auto; font-size-adjust: none; font-stretch: normal; font-variant-alternates: normal; font-variant-east-asian: normal; font-variant-emoji: normal; font-variant-numeric: normal; font-variant-position: normal; font-variation-settings: normal; line-height: 20px; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space-collapse: preserve;"><div style="text-align: justify;"><span style="font-family: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">Η</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ΤΝ</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μπορεί</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">να</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">λειτουργήσει</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">σαν</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">"ψηφιακός</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">δάσκαλος",</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">αναγνωρίζοντας</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">τις</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">αδυναμίες</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ενός</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">μαθητή</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">και</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">προσφέροντας</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ασκήσεις</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">προσαρμοσμένες</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">στις</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">ανάγκες</span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"> </span></span><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a8ghvy r-1ay1djp r-clrlgt r-6dt33c r-1ftll1t" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3" style="border: 0px solid black; box-sizing: border-box; display: inline; font-feature-settings: inherit; font-kerning: inherit; font-optical-sizing: inherit; font-size-adjust: inherit; font-stretch: inherit; font-style: inherit; font-variant: inherit; font-variation-settings: inherit; font-weight: inherit; line-height: inherit; list-style: none; margin: 0px; min-width: 0px; overflow-wrap: break-word; padding: 0px; position: relative; text-align: inherit; white-space: inherit;">του.</span></span></span></div></div></li></ol>
```
NEW:
```
<div style="text-align: justify;"><b>Εφαρμογές της ΤΝ στα Μαθηματικά</b></div><div style="text-align: justify;">Η εκπαίδευση της ΤΝ στα μαθηματικά έχει ήδη πολλές εφαρμογές:</div><ol><li><div style="text-align: justify;"><b>Επίλυση σύνθετων προβλημάτων</b></div><div style="text-align: justify;">Από διαφορικές εξισώσεις μέχρι βελτιστοποίηση, η ΤΝ μπορεί να βοηθήσει σε εργασίες που απαιτούν ανάλυση ή πολλούς υπολογισμούς.</div></li><li><div style="text-align: justify;"><b>Ανάλυση και πρόβλεψη</b></div><div style="text-align: justify;">Στα χρηματοοικονομικά, για παράδειγμα, η ΤΝ χρησιμοποιείται για την εκτίμηση κινδύνου ή τη σύνθεση χαρτοφυλακίων με βάση μαθηματικά μοντέλα, χωρίς εγγύηση για τις μελλοντικές τιμές.</div></li><li><div style="text-align: justify;"><b>Έλεγχος αποδείξεων</b></div><div style="text-align: justify;">Εργαλεία όπως το Lean ή το Rocq (παλαιότερα Coq) ελέγχουν μηχανικά κάθε βήμα μιας απόδειξης. Έτσι μπορεί να επαληθευτεί και μια απόδειξη που πρότεινε ένα σύστημα ΤΝ.</div></li><li><div style="text-align: justify;"><b>Εξατομικευμένη εκπαίδευση</b></div><div style="text-align: justify;">Η ΤΝ μπορεί να λειτουργήσει σαν «ψηφιακός βοηθός», εντοπίζοντας αδυναμίες ενός μαθητή και προτείνοντας ασκήσεις προσαρμοσμένες στις ανάγκες του.</div></li></ol>
```
Evidence: (1) The block of about 160,000 characters is 4,000 characters of text wrapped word by word in 289 spans pasted from X (class css-1jxf684); it is replaced by the same list in clean HTML. (2) Facts: Lean and Rocq are proof assistants that check proofs, https://lean-lang.org/ and https://rocq-prover.org/ («The Rocq Prover (formerly named Coq)»). (3) «Predicts market trends» softened.

OLD:
```
να κατανοούν αριθμούς, να εκτελούν πράξεις και να προβλέπουν αποτελέσματα με εντυπωσιακή ακρίβεια.
```
NEW:
```
να αναγνωρίζουν μαθηματικά μοτίβα και να προβλέπουν αποτελέσματα. Η ακρίβεια δεν είναι δεδομένη: ένα μοντέλο μπορεί να κάνει λάθος ακόμη και σε απλές πράξεις, γι’ αυτό οι απαντήσεις χρειάζονται έλεγχο.
```
Evidence: Overstatement; models predict, they do not calculate exactly (GPT-4 page of OpenAI, https://openai.com/index/gpt-4-research/ : «still is not fully reliable»). Softened.

OLD:
```
Στο μέλλον, τα μηχανήματα μπορεί να λύνουν προβλήματα που σήμερα θεωρούμε άλυτα, να ανακαλύπτουν νέα θεωρήματα ή να μεταμορφώνουν την εκπαίδευση και την έρευνα. Οι δυνατότητες είναι απεριόριστες.
```
NEW:
```
Τον Ιούλιο του 2025 ένα σύστημα της Google DeepMind έλυσε πέντε από τα έξι προβλήματα της Διεθνούς Μαθηματικής Ολυμπιάδας και πήρε 35 από τους 42 βαθμούς, επίδοση χρυσού μεταλλίου. Στην έρευνα, τα συστήματα αυτά χρησιμοποιούνται όλο και περισσότερο ως βοηθοί, με τους μαθηματικούς να ελέγχουν τα αποτελέσματα.
```
Evidence: «The possibilities are unlimited» is empty and the sentence is out of date. DeepMind, July 2025: «solved five out of the six IMO problems perfectly, earning 35 total points, and achieving gold-medal level performance»; IMO President: «earning 35 out of a possible 42 points» https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/

OLD:
```
<b>Το Μέλλον: Μια Μαθηματική Επανάσταση</b>
```
NEW:
```
<b>Πού βρισκόμαστε</b>
```
Evidence: The paragraph now describes facts, not the future.

OLD:
```
Εδώ ξεκινά η εκπληκτική της δύναμη. 
```
NEW:
```

```
Evidence: Hype word.

OLD:
```
alt="Ξεκλειδώνοντας τα Μυστικά: Πώς η Τεχνητή Νοημοσύνη Κατακτά τα Μαθηματικά"
```
NEW:
```
alt="Φωτεινή γέφυρα με καμπύλες πάνω από ένα ποτάμι και η επιγραφή AI"
```
Evidence: Alt text says what is seen (image 02_00).

## 3 — Shannon entropy
OLD:
```
όλα τα πιθανά αποτελέσματα είναι σχεδόν ισοπίθανα και η αβεβαιότητα είναι μέγιστη.
```
NEW:
```
τα πιθανά αποτελέσματα είναι σχεδόν ισοπίθανα. Η εντροπία γίνεται μέγιστη ακριβώς όταν είναι όλα ισοπίθανα.
```
Evidence: For n outcomes H ≤ log n with equality only for the uniform distribution (Shannon 1948, property 2; computed for n = 2: H(0.5) = 1.0, H(0.99) = 0.0807931).

OLD:
```
all possible outcomes are nearly equally likely, and uncertainty is maximal.
```
NEW:
```
the possible outcomes are nearly equally likely. Entropy is maximal exactly when they are all equally likely.
```
Evidence: Same correction in the English version.

OLD:
```
μια ρίψη τίμιου νομίσματος έχει μεγαλύτερη εντροπία από μια ρίψη «πειραγμένου» νομίσματος που σχεδόν πάντα φέρνει το ίδιο αποτέλεσμα.
```
NEW:
```
μια ρίψη τίμιου νομίσματος έχει εντροπία 1 bit, ενώ μια ρίψη «πειραγμένου» νομίσματος που φέρνει κορώνα με πιθανότητα 99% έχει μόνο περίπου 0,08 bit.
```
Evidence: mpmath: −0.5·log2 0.5·2 = 1.0; −(0.99·log2 0.99 + 0.01·log2 0.01) = 0.0807931.

OLD:
```
tossing a fair coin has higher entropy than tossing a biased coin that almost always lands the same way.
```
NEW:
```
tossing a fair coin has an entropy of 1 bit, while tossing a biased coin that lands heads with probability 99% has only about 0.08 bits.
```
Evidence: Same numbers.

OLD:
```
<strong>πόση πληροφορία περιέχει ένα μήνυμα;</strong>
```
NEW:
```
<strong>πόση πληροφορία δίνει, κατά μέσο όρο, ένα μήνυμα από μια πηγή;</strong>
```
Evidence: Entropy is a property of the source (average), not of a single message; the text itself says «μέσο ποσό πληροφορίας».

OLD:
```
<strong>how much information does a message contain?</strong>
```
NEW:
```
<strong>how much information does a message from a source carry on average?</strong>
```
Evidence: Same.

OLD:
```
alt="Claude Shannon and the entropy formula representing information uncertainty."
```
NEW:
```
alt="Ο Claude Shannon δίπλα στον τύπο της εντροπίας H(x) = −Σ p(xᵢ) log_b p(xᵢ)"
```
Evidence: Greek alt text (image 03_00; the formula in the picture is correct, year range 1916–2001 correct).

## 4 — Boltzmann, S = k log W
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhA-IkRVHuhC0exanNe_KUr8KfAg7R7Vz_F3M0v6qM5uD_us_ovBekrOX8D6BJXTmm1Ojii4KBNAd0jq-UUpEm4vitkYNCY9lmA3STllF-3Bho_lO-UrxWZ8Td6rGZTqWNwRDhRl8QzLJ26VsE6XScWoWHrOiUgpKETLJE-WVJdSf8b9nNgWbtbXqF24RQ/s1024/9bdda8c8-a687-4e54-b456-c4ee8db68994.png" style="margin-left: 1em; margin-right: 1em;"><img alt="AI-style illustration of entropy, statistical mechanics, and Ludwig Boltzmann’s formula S = k log W" border="0" data-original-height="1024" data-original-width="1024" height="520" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhA-IkRVHuhC0exanNe_KUr8KfAg7R7Vz_F3M0v6qM5uD_us_ovBekrOX8D6BJXTmm1Ojii4KBNAd0jq-UUpEm4vitkYNCY9lmA3STllF-3Bho_lO-UrxWZ8Td6rGZTqWNwRDhRl8QzLJ26VsE6XScWoWHrOiUgpKETLJE-WVJdSf8b9nNgWbtbXqF24RQ/w640-h640/9bdda8c8-a687-4e54-b456-c4ee8db68994.png" width="520" /></a></div>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:378px;max-width:100%;" border="0" data-original-height="425" data-original-width="378" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi9_3Bumo3hRMRokCOXL2k9LFjzhCgj6dhae1TSrZALOD-d1__ApXnhPfF7nwKPIj6WFMGf1KAyL_k26B-Et9IJVHPjPAiCP5NKD1sT6KZaWAaepPupWRHj3LOWo2yHLeK-jBZU1md2qzRxnNj6ga48T9mFk1pa3yXX5mHrUg5SQE_cy50IjItRhftJYp8/s1600/Boltzmann-Ludwig.jpg" alt="Πορτρέτο του Λούντβιχ Μπόλτσμαν με γυαλιά και γενειάδα"/></div>
```
Evidence: The picture 04_00 is an AI-made bust that is not the one on the grave (false portrait of a real person, stated in its own alt text «AI-style illustration»). Replaced by the real portrait that ar8#5 already uses (image 05_01).

OLD:
```
<h1>Λούντβιχ Μπόλτσμαν, Εντροπία και η Στατιστική Εικόνα του Σύμπαντος</h1>
```
NEW:
```
<h2>Λούντβιχ Μπόλτσμαν, εντροπία και η στατιστική εικόνα του Σύμπαντος</h2>
```
Evidence: The page title is already the h1.

OLD:
```
<h1>Ludwig Boltzmann, Entropy, and the Statistical View of the Universe</h1>
```
NEW:
```
<h2>Ludwig Boltzmann, Entropy, and the Statistical View of the Universe</h2>
```
Evidence: Same.

OLD:
```
Πρόκειται για τον μαθηματικό ορισμό της <strong>εντροπίας</strong>,
ενός από τα θεμελιώδη μεγέθη της φυσικής.
```
NEW:
```
Πρόκειται για τη στατιστική έκφραση της <strong>εντροπίας</strong>,
ενός από τα θεμελιώδη μεγέθη της φυσικής. Η ιδέα είναι του Μπόλτσμαν, ενώ τη σημερινή μορφή του τύπου την έδωσε ο Μαξ Πλανκ γύρω στο 1900.
```
Evidence: Planck wrote the formula in this form about 1900: https://en.wikipedia.org/w/index.php?title=Boltzmann%27s_entropy_formula&action=raw : «originally formulated by Ludwig Boltzmann between 1872 and 1875, but later put into its current form by Max Planck in about 1900»; «each possible microstate of which is presumed to be equally probable».

OLD:
```
It is the mathematical definition of <strong>entropy</strong>,
one of the most fundamental concepts in physics.
```
NEW:
```
It is the statistical expression of <strong>entropy</strong>,
one of the most fundamental concepts in physics. The idea is Boltzmann’s; Max Planck wrote the formula in its present form around 1900.
```
Evidence: Planck wrote the formula in this form about 1900: https://en.wikipedia.org/w/index.php?title=Boltzmann%27s_entropy_formula&action=raw : «originally formulated by Ludwig Boltzmann between 1872 and 1875, but later put into its current form by Max Planck in about 1900»; «each possible microstate of which is presumed to be equally probable».

OLD:
```
με τον αριθμό <strong>W</strong> των δυνατών μικροσκοπικών καταστάσεων
ενός φυσικού συστήματος.
```
NEW:
```
με τον αριθμό <strong>W</strong> των δυνατών, ισοπίθανων μικροσκοπικών καταστάσεων
ενός φυσικού συστήματος (log είναι εδώ ο φυσικός λογάριθμος).
```
Evidence: Planck wrote the formula in this form about 1900: https://en.wikipedia.org/w/index.php?title=Boltzmann%27s_entropy_formula&action=raw : «originally formulated by Ludwig Boltzmann between 1872 and 1875, but later put into its current form by Max Planck in about 1900»; «each possible microstate of which is presumed to be equally probable». With k = 1.380649·10⁻²³ J/K the logarithm is natural.

OLD:
```
to the number <strong>W</strong> of possible microscopic states of a system.
```
NEW:
```
to the number <strong>W</strong> of possible, equally likely microscopic states of a system (here log is the natural logarithm).
```
Evidence: Planck wrote the formula in this form about 1900: https://en.wikipedia.org/w/index.php?title=Boltzmann%27s_entropy_formula&action=raw : «originally formulated by Ludwig Boltzmann between 1872 and 1875, but later put into its current form by Max Planck in about 1900»; «each possible microstate of which is presumed to be equally probable».

OLD:
```
οι νόμοι της θερμοδυναμικής δεν είναι απόλυτοι,
αλλά προκύπτουν στατιστικά
```
NEW:
```
ο δεύτερος νόμος της θερμοδυναμικής, η αύξηση της εντροπίας, δεν είναι απόλυτος,
αλλά προκύπτει στατιστικά
```
Evidence: The statistical character concerns the second law (increase of entropy); conservation of energy (first law) is not statistical. https://en.wikipedia.org/w/index.php?title=Second_law_of_thermodynamics&action=raw

OLD:
```
His revolutionary idea was that the laws of thermodynamics
are not absolute,
but emerge statistically
```
NEW:
```
His revolutionary idea was that the second law of thermodynamics, the increase of entropy,
is not absolute,
but emerges statistically
```
Evidence: The statistical character concerns the second law (increase of entropy); conservation of energy (first law) is not statistical. https://en.wikipedia.org/w/index.php?title=Second_law_of_thermodynamics&action=raw

OLD:
```
Με το περίφημο <strong>Θεώρημα H</strong>,
ο Μπόλτσμαν έδειξε
```
NEW:
```
Με το περίφημο <strong>Θεώρημα H</strong> (1872),
ο Μπόλτσμαν έδειξε, υπό ορισμένες υποθέσεις για τις συγκρούσεις των μορίων,
```
Evidence: Boltzmann 1872, with the assumption of molecular chaos: https://en.wikipedia.org/w/index.php?title=H-theorem&action=raw : «introduced by Ludwig Boltzmann in 1872»; the assumption of molecular chaos is discussed there.

OLD:
```
With his famous <strong>H-theorem</strong>,
Boltzmann showed
```
NEW:
```
With his famous <strong>H-theorem</strong> (1872),
Boltzmann showed, under certain assumptions about molecular collisions,
```
Evidence: Boltzmann 1872, with the assumption of molecular chaos: https://en.wikipedia.org/w/index.php?title=H-theorem&action=raw : «introduced by Ludwig Boltzmann in 1872»; the assumption of molecular chaos is discussed there.

OLD:
```
δεν είναι αποτέλεσμα «σκοπού»,
αλλά στατιστικής αναγκαιότητας.
```
NEW:
```
δεν είναι αποτέλεσμα «σκοπού»,
αλλά συντριπτικά πιθανότερη εξέλιξη.
```
Evidence: «Necessity» contradicts the text itself (the law is statistical, not absolute).

OLD:
```
but by statistical necessity.
```
NEW:
```
but by overwhelming probability.
```
Evidence: Same.

OLD:
```
Από αυτή τη θεώρηση προέκυψε και η
<strong>σταθερά του Μπόλτσμαν (k)</strong>,
```
NEW:
```
Με αυτή τη θεώρηση συνδέεται και η
<strong>σταθερά του Μπόλτσμαν (k)</strong>, την οποία εισήγαγε και υπολόγισε πρώτος ο Πλανκ,
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_constant&action=raw : quotes Planck, «although, to my knowledge, Boltzmann himself never introduced it», and says that Planck gave the first value in 1900–1901.

OLD:
```
From this framework emerged the
<strong>Boltzmann constant (k)</strong>,
which relates
```
NEW:
```
Linked to this framework is the
<strong>Boltzmann constant (k)</strong>, introduced and first evaluated by Planck,
which relates
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_constant&action=raw : quotes Planck, «although, to my knowledge, Boltzmann himself never introduced it», and says that Planck gave the first value in 1900–1901.

OLD:
```
Η ιδέα υποστηρίζει ότι, σε ένα άπειρο και χαοτικό σύμπαν,
υπάρχει μια απειροελάχιστη πιθανότητα
να σχηματιστεί
```
NEW:
```
Η ιδέα λέει ότι, σε ένα σύμπαν που θα διαρκούσε για πάντα,
υπάρχει μια απειροελάχιστη πιθανότητα
να σχηματιστεί
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_brain&action=raw : «Over a sufficiently long time, random fluctuations could cause particles to spontaneously form any structure»; used «to test our assumptions about thermodynamics and the development of the universe».

OLD:
```
μέσω τυχαίων κβαντικών διακυμάνσεων.
```
NEW:
```
μέσω τυχαίων διακυμάνσεων. Οι κοσμολόγοι τη χρησιμοποιούν ως νοητικό πείραμα, για να ελέγξουν τις θεωρίες τους.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_brain&action=raw : «Over a sufficiently long time, random fluctuations could cause particles to spontaneously form any structure»; used «to test our assumptions about thermodynamics and the development of the universe».

OLD:
```
In an infinite and chaotic universe,
there is
```
NEW:
```
In a universe that lasts forever,
there is
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_brain&action=raw : «Over a sufficiently long time, random fluctuations could cause particles to spontaneously form any structure»; used «to test our assumptions about thermodynamics and the development of the universe».

OLD:
```
through random fluctuations.
```
NEW:
```
through random fluctuations. Cosmologists use it as a thought experiment to test their theories.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_brain&action=raw : «Over a sufficiently long time, random fluctuations could cause particles to spontaneously form any structure»; used «to test our assumptions about thermodynamics and the development of the universe».

## 5 — Boltzmann equation
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhzbb91VsF76bLhFjqqb0w2kbkKVdH8UzVmNYEa6ryCfeS67h1H0hOZG58l8l6mHf41Sr-H5OPSn8qJ7tWD7K-Nci7AerFAbWPh-y-FtrlPnJjvbM5NYGt8rJzhzJMIQiQcPS-SxVLwdGYgzfoGli-pbQam2qbfL7e7-y0aCBki13VuGpMKCxiY-lNtBZw/s780/boltzmann-denklemi.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="470" data-original-width="780" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhzbb91VsF76bLhFjqqb0w2kbkKVdH8UzVmNYEa6ryCfeS67h1H0hOZG58l8l6mHf41Sr-H5OPSn8qJ7tWD7K-Nci7AerFAbWPh-y-FtrlPnJjvbM5NYGt8rJzhzJMIQiQcPS-SxVLwdGYgzfoGli-pbQam2qbfL7e7-y0aCBki13VuGpMKCxiY-lNtBZw/s1600/boltzmann-denklemi.webp" alt="Ο κόσμος γίνεται πιο περίπλοκος — η εξίσωση Boltzmann μας το αποδεικνύει"/></a></div>
```
NEW:
```

```
Evidence: Image 05_00 is an AI-made decoration with formulas without meaning («0 − z − 2/2», «Volum», «K Q·2-») and an unrelated curved grid; removed, the real portrait of Boltzmann stays in the article.

OLD:
```
Δεν υπάρχει πουθενά στο σύμπαν τέλεια ισορροπία — και αυτό σημαίνει πως η <strong data-end="509" data-start="497">εντροπία</strong>, δηλαδή η τάση για αυξανόμενη αταξία και πολυπλοκότητα, αυξάνεται συνεχώς.
```
NEW:
```
Σε ένα απομονωμένο σύστημα που δεν έχει φτάσει σε ισορροπία, η <strong>εντροπία</strong>, δηλαδή με απλά λόγια το πόσες μικροσκοπικές διατάξεις αντιστοιχούν στην ίδια εικόνα, τείνει να αυξάνεται.
```
Evidence: Entropy is a quantity, not a «tendency», and it is not complexity. Aaronson, Carroll, Ouellette, https://arxiv.org/abs/1405.6903 : «In contrast to entropy, which increases monotonically, the "complexity" … of closed systems seems intuitively to increase at first and then decrease as equilibrium is approached», with coffee and cream as model.

OLD:
```
μας υπενθυμίζει αυτή την αλήθεια, βαθιά ριζωμένη στα θεμέλια της φυσικής.
```
NEW:
```
περιγράφει πώς ένα αέριο οδεύει προς αυτή την ισορροπία.
```
Evidence: What the kinetic equation does: https://en.wikipedia.org/w/index.php?title=Boltzmann_equation&action=raw

OLD:
```
Η αυξανόμενη πολυπλοκότητα αφορά όχι μόνο την καθημερινότητά μας, αλλά και τη φύση της ίδιας της πραγματικότητας, όπως την κατανοούμε μέσα από τα μαθηματικά και τη φυσική.
```
NEW:
```
Η εικόνα αυτή θυμίζει ένα παλιό ερώτημα της φυσικής: πώς περιγράφουμε με μαθηματικά ένα σύστημα με τεράστιο πλήθος σωματιδίων; Η αναλογία είναι χαλαρή, αφού η πολυπλοκότητα μιας κοινωνίας δεν είναι το ίδιο με την εντροπία ενός αερίου.
```
Evidence: The text identified social complexity with entropy; no source supports it. Aaronson, Carroll, Ouellette, https://arxiv.org/abs/1405.6903 : «In contrast to entropy, which increases monotonically, the "complexity" … of closed systems seems intuitively to increase at first and then decrease as equilibrium is approached», with coffee and cream as model.

OLD:
```
Μελέτησε τη συμπεριφορά των αερίων και των υγρών σε ατομικό επίπεδο
```
NEW:
```
Μελέτησε τη συμπεριφορά των αερίων σε μοριακό επίπεδο
```
Evidence: The Boltzmann equation is the kinetic equation of a dilute gas (arXiv 2408.07818: «from the hard sphere system for rarefied gas»).

OLD:
```
δημιούργησε μια εξίσωση — την περίφημη εξίσωση Boltzmann —
```
NEW:
```
διατύπωσε το 1872 μια εξίσωση — την περίφημη εξίσωση Boltzmann —
```
Evidence: https://en.wikipedia.org/w/index.php?title=Boltzmann_equation&action=raw : «devised by Ludwig Boltzmann in 1872».

OLD:
```
προς την αύξηση της αταξίας, δηλαδή της εντροπίας.</p>
```
NEW:
```
προς μεγαλύτερη εντροπία, αφού οι ανακατεμένες διατάξεις είναι ασύγκριτα περισσότερες από τις ξεχωρισμένες.</p>
```
Evidence: Boltzmann’s counting, S = k log W, https://en.wikipedia.org/w/index.php?title=Boltzmann%27s_entropy_formula&action=raw

OLD:
```
Ο Μπόλτζμαν έδειξε πως η απάντηση βρίσκεται στις αμέτρητες συγκρούσεις
```
NEW:
```
Ο Μπόλτζμαν υποστήριξε πως η απάντηση βρίσκεται στη στατιστική: στις αμέτρητες συγκρούσεις
```
Evidence: The derivation needs the molecular-chaos assumption; the objection of reversibility (Loschmidt) and recurrence (Zermelo) were raised against it, https://en.wikipedia.org/w/index.php?title=H-theorem&action=raw

OLD:
```
Μας διδάσκει πως η πολυπλοκότητα ενός συστήματος — που ο Μπόλτζμαν ονόμασε <strong data-end="3281" data-start="3269">εντροπία</strong> — αυξάνεται σταδιακά
```
NEW:
```
Από αυτήν προκύπτει, με το λεγόμενο θεώρημα Η, ότι η <strong>εντροπία</strong> του αερίου — όρος που είχε εισαγάγει ο Ρούντολφ Κλαούζιους το 1865 — αυξάνεται σταδιακά
```
Evidence: The name entropy was given by Clausius in 1865: https://en.wikipedia.org/w/index.php?title=Entropy&action=raw

OLD:
```
Ο διάσημος μαθηματικός David Hilbert αφιέρωσε χρόνια προσπαθώντας να βρει γενική λύση αυτής της εξίσωσης, χωρίς όμως οριστική επιτυχία, κάτι που δείχνει τη βαθιά πρόκληση που κρύβει αυτή η θεωρία.
```
NEW:
```
Η μαθηματική μελέτη της εξίσωσης αποδείχθηκε πολύ δύσκολη. Ο David Hilbert έθεσε το 1900, στο έκτο από τα περίφημα προβλήματά του, το ερώτημα πώς περνά κανείς αυστηρά από την ατομική εικόνα στους νόμους κίνησης των συνεχών μέσων. Το 1989 οι DiPerna και Lions απέδειξαν την ύπαρξη γενικευμένων λύσεων για όλους τους χρόνους, ενώ το 2025 οι Deng, Hani και Ma δημοσίευσαν εργασία που συνδέει τους νόμους του Νεύτωνα με τις εξισώσεις των ρευστών μέσω της εξίσωσης Boltzmann.
```
Evidence: No source for «years of trying to find a general solution». https://en.wikipedia.org/w/index.php?title=Boltzmann_equation&action=raw : DiPerna & Lions, «On the Cauchy Problem for Boltzmann Equations: Global Existence and Weak Stability», Annals of Mathematics 1989; Hilbert’s sixth problem quoted there: «the limiting processes … which lead from the atomistic view to the laws of motion of continua»; https://arxiv.org/abs/2503.01800 (3 March 2025): «we rigorously derive the fundamental PDEs of fluid mechanics … by way of Boltzmann’s kinetic theory».

OLD:
```
Όσο το μείγμα εξελίσσεται, η εντροπία αυξάνεται, δηλαδή η πολυπλοκότητα αυξάνεται, και το σύστημα πλησιάζει την ισορροπία του, όπου η εντροπία σταθεροποιείται.
```
NEW:
```
Όσο το μείγμα εξελίσσεται, η εντροπία αυξάνεται και το σύστημα πλησιάζει την ισορροπία του, όπου η εντροπία σταθεροποιείται. Η πολυπλοκότητα, αντίθετα, δεν αυξάνεται συνεχώς: οι περίτεχνοι στρόβιλοι του γάλακτος εμφανίζονται στην αρχή και χάνονται όταν ο καφές γίνει ομοιόμορφος.
```
Evidence: Aaronson, Carroll, Ouellette, https://arxiv.org/abs/1405.6903 : «In contrast to entropy, which increases monotonically, the "complexity" … of closed systems seems intuitively to increase at first and then decrease as equilibrium is approached», with coffee and cream as model.

OLD:
```
τη θεμελιώδη τάση του σύμπαντος προς την αύξηση της αταξίας και της πολυπλοκότητας.
```
NEW:
```
γιατί τα απομονωμένα συστήματα κινούνται προς την ισορροπία και την αύξηση της εντροπίας.
```
Evidence: Aaronson, Carroll, Ouellette, https://arxiv.org/abs/1405.6903 : «In contrast to entropy, which increases monotonically, the "complexity" … of closed systems seems intuitively to increase at first and then decrease as equilibrium is approached», with coffee and cream as model.

OLD:
```
Η εξίσωση Boltzmann είναι μια διαρκής υπενθύμιση πως ο κόσμος γύρω μας γίνεται όλο και πιο σύνθετος, κι εμείς καλούμαστε να το κατανοήσουμε και να το αντιμετωπίσουμε.
```
NEW:
```
Η εξίσωση Boltzmann δείχνει κάτι βαθύ: από απλούς και αντιστρέψιμους νόμους για τα σωματίδια μπορεί να προκύψει, στατιστικά, μια καθαρή κατεύθυνση για το σύνολο.
```
Evidence: The equation does not say that the world becomes more complex (see above).

OLD:
```
Η εξίσωση Boltzmann: μια γέφυρα προς την κατανόηση της πολυπλοκότητας
```
NEW:
```
Η εξίσωση Boltzmann: από τα μόρια στην εικόνα του συνόλου
```
Evidence: Same correction in the heading.

OLD:
```
Η κατεύθυνση του χρόνου και η πολυπλοκότητα της φύσης
```
NEW:
```
Η κατεύθυνση του χρόνου
```
Evidence: Same.

OLD:
```
alt="Ο Μπόλτζμαν και τα θεμέλια της στατιστικής φυσικής"
```
NEW:
```
alt="Πορτρέτο του Λούντβιχ Μπόλτζμαν με γυαλιά και γενειάδα"
```
Evidence: Alt text says what is seen (image 05_01).

## 9 — Alison Etheridge
OLD:
```
alt="Alison Etheridge and the Mathematics of Evolution: How Probability Explains Population Genetics"
```
NEW:
```
alt="Η Alison Etheridge μπροστά σε πίνακα με την τυχαία διαδρομή μιας κίνησης Brown και τον τύπο u(x) = E[f(B)]"
```
Evidence: Image 09_00: photograph; the board shows the Dirichlet problem Δu = 0 in D, u = f on ∂D and its solution by Brownian motion (correct).

OLD:
```
Και ακριβώς εδώ εμφανίζεται μια από τις πιο καθοριστικές μορφές της σύγχρονης Πιθανοθεωρίας:

```
NEW:
```
Σε αυτό το σημείο συναντιούνται οι Πιθανότητες με τη Γενετική Πληθυσμών, το πεδίο στο οποίο εργάζεται

```
Evidence: Superlative without a source replaced by the facts, https://en.wikipedia.org/w/index.php?title=Alison_Etheridge&action=raw («Much of her recent research is concerned with mathematical models of population genetics»).

OLD:
```
>Alison Etheridge</a></b>.
    Το έργο της έδωσε αυστηρά μαθηματικά θεμέλια στον τρόπο
```
NEW:
```
>Alison Etheridge</a></b>, καθηγήτρια Πιθανοτήτων στο Πανεπιστήμιο της Οξφόρδης και μέλος της Royal Society.
    Το έργο της μελετά με αυστηρά μαθηματικά τον τρόπο
```
Evidence: https://en.wikipedia.org/w/index.php?title=Alison_Etheridge&action=raw : «is Professor of Probability … University of Oxford», «Fellow of the Royal Society (FRS) in 2015». The foundations were laid by others (Fisher, Wright, Kimura, Fleming–Viot, Kingman).

OLD:
```
οι γονιδιακές συχνότητες <b>ταλαντώνονται</b>
```
NEW:
```
οι γονιδιακές συχνότητες <b>μεταβάλλονται τυχαία</b>
```
Evidence: «Oscillate» is wrong for genetic drift, https://en.wikipedia.org/w/index.php?title=Genetic_drift&action=raw

OLD:
```
Η Etheridge έδειξε με μεγάλη καθαρότητα κάτι που είναι βαθύ:
    πώς μπορούμε
```
NEW:
```
Στα μοντέλα που μελετά η Etheridge φαίνεται κάτι βαθύ:
    πώς μπορούμε
```
Evidence: The passage from discrete reproduction to diffusions is older (Fisher, Wright, Kimura, Feller).

OLD:
```
<h2>Το μεγάλο επίτευγμα: από το μικροσκοπικό στο μακροσκοπικό</h2>
```
NEW:
```
<h2>Από το μικροσκοπικό στο μακροσκοπικό</h2>
```
Evidence: Same reason.

OLD:
```
(αναδρομή στους προγόνους ενός δείγματος)</li>
  </ul>
```
NEW:
```
(αναδρομή στους προγόνους ενός δείγματος, θεωρία που θεμελίωσε ο John Kingman το 1982)</li>
  </ul>
  <p>
    Με τους Nick Barton και Amandine Véber πρότεινε το 2010 ένα μοντέλο για πληθυσμούς
    απλωμένους στον χώρο, μια χωρική εκδοχή της διαδικασίας Fleming–Viot.
  </p>
```
Evidence: Barton, Etheridge, Véber, «A new model for evolution in a spatial continuum», Electron. J. Probab. 15 (2010) 162–216, https://arxiv.org/abs/0904.0210v3 ; abstract: «can be thought of as a spatial version of the Lambda-Fleming-Viot process»; coalescent: https://en.wikipedia.org/w/index.php?title=Coalescent_theory&action=raw : «can be primarily attributed to John Kingman».

OLD:
```
<li><b>coalescent theory</b></li>
  </ul>
```
NEW:
```
<li><b>coalescent theory</b> (founded by John Kingman in 1982)</li>
  </ul>
  <p>
    With Nick Barton and Amandine Véber she proposed in 2010 a model for populations
    spread over space, a spatial version of the Fleming–Viot process.
  </p>
```
Evidence: Barton, Etheridge, Véber, «A new model for evolution in a spatial continuum», Electron. J. Probab. 15 (2010) 162–216, https://arxiv.org/abs/0904.0210v3 ; abstract: «can be thought of as a spatial version of the Lambda-Fleming-Viot process»; coalescent: https://en.wikipedia.org/w/index.php?title=Coalescent_theory&action=raw : «can be primarily attributed to John Kingman».

OLD:
```
<h2>Mid-scroll σκέψη</h2>
```
NEW:
```
<h2>Μια ερώτηση</h2>
```
Evidence: AI residue («mid-scroll»).

OLD:
```
<h2>Mid-scroll pause</h2>
```
NEW:
```
<h2>A question</h2>
```
Evidence: AI residue.

OLD:
```
Οι ιδέες αυτές δεν έμειναν στη θεωρία. Στη στατιστική γενετική,
```
NEW:
```
Οι στοχαστικές διεργασίες δεν έμειναν στη θεωρία. Στη στατιστική γενετική,
```
Evidence: Not to be read as Etheridge’s own applications.

OLD:
```
πολλές από τις στοχαστικές ιδέες της Etheridge (particle systems, mean-field limits)
    εμφανίζονται σήμερα σε:
```
NEW:
```
συγγενικές έννοιες, όπως τα συστήματα σωματιδίων και τα όρια μέσου πεδίου,
    εμφανίζονται σήμερα και σε:
```
Evidence: No source that these methods come from Etheridge’s work; the concepts are only shared.

OLD:
```
<li>ensemble learning</li>
  </ul>

  <p>
    Ακόμη κι έννοιες όπως “branching” και “coalescence”
    θυμίζουν δομές που εμφανίζονται σε evolutionary strategies,
    population-based training και neural architecture search.</p>
```
NEW:
```
</ul>
  <p>
    Πρόκειται για κοινή μαθηματική γλώσσα και όχι για εφαρμογές του δικού της έργου.</p>
```
Evidence: Analogies without a source removed.

OLD:
```
Many concepts studied in Etheridge’s work — particle systems and mean-field limits —
    naturally inspire key tools in modern ML:
```
NEW:
```
Related concepts, such as particle systems and mean-field limits,
    also appear in modern ML:
```
Evidence: Same as in Greek.

OLD:
```
<li>ensemble learning</li>
  </ul>

  <p>
    Even coalescent and branching structures echo in evolutionary strategies,
    population-based training, and neural architecture search.
  </p>
```
NEW:
```
</ul>
  <p>
    This is a shared mathematical language, not an application of her own work.
  </p>
```
Evidence: Same.

OLD:
```
stands out as one of the most influential figures
    in 
```
NEW:
```
works, Professor of Probability at the University of Oxford and Fellow of the Royal Society. Her field is
    
```
Evidence: https://en.wikipedia.org/w/index.php?title=Alison_Etheridge&action=raw

OLD:
```
Her work gave rigorous mathematical foundations to how 
```
NEW:
```
Her work studies with rigorous mathematics how 
```
Evidence: https://en.wikipedia.org/w/index.php?title=Alison_Etheridge&action=raw

OLD:
```
Etheridge clarified something deep:
    how to start
```
NEW:
```
The models she studies show something deep:
    how to start
```
Evidence: Same as in Greek.

OLD:
```
<h2>The key achievement: from microscopic randomness to macroscopic laws</h2>
```
NEW:
```
<h2>From microscopic randomness to macroscopic laws</h2>
```
Evidence: Same.

OLD:
```
especially in large populations —
    randomness
```
NEW:
```
especially in finite populations —
    randomness
```
Evidence: Drift is stronger in small populations, https://en.wikipedia.org/w/index.php?title=Genetic_drift&action=raw

OLD:
```
ειδικά όταν μιλάμε για μεγάλους πληθυσμούς —
```
NEW:
```
ακόμη και όταν μιλάμε για μεγάλους πληθυσμούς —
```
Evidence: The effect of chance is smaller, not larger, in large populations, https://en.wikipedia.org/w/index.php?title=Genetic_drift&action=raw

## 11 — 2008 crisis and models
OLD:
```
Το <i>Slate</i> επιστρέφει σε αυτή τη συζήτηση, υπενθυμίζοντας το παράδοξο:
<strong>σχεδόν κανείς δεν είχε προβλέψει την κατάρρευση.<span></span></strong>
```
NEW:
```
Η συζήτηση επιστρέφει συχνά στο ίδιο παράδοξο:
<strong>ελάχιστοι είχαν προειδοποιήσει για την κατάρρευση.<span></span></strong>
```
Evidence: The Slate article and the quoted sentence could not be found (WebSearch in French and English, slate.fr answers 403 to scripts); an untraceable quotation is removed. Replacement: D. Viniar, CFO of Goldman Sachs, August 2007, quoted in Dowd, Cotter, Humphrey, https://arxiv.org/abs/1103.5672 : «We were seeing things that were 25-standard deviation moves, several days in a row». mpmath: P(Z > 25) = 3.0567e-138, that is one day in 3.2715e+137, with 252 trading days 1.2982e+135 years.

OLD:
```
μοιάζει — όπως αναφέρεται — με <b>ταχύμετρο αυτοκινήτου που έχει χαλάσει</b>.
Ο δείκτης
```
NEW:
```
μπορεί να μοιάζει με <b>ταχύμετρο αυτοκινήτου που έχει χαλάσει</b>.
Ο δείκτης
```
Evidence: The Slate article and the quoted sentence could not be found (WebSearch in French and English, slate.fr answers 403 to scripts); an untraceable quotation is removed. Replacement: D. Viniar, CFO of Goldman Sachs, August 2007, quoted in Dowd, Cotter, Humphrey, https://arxiv.org/abs/1103.5672 : «We were seeing things that were 25-standard deviation moves, several days in a row». mpmath: P(Z > 25) = 3.0567e-138, that is one day in 3.2715e+137, with 252 trading days 1.2982e+135 years.

OLD:
```
« Ένας κόσμος αποκομμένος από την εμπειρική πραγματικότητα,
εξαρτημένος από εργαλεία μεροληπτικά και ανεπαρκή. »
```
NEW:
```
«Βλέπαμε κινήσεις 25 τυπικών αποκλίσεων, αρκετές ημέρες στη σειρά», είπε τον Αύγουστο του 2007 ο οικονομικός διευθυντής της Goldman Sachs, David Viniar. Αν οι αποδόσεις ακολουθούσαν την κανονική κατανομή, μία τέτοια πτώση θα συνέβαινε περίπου μία φορά στα 10<sup>135</sup> χρόνια. Άρα η υπόθεση ήταν λάθος, όχι οι πράξεις.
```
Evidence: The Slate article and the quoted sentence could not be found (WebSearch in French and English, slate.fr answers 403 to scripts); an untraceable quotation is removed. Replacement: D. Viniar, CFO of Goldman Sachs, August 2007, quoted in Dowd, Cotter, Humphrey, https://arxiv.org/abs/1103.5672 : «We were seeing things that were 25-standard deviation moves, several days in a row». mpmath: P(Z > 25) = 3.0567e-138, that is one day in 3.2715e+137, with 252 trading days 1.2982e+135 years.

OLD:
```
A recent article in <i>Slate</i> highlights the paradox:
<strong>almost nobody saw it coming.</strong>
```
NEW:
```
The debate keeps returning to the same paradox:
<strong>very few had warned about it.</strong>
```
Evidence: The Slate article and the quoted sentence could not be found (WebSearch in French and English, slate.fr answers 403 to scripts); an untraceable quotation is removed. Replacement: D. Viniar, CFO of Goldman Sachs, August 2007, quoted in Dowd, Cotter, Humphrey, https://arxiv.org/abs/1103.5672 : «We were seeing things that were 25-standard deviation moves, several days in a row». mpmath: P(Z > 25) = 3.0567e-138, that is one day in 3.2715e+137, with 252 trading days 1.2982e+135 years.

OLD:
```
Modern finance, the article claims, operates like a <b>broken speedometer</b>:
```
NEW:
```
Modern finance can work like a <b>broken speedometer</b>:
```
Evidence: The Slate article and the quoted sentence could not be found (WebSearch in French and English, slate.fr answers 403 to scripts); an untraceable quotation is removed. Replacement: D. Viniar, CFO of Goldman Sachs, August 2007, quoted in Dowd, Cotter, Humphrey, https://arxiv.org/abs/1103.5672 : «We were seeing things that were 25-standard deviation moves, several days in a row». mpmath: P(Z > 25) = 3.0567e-138, that is one day in 3.2715e+137, with 252 trading days 1.2982e+135 years.

OLD:
```
“A world disconnected from empirical reality, dependent on biased and imprecise tools.”
```
NEW:
```
“We were seeing things that were 25-standard deviation moves, several days in a row,” said David Viniar, chief financial officer of Goldman Sachs, in August 2007. If returns followed the normal distribution, one such fall would happen about once in 10<sup>135</sup> years. So the assumption was wrong, not the arithmetic.
```
Evidence: The Slate article and the quoted sentence could not be found (WebSearch in French and English, slate.fr answers 403 to scripts); an untraceable quotation is removed. Replacement: D. Viniar, CFO of Goldman Sachs, August 2007, quoted in Dowd, Cotter, Humphrey, https://arxiv.org/abs/1103.5672 : «We were seeing things that were 25-standard deviation moves, several days in a row». mpmath: P(Z > 25) = 3.0567e-138, that is one day in 3.2715e+137, with 252 trading days 1.2982e+135 years.

OLD:
```
Μαύροι κύκνοι εμφανίζονται σπάνια, αλλά ανατρέπουν τα πάντα.
```
NEW:
```
Οι «μαύροι κύκνοι», δηλαδή τα σπάνια και απρόβλεπτα γεγονότα, μπορούν να ανατρέψουν τα πάντα.
```
Evidence: Term explained; wording only.

OLD:
```
 (άνοιξε για συνέχεια)</summary>
```
NEW:
```
</summary>
```
Evidence: The block is open from the start (<details open>), so the instruction is meaningless.

OLD:
```
alt="illustration representing financial markets instability and failed mathematical predictions."
```
NEW:
```
alt="Κόκκινο βέλος που κατεβαίνει πάνω σε πλέγμα και η επιγραφή «2008 - ?»"
```
Evidence: Greek alt text, what is seen (image 11_00).

## 12 — mathematics and financial crises
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi8dqzXepX5B8a7mB87x82uB3zttxIjKeDFBLrsIwgR4uEG_vWOq1A3BLxmLF9dBoh2qvq6o1Tk1GuroavGZ594uLpZH11qmB-22ystRYTGpiiOn-yZyp6mdxrQ85LWGG6tBObDH8cxGDRy3IXXm6ZiQPT1EhZNtNGlwzUmc0ndswctM4uDINJQaXDmkq0/s818/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-11-19%20194402.png" style="margin-left: 1em; margin-right: 1em;"><img alt="City skyline with storm clouds, stock charts, and mathematical graphs symbolizing models used to predict financial crises." border="0" data-original-height="816" data-original-width="818" height="520" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi8dqzXepX5B8a7mB87x82uB3zttxIjKeDFBLrsIwgR4uEG_vWOq1A3BLxmLF9dBoh2qvq6o1Tk1GuroavGZ594uLpZH11qmB-22ystRYTGpiiOn-yZyp6mdxrQ85LWGG6tBObDH8cxGDRy3IXXm6ZiQPT1EhZNtNGlwzUmc0ndswctM4uDINJQaXDmkq0/w640-h638/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-11-19%20194402.png" width="520" /></a></div>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:410px;max-width:100%;" border="0" data-original-height="415" data-original-width="410" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjzrHebiy5SQ59IzV04HymxJGvjjpWqKSCx0FZIrUX_8D_aF_-MP99Sf-2UfG7wAm1pzQ_876peCN05zEP7O1jQhRqrf3W8pcC4yVZI_c2_2u51WPf0PiQf8vakQyyFytIqfxxgmSHJwturT7WLOwC32BGL6glMwWUq-NpM9b7n4dpfDEDcGc7a5p0ohm4/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-09-17%20073634.png" alt="Άνθρωπος βαδίζει σε φωτεινή γέφυρα πάνω από μια πόλη, με ένα διάγραμμα τιμών στο δάπεδο"/></div>
```
Evidence: Image 12_00 is a screenshot of an AI picture: garbled formulas («(Λₖ·S) = 0ₙ=7)», «Aₓ⟨R⟩+y=2») and the arrows of a picture viewer at the edges. Replaced by the picture of the deleted duplicate ar8#13 (image 13_00, no false formulas).

OLD:
```
υπολογίζονται με στατιστικά μοντέλα για να εκτιμήσουν τον
      «φόβο» της αγοράς.
```
NEW:
```
ο VIX υπολογίζεται από τις τιμές δικαιωμάτων προαίρεσης στον δείκτη S&amp;P 500 και δείχνει
      πόση μεταβλητότητα περιμένει η αγορά για τις επόμενες 30 ημέρες. Γι’ αυτό τον λένε «δείκτη φόβου».
```
Evidence: https://en.wikipedia.org/w/index.php?title=VIX&action=raw : «derived from S&P 500 options for the 30 days following the measurement date», expected volatility.

OLD:
```
computed by statistical models to quantify the
      market’s level of “fear”.
```
NEW:
```
the VIX is computed from prices of S&amp;P 500 options and shows
      how much volatility the market expects over the next 30 days. Hence its nickname “fear index”.
```
Evidence: https://en.wikipedia.org/w/index.php?title=VIX&action=raw : «derived from S&P 500 options for the 30 days following the measurement date», expected volatility.

OLD:
```
περιγράφονται από συναρτήσεις τύπου:
```
NEW:
```
μπορεί να σχηματίζεται φούσκα. Σημείο σύγκρισης είναι η εκθετική αύξηση με σταθερό ρυθμό r:
```
Evidence: The function P₀e^{rt} is ordinary compound growth with constant rate r; it is not a sign of a bubble by itself. A bubble needs a price that grows faster than the fundamentals (d ln P/dt = r computed with sympy).

OLD:
```
<br />
      μέχρι να καταρρεύσουν.
```
NEW:
```
<br />
      Από μόνη της δεν αποτελεί φούσκα. Σημάδι κινδύνου είναι ένας ρυθμός που επιταχύνεται χωρίς αντίστοιχη οικονομική βάση.
```
Evidence: The function P₀e^{rt} is ordinary compound growth with constant rate r; it is not a sign of a bubble by itself. A bubble needs a price that grows faster than the fundamentals (d ln P/dt = r computed with sympy).

OLD:
```
they can be described by functions such as:
```
NEW:
```
a bubble may be forming. The point of comparison is exponential growth at a constant rate r:
```
Evidence: The function P₀e^{rt} is ordinary compound growth with constant rate r; it is not a sign of a bubble by itself. A bubble needs a price that grows faster than the fundamentals (d ln P/dt = r computed with sympy).

OLD:
```
<br />
      until they eventually collapse.
```
NEW:
```
<br />
      By itself this is not a bubble. The warning sign is a rate that accelerates without a matching economic basis.
```
Evidence: The function P₀e^{rt} is ordinary compound growth with constant rate r; it is not a sign of a bubble by itself. A bubble needs a price that grows faster than the fundamentals (d ln P/dt = r computed with sympy).

OLD:
```
Μαθηματικά, τέτοιες καταστάσεις προσεγγίζονται με
```
NEW:
```
Μαθηματικά, τέτοιες καταστάσεις μελετώνται με
```
Evidence: Chaos in economic data has not been established: https://en.wikipedia.org/w/index.php?title=Chaos_theory&action=raw , section on economics (mixed results of tests); softened.

OLD:
```
που παρουσιάζουν χαοτική συμπεριφορά.
```
NEW:
```
που μπορούν να παρουσιάζουν χαοτική συμπεριφορά. Αν οι πραγματικές αγορές είναι χαοτικές με την αυστηρή έννοια παραμένει ανοιχτό ερώτημα.
```
Evidence: Chaos in economic data has not been established: https://en.wikipedia.org/w/index.php?title=Chaos_theory&action=raw , section on economics (mixed results of tests); softened.

OLD:
```
that can exhibit chaotic behaviour.
```
NEW:
```
that can exhibit chaotic behaviour. Whether real markets are chaotic in the strict sense remains an open question.
```
Evidence: Chaos in economic data has not been established: https://en.wikipedia.org/w/index.php?title=Chaos_theory&action=raw , section on economics (mixed results of tests); softened.

OLD:
```
οι οικονομολόγοι μπορούν να εντοπίσουν <strong>πρώιμα σημάδια</strong>
    που προειδοποιούν για πιθανές κρίσεις.
```
NEW:
```
οι οικονομολόγοι αναζητούν <strong>πρώιμα σημάδια</strong>
    για πιθανές κρίσεις, όπως η πολύ γρήγορη αύξηση των δανείων. Συχνά, όμως, δίνουν και λανθασμένους συναγερμούς.
```
Evidence: BIS Quarterly Review March 2014, https://bis.org/publications/qr-201403/credit-to-gdp-gap-and-countercyclical-capital-buffers-questions-and-answers : «Credit-to-GDP gaps are valuable early warning indicators for systemic banking crises»; https://www.bis.org/publ/qtrpdf/r_qt1803e.htm : «the trade-off between missed crisis calls (type I errors) and false alarms (type II errors)»; indicators are judged by the trade-off between missed crises and false alarms.

OLD:
```
economists can detect <strong>early warning signals</strong>
    that point to a higher probability of crisis.
```
NEW:
```
economists look for <strong>early warning signals</strong>
    of a possible crisis, such as very fast credit growth. These signals often give false alarms too.
```
Evidence: BIS Quarterly Review March 2014, https://bis.org/publications/qr-201403/credit-to-gdp-gap-and-countercyclical-capital-buffers-questions-and-answers : «Credit-to-GDP gaps are valuable early warning indicators for systemic banking crises»; https://www.bis.org/publ/qtrpdf/r_qt1803e.htm : «the trade-off between missed crisis calls (type I errors) and false alarms (type II errors)»; indicators are judged by the trade-off between missed crises and false alarms.

## 14 — pizza index
OLD:
```
Η απάντηση, όσο παράδοξη κι αν ακούγεται, είναι: ναι, αν ξέρεις πού να κοιτάξεις.
```
NEW:
```
Μια διάσημη σύμπτωση του Ιουνίου 2025 έκανε πολλούς να πουν «ναι». Τα δεδομένα, όμως, δεν αρκούν για τέτοιο συμπέρασμα.
```
Evidence: The theory is an «informal observation»; Z. Homan (King’s College London): «I want to see way more data. When else do spikes occur? How often do they have absolutely nothing to do with geopolitics?»; the Pentagon denied it. https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw

OLD:
```
Πέμπτη βράδυ, Ουάσινγκτον. Το Domino’s Pizza δίπλα στο Πεντάγωνο καταγράφει ανεξήγητα αυξημένες παραγγελίες.
```
NEW:
```
Πέμπτη 12 Ιουνίου 2025, 7 το απόγευμα, Ουάσινγκτον. Ένας λογαριασμός στο X γράφει ότι τα δεδομένα επισκεψιμότητας της Google δείχνουν ασυνήθιστη κίνηση σε πιτσαρία κοντά στο Πεντάγωνο.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw : «On June 12, 2025, at 7 p.m. EDT, the "Pentagon Pizza Report" account noted a "huge surge in activity" in Google’s live visit data at the District Pizza Palace, which is two miles away from the Pentagon» (not Domino’s, not orders).

OLD:
```
>Λίγες ώρες αργότερα, το Ισραήλ επιτίθεται στο Ιράν.<
```
NEW:
```
>Περίπου μία ώρα αργότερα, το Ισραήλ επιτίθεται στο Ιράν.<
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw : «At 8 p.m. EDT, Israel conducted a bombing campaign against Iran».

OLD:
```

Την ώρα που οι φούρνοι έσβηναν, οι προβλέψεις επιβεβαιώνονταν.<span></span>
```
NEW:
```
<span></span>
```
Evidence: Dramatic sentence without a fact: nobody had published a prediction of the attack.

OLD:
```
Οι "παρατηρητές της πίτσας" ήξεραν ότι κάτι έρχεται.
```
NEW:
```
Οι «παρατηρητές της πίτσας» είδαν σε αυτό μια προειδοποίηση.
```
Evidence: They noted activity, they did not know of an attack. https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw

OLD:
```
"δείκτης πίτσας" — μια θεωρία που, όσο τρελή κι αν φαίνεται, έχει χτίσει κοινό, στατιστικά, ακόμη και… αξιοπιστία.
```
NEW:
```
«δείκτης πίτσας» — μια άτυπη θεωρία που έχει αποκτήσει μεγάλο κοινό, αλλά όχι και επιστημονική τεκμηρίωση.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw

OLD:
```
Ο όρος περιγράφει ένα ανεπίσημο αλλά παρατηρήσιμο φαινόμενο:
```
NEW:
```
Ο όρος περιγράφει έναν ισχυρισμό που κυκλοφορεί από το 1990, όταν ο Frank Meeks, ιδιοκτήτης καταστημάτων Domino’s στην Ουάσινγκτον, μίλησε στους Los Angeles Times για ασυνήθιστες νυχτερινές παραγγελίες:
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw : «In 1990, Frank Meeks, a Domino’s franchisee in Washington, told the Los Angeles Times about … unusual late-night deliveries to the Pentagon, CIA and the White House».

OLD:
```
γεωπολιτική κρίση, παρατηρείται αύξηση στις
```
NEW:
```
γεωπολιτική κρίση, λέγεται ότι αυξάνονται οι
```
Evidence: Claim, not an established fact. https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw

OLD:
```
νυχτερινές παραγγελίες πίτσας σε συγκεκριμένες περιοχές της Ουάσινγκτον — κυρίως γύρω από το Πεντάγωνο, το Στέιτ Ντιπάρτμεντ και τον Λευκό Οίκο.
```
NEW:
```
νυχτερινές παραγγελίες πίτσας γύρω από κυβερνητικά κτίρια της Ουάσινγκτον, όπως το Πεντάγωνο, η CIA και ο Λευκός Οίκος.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw : «near US government buildings such as The Pentagon, Central Intelligence Agency (CIA) headquarters, and the White House».

OLD:
```
μένουν ως αργά στα γραφεία τους, κάτι σοβαρό συμβαίνει.
```
NEW:
```
μένουν ως αργά στα γραφεία τους, ίσως κάτι σοβαρό συμβαίνει.
```
Evidence: Not a certain conclusion.

OLD:
```
, με περισσότερους από 38.000 ακόλουθους στην πλατφόρμα Χ, καταγράφει σε πραγματικό χρόνο ασυνήθιστες αιχμές παραγγελιών σε συγκεκριμένο κατάστημα Domino’s κοντά στο Πεντάγωνο.
```
NEW:
```
 στην πλατφόρμα Χ, που δημιουργήθηκε τον Αύγουστο του 2024, παρακολουθεί την επισκεψιμότητα πιτσαριών της περιοχής στους Χάρτες Google. Δεν γνωρίζει ούτε πόσες παραγγελίες γίνονται ούτε πού πηγαίνουν οι πίτσες. Το αμερικανικό Υπουργείο Άμυνας απέρριψε τη θεωρία, σημειώνοντας ότι το Πεντάγωνο έχει δικά του σημεία εστίασης για όσους δουλεύουν αργά.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw : «In August 2024, an X account was created … monitors live visit data on Google Maps in Arlington, though it has no insight on actual order volume or where pizzas are being delivered»; «the Department of Defense denied the theory, claiming that the Pentagon has numerous internal food vendors that are available to late-night workers». The follower count is a passing number and was not confirmed.

OLD:
```
📈 Από δεδομένα... ένστικτο
```
NEW:
```
📈 Τι μετρά στην πραγματικότητα
```
Evidence: Heading adapted to the content.

OLD:
```
Η ιστορία αυτή δεν είναι τόσο χαριτωμένη όσο φαίνεται. Στην πραγματικότητα, δείχνει πόσο βαθιά έχει διεισδύσει η ανάλυση δεδομένων (data analysis) στην καθημερινότητά μας.
```
NEW:
```
Για να κρίνουμε έναν δείκτη δεν αρκεί να μετράμε τις επιτυχίες του. Χρειάζονται και οι ψευδείς συναγερμοί. Αν, για παράδειγμα, κάθε βράδυ υπήρχε πιθανότητα 10% για μια τυχαία αιχμή, σε έναν χρόνο θα βλέπαμε περίπου 36 αιχμές. Κάποια από αυτές θα έπεφτε εύκολα κοντά σε μια διεθνή κρίση. Όταν θυμόμαστε μόνο αυτήν, πέφτουμε στην προκατάληψη της επιβεβαίωσης.
```
Evidence: 0.10·365 = 36.5 (hypothetical example, said so in the text). https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw : Homan «pointing out the potential for confirmation bias».

OLD:
```
— η βασική αρχή της Στατιστικής και της Τεχνητής Νοημοσύνης — μπορεί να προκύψει από οτιδήποτε:
```
NEW:
```
είναι σημαντικό εργαλείο της Στατιστικής και της Τεχνητής Νοημοσύνης, και μπορούμε να ψάξουμε πρότυπα παντού:
```
Evidence: Pattern recognition is not «the basic principle of Statistics»; wording softened.

OLD:
```
Αυτά δεν είναι αστεία. Είναι ποσοτικοποιήσιμες ενδείξεις, και οι ειδικοί τις παρακολουθούν.
```
NEW:
```
Όλα αυτά μετριούνται. Γίνονται όμως χρήσιμες ενδείξεις μόνο όταν ελέγξουμε πόσο συχνά εμφανίζονται και χωρίς να ακολουθεί κάτι.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Pentagon_pizza_theory&action=raw (Homan’s questions).

OLD:
```
alt="Μπορεί μια Πίτσα να Προβλέψει μια Επικείμενη Κρίση; Το Παράδειγμα του Ισραήλ – Ιράν"
```
NEW:
```
alt="Άνδρας μπροστά σε οθόνες με χάρτη, νύχτα, με ανοιχτό κουτί πίτσας στο γραφείο και φωτισμένο θόλο στο βάθος"
```
Evidence: Alt text says what is seen (image 14_00, illustration).

## 15 — burglary model
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjjZXMu9WF16IEn7cuTY6rqItLQuZ62QPennR7kRSd-YRDfdjqclmWLpjkjS-NfU-SdTjMyHUoh3S5oe7Lh4B1mAQz7iZbqlBGHZrCxxkwgNyBJpHfk2zp0oWEbSlhrUTMmTVb2SJY7VbciIFGDgl2CjrbQ2AiyKyqoz1N0mBQ2MgCq-rhRS49JgzgkQBA/s768/dark-web-768x394.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="394" data-original-width="768" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjjZXMu9WF16IEn7cuTY6rqItLQuZ62QPennR7kRSd-YRDfdjqclmWLpjkjS-NfU-SdTjMyHUoh3S5oe7Lh4B1mAQz7iZbqlBGHZrCxxkwgNyBJpHfk2zp0oWEbSlhrUTMmTVb2SJY7VbciIFGDgl2CjrbQ2AiyKyqoz1N0mBQ2MgCq-rhRS49JgzgkQBA/s1600/dark-web-768x394.webp" alt="Μπορούν τα Μαθηματικά να Προβλέψουν Πού θα Γίνει η Επόμενη Κλοπή;"/></a></div>
```
NEW:
```
<figure style="margin:20px auto;max-width:560px;"><svg viewBox="0 0 330 200" role="img" aria-label="Δύο χάρτες 5 επί 5 κατοικιών: στον πρώτο μόνο το κέντρο έχει τιμή 100, στον δεύτερο η αυξημένη ελκυστικότητα έχει απλωθεί στα γειτονικά σπίτια." style="display:block;margin:0 auto;width:100%;max-width:520px;height:auto;" xmlns="http://www.w3.org/2000/svg"><text x="80" y="18" text-anchor="middle" font-family="Arial,sans-serif" font-size="15" fill="#263238">Μετά την κλοπή</text><rect x="5" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="20" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="35" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="50" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="65" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="80" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="95" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="110" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="125" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="140" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="5" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="20" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="35" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="50" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="65" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="80" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="95" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="110" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="125" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="140" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="5" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="20" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="35" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="50" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="65" y="90" width="30" height="30" fill="#c0563c" fill-opacity="1" stroke="#90a4ae"></rect><text x="80" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#ffffff">100</text><rect x="95" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="110" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="125" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="140" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="5" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="20" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="35" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="50" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="65" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="80" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="95" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="110" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="125" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="140" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="5" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="20" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="35" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="50" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="65" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="80" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="95" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="110" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="125" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="140" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><text x="250" y="18" text-anchor="middle" font-family="Arial,sans-serif" font-size="15" fill="#263238">3 βήματα αργότερα</text><rect x="175" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="190" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="205" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="220" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="235" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0.08" stroke="#90a4ae"></rect><text x="250" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">1</text><rect x="265" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="280" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="295" y="30" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="310" y="50" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="175" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="190" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="205" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0.11" stroke="#90a4ae"></rect><text x="220" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">3</text><rect x="235" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0.22" stroke="#90a4ae"></rect><text x="250" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">9</text><rect x="265" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0.11" stroke="#90a4ae"></rect><text x="280" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">3</text><rect x="295" y="60" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="310" y="80" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="175" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0.08" stroke="#90a4ae"></rect><text x="190" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">1</text><rect x="205" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0.22" stroke="#90a4ae"></rect><text x="220" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">9</text><rect x="235" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0.43" stroke="#90a4ae"></rect><text x="250" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">21</text><rect x="265" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0.22" stroke="#90a4ae"></rect><text x="280" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">9</text><rect x="295" y="90" width="30" height="30" fill="#c0563c" fill-opacity="0.08" stroke="#90a4ae"></rect><text x="310" y="110" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">1</text><rect x="175" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="190" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="205" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0.11" stroke="#90a4ae"></rect><text x="220" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">3</text><rect x="235" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0.22" stroke="#90a4ae"></rect><text x="250" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">9</text><rect x="265" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0.11" stroke="#90a4ae"></rect><text x="280" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">3</text><rect x="295" y="120" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="310" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="175" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="190" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="205" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="220" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="235" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0.08" stroke="#90a4ae"></rect><text x="250" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">1</text><rect x="265" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="280" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text><rect x="295" y="150" width="30" height="30" fill="#c0563c" fill-opacity="0" stroke="#90a4ae"></rect><text x="310" y="170" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#263238">0</text></svg><figcaption style="color:#607d8b;font-size:14px;text-align:center;">Υποθετικό παράδειγμα με τον κανόνα του μοντέλου: η επιπλέον ελκυστικότητα (100 στο σπίτι που διαρρήχθηκε) εξασθενεί κατά 10% σε κάθε βήμα και το 40% της μοιράζεται στα τέσσερα γειτονικά σπίτια. Οι τιμές είναι στρογγυλεμένες.</figcaption></figure>
```
Evidence: Image 15_00 is a clip-art about the «Dark Web» with the watermark of another site («MIHAN Blockchain»), unrelated to burglaries. Replaced by a computed figure: eq. (2.5) of the paper, B(t+δt) = [(1−η)B + (η/z)ΣB′](1−ωδt), with η = 0.4, z = 4, ωδt = 0.1, start 100 in the centre of a 9×9 grid (central 5×5 shown), 3 steps: [[0, 0, 1, 0, 0], [0, 3, 9, 3, 0], [1, 9, 21, 9, 1], [0, 3, 9, 3, 0], [0, 0, 1, 0, 0]] (Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf). Script ar8A_fig.py.

OLD:
```
Σε μια μελέτη που δημοσιεύθηκε στο <strong data-end="622" data-start="581">SIAM Journal on Mathematical Analysis</strong>, οι ερευνητές, με επικεφαλής τον Steven Cantrell, ανέπτυξαν ένα
```
NEW:
```
Το 2008 οι Martin Short, Maria D’Orsogna, Jeffrey Brantingham, Andrea Bertozzi και οι συνεργάτες τους παρουσίασαν ένα
```
Evidence: The authorship was wrong: the UCLA model is by Short et al., Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf. The SIAM paper is a later mathematical study by Cantrell (Robert Stephen, University of Miami), Cosner and Manásevich. R. S. Cantrell, C. Cosner, R. Manásevich, «Global Bifurcation of Solutions for Crime Modeling Equations», SIAM J. Math. Anal. 44 (2012) 1340–1358, https://epubs.siam.org/doi/10.1137/110843356 , abstract: «We study pattern formation in a quasi-linear system of two elliptic equations that was developed by Short et al.»

OLD:
```
που επιχειρεί να προβλέψει <strong data-end="826" data-start="748">σε ποιες περιοχές μιας πόλης είναι πιο πιθανό να συμβούν μελλοντικά κλοπές</strong>.
```
NEW:
```
που εξηγεί <strong>πώς δημιουργούνται οι περιοχές μιας πόλης όπου συγκεντρώνονται οι διαρρήξεις</strong>. Το 2012 οι Cantrell, Cosner και Manásevich μελέτησαν τις εξισώσεις του στο <strong>SIAM Journal on Mathematical Analysis</strong>.
```
Evidence: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf : lattice model with «dynamic attractiveness» and hotspots; R. S. Cantrell, C. Cosner, R. Manásevich, «Global Bifurcation of Solutions for Crime Modeling Equations», SIAM J. Math. Anal. 44 (2012) 1340–1358, https://epubs.siam.org/doi/10.1137/110843356 , abstract: «We study pattern formation in a quasi-linear system of two elliptic equations that was developed by Short et al.»

OLD:
```
απαντά: Ναι — ως έναν βαθμό, μπορούν.
```
NEW:
```
έφτιαξε ένα μοντέλο που δείχνει πού τείνουν να συγκεντρώνονται οι διαρρήξεις.
```
Evidence: The model explains hotspots; effective prevention is not proved (see PredPol below).

OLD:
```
της <strong data-end="971" data-start="937">στατιστικής ανάλυσης δεδομένων</strong> και της
```
NEW:
```
των <strong>τυχαίων περιπάτων</strong> και της
```
Evidence: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf : «each criminal agent … random walk process that is biased toward areas of high attractiveness»; bifurcation: R. S. Cantrell, C. Cosner, R. Manásevich, «Global Bifurcation of Solutions for Crime Modeling Equations», SIAM J. Math. Anal. 44 (2012) 1340–1358, https://epubs.siam.org/doi/10.1137/110843356 , abstract: «We study pattern formation in a quasi-linear system of two elliptic equations that was developed by Short et al.»

OLD:
```
</strong>. Αναλύει:
```
NEW:
```
</strong>. Λαμβάνει υπόψη:
```
Evidence: Wording for the corrected list.

OLD:
```
<strong data-end="1048" data-start="1017">Χωρικά και χρονικά δεδομένα</strong> από προηγούμενες κλοπές,
```
NEW:
```
τις <strong>προηγούμενες διαρρήξεις</strong>, στον χώρο και στον χρόνο,
```
Evidence: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf

OLD:
```
<strong data-end="1121" data-start="1076">Δημογραφικά και οικονομικά χαρακτηριστικά</strong> των γειτονιών,
```
NEW:
```
την <strong>κίνηση των δραστών</strong>, σαν τυχαίο περίπατο που έλκεται από ελκυστικές περιοχές,
```
Evidence: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf : «We make no attempt to derive this attractiveness from underlying properties of the residence, such as value, security, or location». Demographic data are not in the model.

OLD:
```
Την έννοια της <strong data-end="1188"
```
NEW:
```
την έννοια της <strong data-end="1188"
```
Evidence: Same list, lower case.

OLD:
```
όπως μελετάται η διάδοση ενός υγρού ή μιας ασθένειας. Κι αυτό το καθιστά ιδιαίτερα αποτελεσματικό σε προληπτικό επίπεδο.
```
NEW:
```
με εξισώσεις αντίδρασης–διάχυσης, συγγενικές με εκείνες που περιγράφουν πώς απλώνεται μια ουσία μέσα σε μια άλλη. Σε κάθε διάρρηξη η ελκυστικότητα του σημείου ανεβαίνει, ύστερα εξασθενεί με τον χρόνο και εν μέρει περνά στα γειτονικά σπίτια.
```
Evidence: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf, eqs (2.4), (2.5) and the reaction–diffusion limit. «Particularly effective in prevention» has no source.

OLD:
```
Η προσέγγιση αυτή έχει <strong data-end="2085" data-start="2058">ήδη δοκιμαστεί πιλοτικά</strong> σε πόλεις των ΗΠΑ, όπου η αστυνομία χρησιμοποίησε τα αποτελέσματα του μοντέλου για να <strong data-end="2204" data-start="2172">κατευθύνει την περιπολία της</strong> με βάση τις προβλέψεις.
```
NEW:
```
Από την ίδια ερευνητική ομάδα ξεκίνησε και η <strong>προγνωστική αστυνόμευση</strong>: λογισμικό που δείχνει στην αστυνομία πού να <strong data-end="2204" data-start="2172">κατευθύνει την περιπολία της</strong>.
```
Evidence: PredPol «began as a project of the LAPD and UCLA professor Jeff Brantingham»; it was not the 2008 model that was used. https://en.wikipedia.org/w/index.php?title=Geolitica&action=raw

OLD:
```
(Predictive Policing) βασίστηκε σε παρόμοια αρχή, με ανάμεικτα αποτελέσματα: αφενός βοήθησε στην καλύτερη κατανομή δυνάμεων, αφετέρου δημιουργήθηκαν προβληματισμοί για ενδεχόμενη
```
NEW:
```
(Predictive Policing) στηρίχθηκε σε ένα συγγενικό μοντέλο, που είχε φτιαχτεί για τους μετασεισμούς. Η αποτελεσματικότητά του δεν αποδείχθηκε: ο εσωτερικός έλεγχος της αστυνομίας του Λος Άντζελες το 2019 έκρινε ότι τα στοιχεία δεν αρκούσαν, και η υπηρεσία το εγκατέλειψε τον Απρίλιο του 2020. Διατυπώθηκαν επίσης σοβαρές ανησυχίες για
```
Evidence: https://en.wikipedia.org/w/index.php?title=Geolitica&action=raw : algorithm «based on a model used to predict earthquake aftershocks»; «In March 2019, the LAPD’s internal audit concluded that there were insufficient data to determine if PredPol software helped reduce crime»; «In April 2020, the Los Angeles Police Department … ended its program».

OLD:
```
</strong> σε συγκεκριμένες γειτονιές.</p>
```
NEW:
```
</strong> σε συγκεκριμένες γειτονιές. Η εταιρεία, που είχε μετονομαστεί σε Geolitica, ανακοινώθηκε ότι θα έκλεινε στο τέλος του 2023.</p>
```
Evidence: https://en.wikipedia.org/w/index.php?title=Geolitica&action=raw : «According to SoundThinking, Geolitica would cease operations at the end of 2023».

OLD:
```
προσπαθώντας όχι μόνο να αναλύσει το παρελθόν, αλλά και να <strong data-end="2890" data-start="2867">προβλέψει το μέλλον</strong>.
```
NEW:
```
και δείχνει ότι οι «θερμές» περιοχές μπορούν να προκύψουν από απλούς κανόνες. Η πρόβλεψη μιας συγκεκριμένης κλοπής είναι άλλο, πολύ δυσκολότερο ζήτημα.
```
Evidence: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf

OLD:
```
S. Cantrell et al., <em data-end="2970" data-start="2931">SIAM Journal on Mathematical Analysis</em>, Society for Industrial and Applied Mathematics (SIAM), UCLA.
```
NEW:
```
M. B. Short, M. R. D’Orsogna, V. B. Pasour, G. E. Tita, P. J. Brantingham, A. L. Bertozzi, L. B. Chayes, <a href="https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf" rel="noopener" target="_blank">A statistical model of criminal behavior</a>, <em>Mathematical Models and Methods in Applied Sciences</em> 18 (2008).<br />R. S. Cantrell, C. Cosner, R. Manásevich, <a href="https://epubs.siam.org/doi/10.1137/110843356" rel="noopener" target="_blank">Global bifurcation of solutions for crime modeling equations</a>, <em>SIAM Journal on Mathematical Analysis</em> 44 (2012), 1340–1358.
```
Evidence: Complete and correct references: Short, D’Orsogna, Pasour, Tita, Brantingham, Bertozzi, Chayes, «A statistical model of criminal behavior», M3AS 18 (2008) 1249–1267, https://www.math.ucla.edu/~bertozzi/papers/M3AS-final.pdf ; R. S. Cantrell, C. Cosner, R. Manásevich, «Global Bifurcation of Solutions for Crime Modeling Equations», SIAM J. Math. Anal. 44 (2012) 1340–1358, https://epubs.siam.org/doi/10.1137/110843356 , abstract: «We study pattern formation in a quasi-linear system of two elliptic equations that was developed by Short et al.»

OLD:
```
📚 Πηγή</h3>
```
NEW:
```
📚 Πηγές</h3>
```
Evidence: Two sources now.

## 16 — school mathematics by 2100
OLD:
```
</strong> Και μέχρι το 2100 αυτό θα έχει αλλάξει.</p>
```
NEW:
```
</strong> Μέχρι το 2100 αυτό μπορεί να έχει αλλάξει. Όσα ακολουθούν είναι προτάσεις και εκτιμήσεις για το πού μπορεί να οδηγηθεί η διδασκαλία, όχι τεκμηριωμένες προβλέψεις.</p>
```
Evidence: A statement about 2100 cannot be a fact; no source is given in the article.

OLD:
```
Τα μαθηματικά της επόμενης εποχής δεν θα βασίζονται σε ρουτίνες
```
NEW:
```
Τα μαθηματικά της επόμενης εποχής ίσως δεν θα βασίζονται σε ρουτίνες
```
Evidence: Same.

OLD:
```
Πότε να εμπιστεύονται μέσο όρο vs διάμεσο
```
NEW:
```
Πότε να εμπιστεύονται τον μέσο όρο και πότε τη διάμεσο
```
Evidence: English leftover.

OLD:
```
Bayesian thinking σε καθημερινά σενάρια
```
NEW:
```
Σκέψη κατά Bayes σε καθημερινά σενάρια
```
Evidence: English leftover.

OLD:
```
Γιατί "correlation ≠ causation" με πραγματικά παραδείγματα
```
NEW:
```
Γιατί η συσχέτιση δεν σημαίνει αιτιότητα, με πραγματικά παραδείγματα
```
Evidence: English leftover.

OLD:
```
μετά η formalization.
```
NEW:
```
μετά η αυστηρή διατύπωση.
```
Evidence: English leftover.

OLD:
```
οπτικά (transformations)
```
NEW:
```
οπτικά, μέσα από μετασχηματισμούς
```
Evidence: English leftover.

OLD:
```
Μαθητές καταλαβαίνουν πώς "σκέφτονται" τα neural networks πριν τελειώσουν το λύκειο.
```
NEW:
```
Οι μαθητές θα μπορούν να καταλάβουν τη βασική ιδέα των νευρωνικών δικτύων πριν τελειώσουν το λύκειο.
```
Evidence: English leftover, statement as a possibility.

OLD:
```
Οι υπολογιστές κάνουν το calculus — οι άνθρωποι το ερμηνεύουν.
```
NEW:
```
Οι υπολογιστές κάνουν τις πράξεις του λογισμού — οι άνθρωποι τις ερμηνεύουν.
```
Evidence: English leftover.

OLD:
```
(π.χ. ολοκληρώσεις με parts)
```
NEW:
```
(π.χ. παραγοντική ολοκλήρωση)
```
Evidence: English leftover.

OLD:
```
Οι αλγόριθμοι αποφασίζουν για δάνεια, δουλειές, ποινές.
```
NEW:
```
Αλγόριθμοι επηρεάζουν ήδη αποφάσεις για δάνεια, προσλήψεις, ακόμη και ποινές.
```
Evidence: Algorithms such as COMPAS support the decision of judges, they do not decide: https://en.wikipedia.org/w/index.php?title=COMPAS_(software)&action=raw

OLD:
```
Γιατί Αυτή η Στροφή Είναι Αναπόφευκτη
```
NEW:
```
Γιατί Αυτή η Στροφή Μοιάζει Λογική
```
Evidence: «Inevitable» is not supported.

OLD:
```
Μέχρι το 2100, τα μαθηματικά θα διδάσκονται
```
NEW:
```
Μέχρι το 2100, τα μαθηματικά ίσως θα διδάσκονται
```
Evidence: Same as above.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><br /></div>
```
NEW:
```

```
Evidence: Empty block.

## 17 — understanding mathematics
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjGEViUGT_SOmvEEyh8rXwBsVbd4qXMoHFUGPSKvlcvkDGJ9OEANtzN3Abrdna0CDrZpZqapzua3NQDB6bAdst1e93oWM2x9_C-ijt6uRSFITdnEcx4h3j1076pL19WWSP5ZzXrTTi6__wg6bhWrj_NOsW3XCMGedGwMFcOE6YHCynAQWNK6k88oTYVmM8/s1024/unnamed%20(5).jpg" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="Νεαρή γυναίκα σε χωράφι με ηλιοτρόπια. Γύρω της αιωρούνται μαθηματικοί τύποι (y=x^2, F=ma) και γεωμετρικά σχήματα." border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjGEViUGT_SOmvEEyh8rXwBsVbd4qXMoHFUGPSKvlcvkDGJ9OEANtzN3Abrdna0CDrZpZqapzua3NQDB6bAdst1e93oWM2x9_C-ijt6uRSFITdnEcx4h3j1076pL19WWSP5ZzXrTTi6__wg6bhWrj_NOsW3XCMGedGwMFcOE6YHCynAQWNK6k88oTYVmM8/s1600/unnamed%20(5).jpg" /></a></div>
```
NEW:
```
<figure style="margin:0 auto 20px;max-width:600px;"><svg viewBox="0 0 400 260" role="img" aria-label="Οι παραβολές y = x², y = 2x² και y = (x−3)²: η δεύτερη είναι στενότερη και η τρίτη μετακινημένη κατά 3 μονάδες δεξιά." style="display:block;margin:0 auto;width:100%;max-width:560px;height:auto;" xmlns="http://www.w3.org/2000/svg"><path d="M15 225 H392 M144.4 252 V12" stroke="#607d8b" stroke-width="1.5" fill="none"></path><path d="M56.4 221 v8" stroke="#607d8b"></path><text x="56.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">−2</text><path d="M100.4 221 v8" stroke="#607d8b"></path><text x="100.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">−1</text><path d="M188.4 221 v8" stroke="#607d8b"></path><text x="188.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">1</text><path d="M232.4 221 v8" stroke="#607d8b"></path><text x="232.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">2</text><path d="M276.4 221 v8" stroke="#607d8b"></path><text x="276.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">3</text><path d="M320.4 221 v8" stroke="#607d8b"></path><text x="320.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">4</text><path d="M364.4 221 v8" stroke="#607d8b"></path><text x="364.4" y="245" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#455a64">5</text><path d="M30.9 65.4 L34.9 76.4 L38.8 86.9 L42.8 97.0 L46.8 106.8 L50.7 116.2 L54.7 125.1 L58.6 133.7 L62.6 142.0 L66.5 149.8 L70.5 157.2 L74.4 164.3 L78.4 170.9 L82.3 177.2 L86.3 183.1 L90.2 188.6 L94.2 193.7 L98.1 198.4 L102.1 202.8 L106.0 206.7 L110.0 210.3 L113.9 213.5 L117.9 216.3 L121.8 218.7 L125.8 220.7 L129.7 222.3 L133.7 223.6 L137.6 224.4 L141.6 224.9 L145.5 225.0 L149.5 224.7 L153.4 224.0 L157.4 222.9 L161.3 221.5 L165.3 219.6 L169.2 217.4 L173.2 214.7 L177.1 211.7 L181.1 208.3 L185.0 204.6 L189.0 200.4 L192.9 195.8 L196.9 190.9 L200.8 185.5 L204.8 179.8 L208.7 173.7 L212.7 167.2 L216.6 160.3 L220.6 153.1 L224.5 145.4 L228.5 137.4 L232.4 129.0 L236.4 120.1 L240.3 110.9 L244.3 101.4 L248.2 91.4 L252.2 81.0 L256.1 70.3 L260.1 59.1 L264.0 47.6 L268.0 35.7" stroke="#1e6fb8" stroke-width="3" fill="none"></path><path d="M56.4 33.0 L59.3 45.6 L62.3 57.7 L65.2 69.5 L68.1 80.8 L71.1 91.7 L74.0 102.1 L76.9 112.1 L79.9 121.7 L82.8 130.9 L85.7 139.7 L88.7 148.0 L91.6 155.9 L94.5 163.3 L97.5 170.4 L100.4 177.0 L103.3 183.2 L106.3 188.9 L109.2 194.3 L112.1 199.2 L115.1 203.7 L118.0 207.7 L120.9 211.3 L123.9 214.5 L126.8 217.3 L129.7 219.7 L132.7 221.6 L135.6 223.1 L138.5 224.1 L141.5 224.8 L144.4 225.0 L147.3 224.8 L150.3 224.1 L153.2 223.1 L156.1 221.6 L159.1 219.7 L162.0 217.3 L164.9 214.5 L167.9 211.3 L170.8 207.7 L173.7 203.7 L176.7 199.2 L179.6 194.3 L182.5 188.9 L185.5 183.2 L188.4 177.0 L191.3 170.4 L194.3 163.3 L197.2 155.9 L200.1 148.0 L203.1 139.7 L206.0 130.9 L208.9 121.7 L211.9 112.1 L214.8 102.1 L217.7 91.7 L220.7 80.8 L223.6 69.5 L226.5 57.7 L229.5 45.6 L232.4 33.0" stroke="#c0563c" stroke-width="3" fill="none"></path><path d="M151.9 33.0 L155.9 45.1 L159.9 56.8 L163.9 68.1 L167.9 79.0 L171.9 89.5 L175.8 99.6 L179.8 109.4 L183.8 118.7 L187.8 127.6 L191.8 136.2 L195.7 144.3 L199.7 152.1 L203.7 159.5 L207.7 166.5 L211.7 173.0 L215.6 179.2 L219.6 185.0 L223.6 190.4 L227.6 195.5 L231.6 200.1 L235.5 204.3 L239.5 208.1 L243.5 211.6 L247.5 214.6 L251.5 217.3 L255.5 219.6 L259.4 221.4 L263.4 222.9 L267.4 224.0 L271.4 224.7 L275.4 225.0 L279.3 224.9 L283.3 224.4 L287.3 223.5 L291.3 222.3 L295.3 220.6 L299.2 218.5 L303.2 216.1 L307.2 213.2 L311.2 210.0 L315.2 206.4 L319.1 202.3 L323.1 197.9 L327.1 193.1 L331.1 187.9 L335.1 182.3 L339.0 176.3 L343.0 170.0 L347.0 163.2 L351.0 156.0 L355.0 148.5 L359.0 140.5 L362.9 132.2 L366.9 123.4 L370.9 114.3 L374.9 104.8 L378.9 94.9 L382.8 84.6 L386.8 73.9 L390.8 62.8" stroke="#2e7d5b" stroke-width="3" fill="none"></path><g font-family="Arial,sans-serif" font-size="16" font-weight="bold"><text x="240" y="24" fill="#1e6fb8">y = x²</text><text x="32" y="24" fill="#c0563c">y = 2x²</text><text x="290" y="120" fill="#2e7d5b">y = (x−3)²</text></g></svg><figcaption style="color:#607d8b;font-size:14px;text-align:center;">Η y = 2x² είναι στενότερη από την y = x², ενώ η y = (x − 3)² είναι η ίδια καμπύλη μετακινημένη 3 μονάδες δεξιά.</figcaption></figure>
```
Evidence: Image 17_00 is AI-made with wrong and garbled formulas: «F = 1/ma» (Newton: F = ma), «y = xa», «F⁰ − $», «I − = ca», strings of digits; the alt text claims F = ma. Replaced by an exact drawing of the example of step 1 (points computed in ar8A_fig.py).

OLD:
```
<response-element ng-version="0.0.0-PLACEHOLDER" style="line-height: 1.15; margin-top: 0px;"><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><link-block _nghost-ng-c2498762327="" class="ng-star-inserted" style="line-height: 1.15; margin-top: 0px;"><!----><!----><a _ngcontent-ng-c2498762327="" _nghost-ng-c2298222389="" class="ng-star-inserted" data-hveid="0" data-ved="0CAAQ_4QMahcKEwiDwpCqj9uQAxUAAAAAHQAAAAAQcg" decode-data-ved="1" externallink="" href="https://www.desmos.com/calculator" jslog="197247;track:generic_click,impression,attention;BardVeMetadataKey:[[&quot;r_8a27265552ff368f&quot;,&quot;c_13cba9237b62deee&quot;,null,&quot;rc_71dc0eb9f2b7e03b&quot;,null,null,&quot;el&quot;,null,1,null,null,1,0]]" rel="noopener" style="line-height: 1.15; margin-top: 0px;" target="_blank">https://www.desmos.com/calculator</a><!----></link-block><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----></response-element>
```
NEW:
```
<a href="https://www.desmos.com/calculator" rel="noopener" target="_blank">https://www.desmos.com/calculator</a>
```
Evidence: Markup copied from the Gemini page (response-element, BardVeMetadataKey, 18 empty comments) replaced by the plain link; the link answers HTTP 200.

OLD:
```
<response-element ng-version="0.0.0-PLACEHOLDER" style="line-height: 1.15; margin-top: 0px;"><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><link-block _nghost-ng-c2498762327="" class="ng-star-inserted" style="line-height: 1.15; margin-top: 0px;"><!----><!----><a _ngcontent-ng-c2498762327="" _nghost-ng-c2298222389="" class="ng-star-inserted" data-hveid="0" data-ved="0CAAQ_4QMahcKEwiDwpCqj9uQAxUAAAAAHQAAAAAQcw" decode-data-ved="1" externallink="" href="https://www.geogebra.org/graphing" jslog="197247;track:generic_click,impression,attention;BardVeMetadataKey:[[&quot;r_8a27265552ff368f&quot;,&quot;c_13cba9237b62deee&quot;,null,&quot;rc_71dc0eb9f2b7e03b&quot;,null,null,&quot;el&quot;,null,1,null,null,1,0]]" rel="noopener" style="line-height: 1.15; margin-top: 0px;" target="_blank">https://www.geogebra.org/graphing</a><!----></link-block><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----></response-element>
```
NEW:
```
<a href="https://www.geogebra.org/graphing" rel="noopener" target="_blank">https://www.geogebra.org/graphing</a>
```
Evidence: Markup copied from the Gemini page (response-element, BardVeMetadataKey, 18 empty comments) replaced by the plain link; the link answers HTTP 200.

OLD:
```
<response-element ng-version="0.0.0-PLACEHOLDER" style="line-height: 1.15; margin-top: 0px;"><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><link-block _nghost-ng-c2498762327="" class="ng-star-inserted" style="line-height: 1.15; margin-top: 0px;"><!----><!----><a _ngcontent-ng-c2498762327="" _nghost-ng-c2298222389="" class="ng-star-inserted" data-hveid="0" data-ved="0CAAQ_4QMahcKEwiDwpCqj9uQAxUAAAAAHQAAAAAQdw" decode-data-ved="1" externallink="" href="https://www.youtube.com/@3blue1brown" jslog="197247;track:generic_click,impression,attention;BardVeMetadataKey:[[&quot;r_8a27265552ff368f&quot;,&quot;c_13cba9237b62deee&quot;,null,&quot;rc_71dc0eb9f2b7e03b&quot;,null,null,&quot;el&quot;,null,1,null,null,1,0]]" rel="noopener" style="line-height: 1.15; margin-top: 0px;" target="_blank">https://www.youtube.com/@3blue1brown</a><!----></link-block><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----><!----></response-element>
```
NEW:
```
<a href="https://www.youtube.com/@3blue1brown" rel="noopener" target="_blank">https://www.youtube.com/@3blue1brown</a>
```
Evidence: Markup copied from the Gemini page (response-element, BardVeMetadataKey, 18 empty comments) replaced by the plain link; the link answers HTTP 200.

OLD:
```
σχήμα καθρέφτη αυτοκινήτου
```
NEW:
```
κάτοπτρα προβολέων και δορυφορικές κεραίες
```
Evidence: Rear-view and side mirrors are flat or convex, not parabolic; the parabola is used in headlight reflectors and dishes: https://en.wikipedia.org/w/index.php?title=Parabolic_reflector&action=raw

OLD:
```
«Ό,τι κινεί ένα σώμα είναι η Δύναμη, και πόσο γρήγορα αλλάζει η κίνησή του (επιτάχυνση, $a$) εξαρτάται από το πόσο βαρύ είναι (μάζα, $m$)."
```
NEW:
```
«Η συνολική δύναμη δεν χρειάζεται για να κινείται ένα σώμα, αλλά για να αλλάζει η κίνησή του. Πόσο γρήγορα αλλάζει (επιτάχυνση, $a$) εξαρτάται από τη δύναμη ($F$) και από τη μάζα του ($m$): με την ίδια δύναμη, διπλάσια μάζα σημαίνει μισή επιτάχυνση».
```
Evidence: «What moves a body is the force» is the Aristotelian error that Newton’s first law refutes: https://en.wikipedia.org/w/index.php?title=Newton%27s_laws_of_motion&action=raw ; a = F/m. The quotation marks were also mixed (« … ").

OLD:
```
Δεν είναι τύπος. Είναι μια πρόταση:
```
NEW:
```
Δεν είναι απλώς ένας τύπος. Είναι μια πρόταση:
```
Evidence: Wording.

OLD:
```
Κλίμακα σεισμών (Ρίχτερ), επιδημίες, σύνθετος τόκος (χρηματιστήριο)
```
NEW:
```
Κλίμακα μεγέθους σεισμών, ένταση ήχου (ντεσιμπέλ), χρόνος διπλασιασμού σε επιδημίες και σύνθετο τόκο
```
Evidence: Earthquakes are measured today mainly by the moment magnitude scale; the logarithm in growth problems gives the doubling time ln 2 / ln(1+r). https://en.wikipedia.org/w/index.php?title=Moment_magnitude_scale&action=raw

## 18 — fake news and numbers
OLD:
```
alt="Εικαστική σύνθεση 16:9 για τα fake news και τον μαθηματικό γραμματισμό, με τον τίτλο «FAKE NEWS &amp; ΑΡΙΘΜΟΙ». Μια ψηφιακή εφημερίδα παρουσιάζει εντυπωσιακό τίτλο για αύξηση 300%, ενώ ένας μεγεθυντικός φακός αποκαλύπτει γράφημα με τις πραγματικές τιμές, από 1.000 πέρυσι σε 4.000 φέτος. Φωτεινή παλέτα δαμασκηνί, κοραλλί και ιβουάρ, με το λογότυπο eisatopon.gr κάτω δεξιά."
```
NEW:
```
alt="Τίτλος «Αύξηση 300% στα κρούσματα!» σε οθόνη και μεγεθυντικός φακός που δείχνει ράβδους: 1.000 πέρυσι, 4.000 φέτος"
```
Evidence: The alt text was the description of an order for a picture (16:9, palette). (4000 − 1000)/1000 = 300 %, correct in the picture.

## 19 — mathematical literacy
OLD:
```
(OECD) ορίζει τον μαθηματικό γραμματισμό ως την
```
NEW:
```
(ΟΟΣΑ, OECD), στο πλαίσιο του προγράμματος PISA, ορίζει τον μαθηματικό γραμματισμό ως την ικανότητα ενός ατόμου να συλλογίζεται μαθηματικά, δηλαδή την
```
Evidence: OECD PISA 2022: «Mathematical literacy is an individual’s capacity to reason mathematically and to formulate, employ and interpret mathematics to solve problems in a variety of real-world contexts», https://pisa2022-maths.oecd.org/ and https://www.oecd.org/en/topics/mathematics-literacy.html (search excerpt).

OLD:
```
να ερμηνεύεις τα μαθηματικά σε διαφορετικά πλαίσια</strong>, καθώς και να κάνεις συλλογισμούς με στόχο τη λήψη αποφάσεων στην προσωπική, επαγγελματική και κοινωνική ζωή.
```
NEW:
```
να ερμηνεύεις τα μαθηματικά για να λύνεις προβλήματα του πραγματικού κόσμου</strong>. Σκοπός είναι και οι τεκμηριωμένες αποφάσεις στην προσωπική, επαγγελματική και κοινωνική ζωή.
```
Evidence: OECD PISA 2022: «Mathematical literacy is an individual’s capacity to reason mathematically and to formulate, employ and interpret mathematics to solve problems in a variety of real-world contexts», https://pisa2022-maths.oecd.org/ and https://www.oecd.org/en/topics/mathematics-literacy.html (search excerpt).

OLD:
```
είναι διαφορετικός από την ακαδημαϊκή γνώση των μαθηματικών, καθώς
```
NEW:
```
δεν ταυτίζεται με την ακαδημαϊκή γνώση των μαθηματικών, αν και στηρίζεται σε αυτήν:
```
Evidence: PISA counts mathematical content knowledge as part of the literacy (OECD PISA 2022: «Mathematical literacy is an individual’s capacity to reason mathematically and to formulate, employ and interpret mathematics to solve problems in a variety of real-world contexts», https://pisa2022-maths.oecd.org/ and https://www.oecd.org/en/topics/mathematics-literacy.html (search excerpt).).

OLD:
```
alt="Μαθηματικός Γραμματισμός: Απαραίτητο Εφόδιο για τη Ζωή;"
```
NEW:
```
alt="Σύνθεση με ποσοστά, γραφήματα, αριθμομηχανή και βιβλίο γύρω από τις λέξεις Mathematical Literacy"
```
Evidence: Alt text says what is seen (image 19_00).

## 20 — AI, truth and confidence
OLD:
```
Οι σύγχρονες έρευνες δείχνουν ότι τα LLM, σε γενικές γραμμές, βαθμονομούνται ικανοποιητικά — 
    όχι τέλεια, αλλά σαφώς καλύτερα από παλαιότερες γενιές.
```
NEW:
```
Οι έρευνες δίνουν μικτή εικόνα. Τα μεγαλύτερα μοντέλα είναι αρκετά καλά βαθμονομημένα σε ερωτήσεις 
    πολλαπλής επιλογής, αλλά όταν δηλώνουν με λόγια τη σιγουριά τους τείνουν να την υπερεκτιμούν.
```
Evidence: Kadavath et al. 2022, https://arxiv.org/abs/2207.05221 : «larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format»; Xiong et al. 2023, https://arxiv.org/abs/2306.13063 : «LLMs, when verbalizing their confidence, tend to be overconfident … As model capability scales up, both calibration and failure prediction performance improve»; OpenAI, https://openai.com/index/gpt-4-research/ : «through our current post-training process, the calibration is reduced».

OLD:
```
Recent research suggests that LLMs are, in general, reasonably well calibrated — 
    not perfect, but clearly better than earlier generations.
```
NEW:
```
Research gives a mixed picture. Larger models are fairly well calibrated on multiple-choice questions, 
    but when they state their confidence in words they tend to overestimate it.
```
Evidence: Kadavath et al. 2022, https://arxiv.org/abs/2207.05221 : «larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format»; Xiong et al. 2023, https://arxiv.org/abs/2306.13063 : «LLMs, when verbalizing their confidence, tend to be overconfident … As model capability scales up, both calibration and failure prediction performance improve»; OpenAI, https://openai.com/index/gpt-4-research/ : «through our current post-training process, the calibration is reduced».

OLD:
```
Αυτό ονομάζεται <em>βαθμονόμηση</em> (calibration).
```
NEW:
```
Το πόσο συμφωνεί αυτή η δηλωμένη σιγουριά με την πραγματική συχνότητα των σωστών απαντήσεων ονομάζεται <em>βαθμονόμηση</em> (calibration).
```
Evidence: Calibration is the agreement of confidence and accuracy, not the statement of a confidence (OpenAI page: «its predicted confidence in an answer generally matches the probability of being correct»).

OLD:
```
This is called <em>calibration</em>.
```
NEW:
```
How well this stated confidence matches the actual frequency of correct answers is called <em>calibration</em>.
```
Evidence: Same.

OLD:
```
πρόσθετες τεχνικές:
```
NEW:
```
πρόσθετες τεχνικές, που βελτιώνουν τη χρησιμότητα αλλά μπορεί και να χειροτερέψουν τη βαθμονόμηση:
```
Evidence: Kadavath et al. 2022, https://arxiv.org/abs/2207.05221 : «larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format»; Xiong et al. 2023, https://arxiv.org/abs/2306.13063 : «LLMs, when verbalizing their confidence, tend to be overconfident … As model capability scales up, both calibration and failure prediction performance improve»; OpenAI, https://openai.com/index/gpt-4-research/ : «through our current post-training process, the calibration is reduced».

OLD:
```
Additional techniques are used:
```
NEW:
```
Additional techniques are used, which make models more useful but can also worsen calibration:
```
Evidence: Kadavath et al. 2022, https://arxiv.org/abs/2207.05221 : «larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format»; Xiong et al. 2023, https://arxiv.org/abs/2306.13063 : «LLMs, when verbalizing their confidence, tend to be overconfident … As model capability scales up, both calibration and failure prediction performance improve»; OpenAI, https://openai.com/index/gpt-4-research/ : «through our current post-training process, the calibration is reduced».

OLD:
```
Αναπτύσσονται ήδη μετρικές αυτο-αντανάκλασης, που δείχνουν πώς τα συστήματα μπορούν να βελτιωθούν σε αυτόν τον τομέα.
```
NEW:
```
Μια μετρική αυτού του είδους είναι η SelfReflect, από ερευνητές της Apple (2025). Οι δοκιμές έδειξαν ότι τα μοντέλα δεν περιγράφουν μόνα τους πιστά την αβεβαιότητά τους, αλλά τα καταφέρνουν όταν τους δίνονται πολλές δικές τους απαντήσεις στην ίδια ερώτηση.
```
Evidence: Kirchhof et al., SelfReflect, https://arxiv.org/abs/2505.20295 : «modern LLMs are, across the board, incapable of revealing what they are uncertain about … However, … LLMs are able to generate faithful summaries of their uncertainties if we help them by sampling multiple outputs».

OLD:
```
New self-reflection metrics are already being developed, showing how systems 
    might improve in this dimension.
```
NEW:
```
One such metric is SelfReflect, by researchers at Apple (2025). The tests showed that models do not faithfully describe 
    their uncertainty by themselves, but they can when given many of their own answers to the same question.
```
Evidence: Kirchhof et al., SelfReflect, https://arxiv.org/abs/2505.20295 : «modern LLMs are, across the board, incapable of revealing what they are uncertain about … However, … LLMs are able to generate faithful summaries of their uncertainties if we help them by sampling multiple outputs».

OLD:
```
<li>μπορούν συχνά να εκτιμήσουν τη βεβαιότητά τους αρκετά σωστά,</li>
```
NEW:
```
<li>μπορούν σε ορισμένες δοκιμές να εκτιμήσουν τη βεβαιότητά τους αρκετά σωστά,</li>
```
Evidence: Kadavath et al. 2022, https://arxiv.org/abs/2207.05221 : «larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format»; Xiong et al. 2023, https://arxiv.org/abs/2306.13063 : «LLMs, when verbalizing their confidence, tend to be overconfident … As model capability scales up, both calibration and failure prediction performance improve»; OpenAI, https://openai.com/index/gpt-4-research/ : «through our current post-training process, the calibration is reduced».

OLD:
```
<li>can often estimate their confidence reasonably well,</li>
```
NEW:
```
<li>can in some tests estimate their confidence reasonably well,</li>
```
Evidence: Kadavath et al. 2022, https://arxiv.org/abs/2207.05221 : «larger models are well-calibrated on diverse multiple choice and true/false questions when they are provided in the right format»; Xiong et al. 2023, https://arxiv.org/abs/2306.13063 : «LLMs, when verbalizing their confidence, tend to be overconfident … As model capability scales up, both calibration and failure prediction performance improve»; OpenAI, https://openai.com/index/gpt-4-research/ : «through our current post-training process, the calibration is reduced».

OLD:
```
Ένα παλαιότερο μοντέλο θα μπορούσε να «μάθει» αυτό το λανθασμένο μοτίβο 
    και να δημιουργήσει λάθος απάντηση ή να δείξει αδικαιολόγητη αβεβαιότητα.
```
NEW:
```
Ένα παλαιότερο μοντέλο θα μπορούσε να «μάθει» αυτό το λανθασμένο μοτίβο 
    και να δώσει λάθος απάντηση με σιγουριά. Η σωστή απάντηση είναι η Καμπέρα.
```
Evidence: The example did not give the right answer: the capital of Australia is Canberra, https://en.wikipedia.org/w/index.php?title=Canberra&action=raw

OLD:
```
An older model might have “learned” this incorrect pattern and produced a wrong answer 
    or shown unjustified uncertainty.
```
NEW:
```
An older model might have “learned” this incorrect pattern and given a wrong answer 
    with confidence. The right answer is Canberra.
```
Evidence: Same.

OLD:
```
alt="AI system evaluating accuracy and uncertainty in mathematical and language tasks together with a human analyst."
```
NEW:
```
alt="Κολάζ με τα γράμματα AI, γρανάζια, λαμπτήρες και το περίγραμμα ενός κεφαλιού"
```
Evidence: The old alt text describes something that is not in the picture (image 20_00).

## 23 — fake news as epidemic
OLD:
```
πολλές τεχνικές που χρησιμοποιούνται
    για την εξάπλωση φημών, παραπληροφόρησης και ψευδοεπιστήμης μοιάζουν εντυπωσιακά με μοντέλα
    που εξηγούν
```
NEW:
```
πολλά μοντέλα που περιγράφουν
    την εξάπλωση φημών, παραπληροφόρησης και ψευδοεπιστήμης μοιάζουν με εκείνα
    που εξηγούν
```
Evidence: The sentence compared «techniques for spreading rumours» with models; it is the models that are similar.

OLD:
```
many techniques used to propagate rumours,
    misinformation and pseudo-science closely resemble models used to explain how
```
NEW:
```
many models that describe how rumours,
    misinformation and pseudo-science spread closely resemble those that explain how
```
Evidence: Same.

OLD:
```
γίνει μεγαλύτερος από 1, τότε τα fake news τείνουν να εξαπλώνονται
    <strong>εκθετικά</strong>.
```
NEW:
```
γίνει μεγαλύτερος από 1, τότε τα fake news εξαπλώνονται στην αρχή
    <strong>σχεδόν εκθετικά</strong>, μέχρι να λιγοστέψουν οι «ευάλωτοι».
```
Evidence: SIR: dI/dt = (βS/N − γ)I, exponential only while S ≈ N; the growth stops when S/N < 1/R₀.

OLD:
```
fake news can grow and spread <strong>exponentially</strong> across a network.
```
NEW:
```
fake news spreads almost <strong>exponentially</strong> at first, until the “susceptible” users run low.
```
Evidence: Same.

OLD:
```
<p>Οι μαθηματικές και εμπειρικές μελέτες δείχνουν ότι τα ψεύδη συχνά:</p>
```
NEW:
```
<p>Οι μελέτες προτείνουν ορισμένες εξηγήσεις. Τα ψεύδη συχνά:</p>
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
<li>είναι <strong>απλούστερα</strong> στην αφήγηση,</li>
```
NEW:
```
<li>φαίνονται πιο <strong>καινούρια</strong> από τις αληθινές ειδήσεις,</li>
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017. «Simpler» has no support in the study.

OLD:
```
<li>πιο <strong>συγκινησιακά φορτισμένα</strong>,</li>
```
NEW:
```
<li>προκαλούν <strong>έκπληξη</strong> και <strong>αποστροφή</strong>,</li>
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
<p>Mathematical and empirical studies have shown that false stories tend to be:</p>
```
NEW:
```
<p>Studies suggest some explanations. False stories often:</p>
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
<li>more <strong>simplified</strong> and easier to process,</li>
```
NEW:
```
<li>look more <strong>novel</strong> than true stories,</li>
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
<li>more <strong>emotional</strong>,</li>
```
NEW:
```
<li>provoke <strong>surprise</strong> and <strong>disgust</strong>,</li>
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
<li>and more “shareable” due to <strong>sensational headlines</strong>,
          <strong>images</strong> and strong <strong>emotional triggers</strong>.</li>
```
NEW:
```
<li>and come with <strong>sensational headlines</strong>
          and <strong>images</strong> that encourage sharing.</li>
```
Evidence: Grammar after the corrected introduction.

OLD:
```
<strong>συναισθηματικά triggers</strong> που αυξάνουν θεαματικά την «ικανότητα μετάδοσης».
```
NEW:
```
<strong>συναισθηματικά ερεθίσματα</strong> που ευνοούν την κοινοποίηση.
```
Evidence: English leftover, overstatement.

OLD:
```
είναι συχνά
    <strong>πολύ υψηλότερη</strong> για
```
NEW:
```
μπορεί να είναι
    <strong>υψηλότερη</strong> για
```
Evidence: 70 % more likely to be retweeted is «higher», the study does not fit an SIR model. Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
is often
    <strong>much higher</strong> for
```
NEW:
```
can be
    <strong>higher</strong> for
```
Evidence: Same.

OLD:
```
Σε έρευνες του MIT έχει βρεθεί ότι τα fake news έχουν σημαντικά μεγαλύτερη πιθανότητα
    να κοινοποιηθούν από πραγματικές ειδήσεις, και συχνά φτάνουν πιο μακριά και πιο γρήγορα
    μέσα στα κοινωνικά δίκτυα.
```
NEW:
```
Μελέτη των Vosoughi, Roy και Aral (MIT, περιοδικό Science, 2018) για το Twitter των ετών 2006–2017 βρήκε ότι οι ψευδείς ειδήσεις
    είχαν 70% μεγαλύτερη πιθανότητα να αναδημοσιευτούν, ενώ οι αληθινές χρειάζονταν περίπου εξαπλάσιο χρόνο
    για να φτάσουν σε 1.500 ανθρώπους.
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
Research from MIT has found that false stories can be significantly more likely to be
    shared than true ones, and often reach more people and travel further in social networks.
```
NEW:
```
A study by Vosoughi, Roy and Aral (MIT, Science, 2018) of Twitter in 2006–2017 found that false stories were
    70% more likely to be retweeted, while true ones took about six times as long to reach 1,500 people.
```
Evidence: Vosoughi, Roy, Aral, «The spread of true and false news online», Science 2018; MIT News, https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308 : «false news stories are 70 percent more likely to be retweeted than true stories are. It also takes true stories about six times as long to reach 1,500 people»; «People respond to false news more with surprise and disgust»; «False news is more novel»; data: about 126,000 cascades, 2006–2017.

OLD:
```
είναι από τα ισχυρότερα μαθηματικά εργαλεία που χρησιμοποιούνται
    σήμερα στην αναγνώριση ψευδούς περιεχομένου.
```
NEW:
```
είναι ένα από τα εργαλεία που χρησιμοποιούνται
    για την αναγνώριση ψευδούς περιεχομένου. Το αποτέλεσμα είναι πιθανότητα και όχι απόδειξη.
```
Evidence: Superlative without a source.

OLD:
```
is one of the most powerful mathematical tools used today to detect
    and flag
```
NEW:
```
is one of the tools used to detect
    and flag
```
Evidence: Same.

OLD:
```
<strong>availability heuristic</strong> (αν κάτι το βλέπω συνέχεια, μου φαίνεται αληθινό)
```
NEW:
```
<strong>illusory truth effect</strong> (αν κάτι το βλέπω συνέχεια, μου φαίνεται αληθινό)
```
Evidence: The tendency to believe what is repeated is the illusory truth effect, https://en.wikipedia.org/w/index.php?title=Illusory_truth_effect&action=raw : «the tendency to believe false information to be correct after repeated exposure»; the availability heuristic judges by what comes easily to mind, https://en.wikipedia.org/w/index.php?title=Availability_heuristic&action=raw

OLD:
```
<li><strong>availability heuristic</strong>,</li>
```
NEW:
```
<li><strong>illusory truth effect</strong> (repetition makes a claim seem true),</li>
```
Evidence: The tendency to believe what is repeated is the illusory truth effect, https://en.wikipedia.org/w/index.php?title=Illusory_truth_effect&action=raw : «the tendency to believe false information to be correct after repeated exposure»; the availability heuristic judges by what comes easily to mind, https://en.wikipedia.org/w/index.php?title=Availability_heuristic&action=raw

OLD:
```
Όλα αυτά αυξάνουν δραματικά τον
```
NEW:
```
Όλα αυτά μπορούν να αυξήσουν τον
```
Evidence: Overstatement.

OLD:
```
All these mechanisms dramatically increase the
```
NEW:
```
All these mechanisms can increase the
```
Evidence: Same.

OLD:
```
<strong>Fake news</strong> are not only a social or political phenomenon; they are also a
```
NEW:
```
<strong>Fake news</strong> is not only a social or political phenomenon; it is also a
```
Evidence: English grammar (uncountable).

OLD:
```
Why Do Fake News Spread Faster than the Truth?
```
NEW:
```
Why Does Fake News Spread Faster than the Truth?
```
Evidence: English grammar.

OLD:
```
είναι <strong>λιγότερο ευάλωτες</strong> στην παραπληροφόρηση.
```
NEW:
```
είναι πιθανότατα <strong>λιγότερο ευάλωτες</strong> στην παραπληροφόρηση.
```
Evidence: No comparative study of societies is cited.

OLD:
```
<strong>critical thinking</strong> are <strong>less vulnerable</strong> to misinformation.
```
NEW:
```
<strong>critical thinking</strong> are probably <strong>less vulnerable</strong> to misinformation.
```
Evidence: Same.

OLD:
```
alt="Mathematical symbols and network diagrams illustrating how math helps block the spread of fake news."
```
NEW:
```
alt="Χρωματιστό δίκτυο από κόμβους και γραμμές πάνω σε φόντο με μαθηματικά σκίτσα"
```
Evidence: Greek alt text, what is seen (image 23_00).

## 24 — teachers’ salaries
OLD:
```
alt="A Greek teacher in a traditional classroom setting, standing confidently at a chalkboard filled with mathematical equations and Greek text. Warm afternoon light illuminates the room, students' desks visible in the foreground with notebooks and pencils. Authentic Mediterranean school atmosphere, documentary photography style, respectful and dignified portrayal, high resolution, 16:9 aspect ratio."
```
NEW:
```
alt="Καθηγητής μπροστά σε πίνακα με τη συνάρτηση f(x) = ax² + bx + c και τη διακρίνουσα Δ = b² − 4ac, με μαθητές στα θρανία"
```
Evidence: The alt text was the English order for the picture. The formulas on the board are correct (image 24_00).

OLD:
```
💡 Μια σκέψη</h3>
```
NEW:
```
💡 Η αξία της αναγνώρισης</h3>
```
Evidence: The same heading «Μια σκέψη» stood twice; the paragraph speaks of «αναγνώριση».

OLD:
```
<p><em>— Η ομάδα του eisatopon.gr</em></p>
</div>
```
NEW:
```
<p><em>— Η ομάδα του eisatopon.gr</em></p>
</div>
</div>
```
Evidence: One </div> was missing (parser: one div left open).

## TITLE 0: Μηχανική μάθηση: Πώς μαθαίνουν οι υπολογιστές από τα δεδομένα και τα τρία είδη της
## TITLE 1: Βιομετρικά δεδομένα: Τα μαθηματικά για αποτύπωμα, ίριδα, πρόσωπο και φωνή
## TITLE 2: Πώς εκπαιδεύεται η τεχνητή νοημοσύνη στα μαθηματικά: Από τα δεδομένα στη δοκιμή
## TITLE 3: Εντροπία του Shannon: Ο τύπος που μετρά την πληροφορία και την αβεβαιότητα
## TITLE 4: Ludwig Boltzmann και S = k log W: Τι σημαίνει ο τύπος της εντροπίας στον τάφο του
## TITLE 5: Εξίσωση Boltzmann: Γιατί ο καφές με το γάλα δεν ξεχωρίζουν ποτέ ξανά
## TITLE 9: Alison Etheridge: Πώς οι πιθανότητες εξηγούν την εξέλιξη των γονιδίων
## TITLE 11: Κρίση του 2008: Γιατί απέτυχαν τα μαθηματικά μοντέλα της χρηματοοικονομικής
## TITLE 12: Μπορούν τα μαθηματικά να προβλέψουν την επόμενη οικονομική κρίση;
## TITLE 14: Δείκτης πίτσας του Πενταγώνου: Μπορούν οι παραγγελίες να προβλέψουν μια κρίση;
## TITLE 15: Μαθηματικό μοντέλο για τις διαρρήξεις: Πώς σχηματίζονται τα «θερμά σημεία»
## TITLE 16: Μαθηματικά στο σχολείο μέχρι το 2100: Δέκα πιθανές αλλαγές στη διδασκαλία
## TITLE 17: Πώς να καταλάβεις τα μαθηματικά: Έξι βήματα από τους τύπους στην πραγματικότητα
## TITLE 18: Fake news και αριθμοί: Πώς ελέγχουμε ποσοστά, γραφήματα και μέσους όρους
## TITLE 19: Τι είναι ο μαθηματικός γραμματισμός και γιατί χρειάζεται στην καθημερινή ζωή
## TITLE 20: Ξέρει η τεχνητή νοημοσύνη πότε έχει δίκιο; Βεβαιότητα και βαθμονόμηση των μοντέλων
## TITLE 23: Πώς διαδίδονται τα fake news: Το μοντέλο SIR των επιδημιών και η θεωρία γράφων
## TITLE 24: Τι θα άλλαζε στην εκπαίδευση αν διπλασιάζονταν οι μισθοί των εκπαιδευτικών;

## UNVERIFIED
- 11: the Slate article and its quotation were not found (WebSearch in French and English; slate.fr answers 403 to scripts). Quotation and attribution are removed by edits.
- 14: the number «38.000 ακόλουθοι» was not confirmed; removed by an edit.

## NOTES
- 2: the OLD block of the second list is about 170,000 characters long (text pasted from X, one span with inline style per word). It is one exact substring; after the edit the post shrinks from 175,765 to about 9,000 characters.
- 5: the text speaks of the kinetic Boltzmann equation, not of S = k log W; the wrong identification of entropy with complexity is removed in all places.
- 16, 24: opinion articles; the opinion is not changed. For 24 the owner may want to know that a real experiment exists: Indonesia doubled the base pay of certified teachers; de Ree, Muralidharan, Pradhan, Rogers, «Double for Nothing?», Quarterly Journal of Economics 133 (2018), found better satisfaction and less financial stress, but no effect on pupils’ results after two and three years (https://www.nber.org/papers/w21806). Not added to the text.
- 18: all numbers recomputed (50 %, 25 %, 10 points, 3.000/1.000 €, 99 %, 0 %, 100→120→96, 2 points/20 %, 75 %); bar heights in pixels 30/90 and 80/100 are exact; the four links answer HTTP 200 and ONS/UNESCO say what the text says.
- Links: epubs.siam.org answers 403 to scripts (bot block), the page exists.

## IMG 4: AI-made bust presented as Boltzmann; replaced by the real portrait (edit)
## IMG 5: AI picture 05_00 with meaningless formulas; removed (edit), portrait 05_01 stays
## IMG 12: screenshot with garbled formulas and viewer arrows; replaced by the picture of ar8#13 (edit)
## IMG 15: unrelated «Dark Web» clip-art with a foreign watermark; replaced by a computed SVG (edit)
## IMG 17: AI picture with «F = 1/ma» and other wrong formulas; replaced by an exact SVG (edit)
## IMG 20: AI collage with unreadable small print («Cut8»), no formula or claim; may stay as decoration
## IMG 23: abstract network with unreadable scribbles, no claim; may stay
- 23: the language buttons work through theme CSS (.post-lang / .post-lang.active, found in the live page). Buttons of 3, 4, 9, 11, 12, 20 clicked in Chromium: each shows its own language.

## DESC
- 0: Τι είναι η μηχανική μάθηση, ποια είναι τα τρία βασικά είδη της, ποιους περιορισμούς έχει και πού τη συναντάμε στην καθημερινή ζωή.
- 1: Πώς ένα αποτύπωμα, μια ίριδα, ένα πρόσωπο ή μια φωνή γίνονται αριθμοί και πώς ένα κατώφλι απόστασης κρίνει την ταυτοποίηση.
- 2: Τα στάδια με τα οποία ένα σύστημα τεχνητής νοημοσύνης εκπαιδεύεται στα μαθηματικά και οι κυριότερες εφαρμογές του.
- 3: Ο ορισμός της εντροπίας του Shannon, η σημασία της βάσης 2 και σύγκριση ενός τίμιου με ένα πειραγμένο νόμισμα.
- 4: Ο τύπος S = k log W, το Θεώρημα H, η σταθερά k και οι «εγκέφαλοι του Μπόλτσμαν» με απλά λόγια, στα ελληνικά και στα αγγλικά.
- 5: Τι περιγράφει η εξίσωση Boltzmann, πώς εξηγεί την κατεύθυνση του χρόνου και γιατί η εντροπία δεν είναι το ίδιο με την πολυπλοκότητα.
- 9: Το έργο της Alison Etheridge στη γενετική πληθυσμών: πώς η τυχαία αναπαραγωγή οδηγεί σε νόμους για τις συχνότητες των γονιδίων.
- 11: Τι έδειξε η κρίση του 2008 για τα χρηματοοικονομικά μοντέλα: εύθραυστες υποθέσεις, ακραίοι κίνδυνοι και ανθρώπινη συμπεριφορά.
- 12: Κίνηση Brown, θεωρία χάους, δίκτυα τραπεζών και δείκτης VIX: τι μπορούν και τι δεν μπορούν να πουν για μια οικονομική κρίση.
- 14: Η ιστορία του «δείκτη πίτσας» πριν από την επίθεση της 12ης Ιουνίου 2025 και γιατί μια σύμπτωση δεν αρκεί για πρόβλεψη.
- 15: Πώς ένα μοντέλο ερευνητών του UCLA με τυχαίους περιπάτους εξηγεί γιατί οι διαρρήξεις συγκεντρώνονται σε λίγες περιοχές.
- 16: Δέκα ιδέες για το πώς μπορεί να αλλάξει η διδασκαλία των μαθηματικών: στατιστική, γραμμική άλγεβρα, κώδικας, μοντελοποίηση.
- 17: Έξι πρακτικά βήματα για να δεις τα μαθηματικά πίσω από τους τύπους, με παραβολές, τον νόμο F = ma και δυναμικά εργαλεία.
- 18: Παραδείγματα με ποσοστά, άξονες, μέσους όρους και «99% ακρίβεια» που δείχνουν πώς διαβάζουμε σωστά τους αριθμούς μιας είδησης.
- 19: Τι σημαίνει μαθηματικός γραμματισμός, πώς τον ορίζει ο ΟΟΣΑ και πού μας χρειάζεται στην εργασία και στην κοινωνία.
- 20: Τι σημαίνει βαθμονόμηση ενός γλωσσικού μοντέλου, πώς βελτιώνονται οι απαντήσεις του και γιατί χρειάζεται ανθρώπινος έλεγχος.
- 23: Το μοντέλο SIR, η θεωρία γράφων και ο συλλογισμός Bayes ως εργαλεία για να μελετάμε και να περιορίζουμε τις ψευδείς ειδήσεις.
- 24: Μια σκέψη της ομάδας του eisatopon.gr για το τι θα σήμαινε ο διπλασιασμός των μισθών όλων των εκπαιδευτικών.
