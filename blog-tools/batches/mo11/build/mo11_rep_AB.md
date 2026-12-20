# mo11 — group AB (indices 0–24)

What I checked and how. I read the 'content' HTML of all 25 posts and looked at every image in mo11i/ (00, 01, 03, 11–18, 20–24). All of them are logos, photos or decorations; no problem is given only as an image, and there is no math inside an image.
- **Math** (script mo11AB_math.py): #1 (no answer given), #2 (the numerator $\sin 3x\cos(60^\circ-x)+1$ has minimum 0.1199 > 0, so the equation has no solution for any $m$; the statement is valid as a trick question), #4 (exact integer recurrence for exponent 1998: $p^2-Dq^2=1$, so $N=p^2$ exists), #5, #16 and #17 (random sampling, no counterexample), #9 (the expression factors as $(x-y)(x-z)(y-z)$; the maximum ratio is 0.95 < 1), #10 ($x^6-2a+1=(x-1)^2(x^4-x^2+1)\ge 0$), #12 (no answer given), #18 (the only triple is (1,2,3)), #22 (linear $P(t)=at+(1-a)$ works), #23 (5°, 175°, 2484 diagonals).
- **News and results**: #0, #6, #7, #19, #20 and #24 checked against imo-official: results/team/year/2012/, results/team/country/HEL/, results/individual/country/HEL/, and editions/<year>/ for the number of countries. For #19 a script (mo11AB_cmp19.py) compares every year, rank, team total and individual row of the post with the official data. #18: the year numbering comes from es.wikipedia raw. #23: the Archimedes numbering follows the mo9 report (2016 = 33rd, so 1989 = 6th).
- **Links**: curl -L -A "eisatopon-image-research/1.0" on every external link in #0, #3, #6, #11, #13 (all 126 links), #14, #15 (all 31), #19 (all 184 distinct hrefs), #20–#24. I explored the new bamo.org archive and the eclass MATH206 folders, and for cut-the-knot, imomath, the Brazitikos PDF and JBMO SL 2010 I used WebSearch.
- **Text**: a python regex scan for Greek/Latin mixing, Greek inside math, AI leftovers (none found) and title rules.
- **Duplicates**: I grepped every batch JSON for distinctive strings of each problem post.
- **OLD blocks**: every OLD satisfies content.count(OLD)==1, and the fixes of each post apply in the order listed without conflict (script mo11AB_mkrep.py). The LINKS sections for #15 and #19 apply AFTER the OLD/NEW fixes of the same post.

## 1 — Ερωτηματικό στο τέλος της ερώτησης
OLD:
```
διαστάσεων $10\times 10\times 1$.</div>
```
NEW:
```
διαστάσεων $10\times 10\times 1$;</div>
```
Evidence: Η πρόταση είναι ερώτηση («Ποιος είναι ...»)· στα ελληνικά χρειάζεται «;».

## 3 — Λάθος έτος στο URL: JNMO 2007
OLD:
```
year=2008&amp;">Turkey JNMO 2007</a>
```
NEW:
```
year=2007&amp;">Turkey JNMO 2007</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2007» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2007, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2006
OLD:
```
year=2008&amp;">Turkey JNMO 2006</a>
```
NEW:
```
year=2006&amp;">Turkey JNMO 2006</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2006» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2006, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2005
OLD:
```
year=2008&amp;">Turkey JNMO 2005</a>
```
NEW:
```
year=2005&amp;">Turkey JNMO 2005</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2005» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2005, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2004
OLD:
```
year=2008&amp;">Turkey JNMO 2004</a>
```
NEW:
```
year=2004&amp;">Turkey JNMO 2004</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2004» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2004, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2003
OLD:
```
year=2008&amp;">Turkey JNMO 2003</a>
```
NEW:
```
year=2003&amp;">Turkey JNMO 2003</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2003» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2003, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2002
OLD:
```
year=2008&amp;">Turkey JNMO 2002</a>
```
NEW:
```
year=2002&amp;">Turkey JNMO 2002</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2002» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2002, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2001
OLD:
```
year=2008&amp;">Turkey JNMO 2001</a>
```
NEW:
```
year=2001&amp;">Turkey JNMO 2001</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2001» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2001, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 2000
OLD:
```
year=2008&amp;">Turkey JNMO 2000</a>
```
NEW:
```
year=2000&amp;">Turkey JNMO 2000</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 2000» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 2000, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 1999
OLD:
```
year=2008&amp;">Turkey JNMO 1999</a>
```
NEW:
```
year=1999&amp;">Turkey JNMO 1999</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 1999» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 1999, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 1998
OLD:
```
year=2008&amp;">Turkey JNMO 1998</a>
```
NEW:
```
year=1998&amp;">Turkey JNMO 1998</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 1998» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 1998, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 1997
OLD:
```
year=2008&amp;">Turkey JNMO 1997</a>
```
NEW:
```
year=1997&amp;">Turkey JNMO 1997</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 1997» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 1997, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 3 — Λάθος έτος στο URL: JNMO 1996
OLD:
```
year=2008&amp;">Turkey JNMO 1996</a>
```
NEW:
```
year=1996&amp;">Turkey JNMO 1996</a>
```
Evidence: Ο σύνδεσμος με κείμενο «Turkey JNMO 1996» δείχνει στο year=2008 (όπως και οι σύνδεσμοι 2008 και άλλων 11 ετών). Η παράμετρος year πρέπει να είναι 1996, όπως στον σύνδεσμο «Turkey JNMO 2009» (year=2009). Δεν μπόρεσα να ελέγξω τον προορισμό: το AoPS δίνει 403 σε bot· βλ. UNVERIFIED.

## 4 — Ελληνικό Ν μέσα στα μαθηματικά
OLD:
```
αριθμός $Ν$, τέτοιος
```
NEW:
```
αριθμός $N$, τέτοιος
```
Evidence: Στο $Ν$ το γράμμα είναι το ελληνικό Ν (U+039D, έλεγχος με python)· στην εξίσωση από κάτω είναι λατινικό N ($\sqrt{N}$). Πρέπει να είναι το ίδιο σύμβολο.

## 4 — Ερωτηματικό στο τέλος της ερώτησης
OLD:
```
=\sqrt{N}-\sqrt{N-1}$.</div>
```
NEW:
```
=\sqrt{N}-\sqrt{N-1}$;</div>
```
Evidence: Η πρόταση είναι ερώτηση («Υπάρχει ...»). Έλεγχος της απάντησης (mo11AB_math.py): η αναδρομή για $(\sqrt{1997}-\sqrt{1996})^{1998}=p+q\sqrt{1997\cdot1996}$ δίνει $p>0$, $q<0$ και $p^2-1997\cdot1996\,q^2=1$. Άρα ισχύει με $N=p^2$ («n=1998: p^2-D q^2 = 1  p>0: True q<0: True»). Η εκφώνηση είναι σωστή.

## 6 — «ΕΜ.Ε.» → «Ε.Μ.Ε.» και τόνος
OLD:
```
Το παράρτημά της ΕΜ.Ε. Τρικάλων
```
NEW:
```
Το παράρτημα της Ε.Μ.Ε. Τρικάλων
```
Evidence: Η συντομογραφία της Ελληνικής Μαθηματικής Εταιρείας είναι «Ε.Μ.Ε.» (λείπει τελεία). Το «της» εδώ είναι άρθρο της γενικής («της Ε.Μ.Ε.») και όχι εγκλιτική αντωνυμία, άρα δεν μπαίνει δεύτερος τόνος. Το «Παράρτημά μας» πιο κάτω είναι σωστό.

## 7 — Γραμματική: «Οικιακής Οικονομίας»
OLD:
```
Τμήματος Οικιακής Οικονομία &amp; Οικολογίας
```
NEW:
```
Τμήματος Οικιακής Οικονομίας &amp; Οικολογίας
```
Evidence: Χρειάζεται γενική πτώση, όπως στα «Οικιακής» και «Οικολογίας».

## 7 — Διαλυτικά: «Μωραΐτη»
OLD:
```
Σχολή Μωραϊτη
```
NEW:
```
Σχολή Μωραΐτη
```
Evidence: Ορθογραφία: το σχολείο λέγεται «Σχολή Μωραΐτη» (το ΐ παίρνει τόνο και διαλυτικά).

## 7 — Περιττή τελεία στην ώρα
OLD:
```
14.45.-15.00:
```
NEW:
```
14.45-15.00:
```
Evidence: Τυπογραφικό λάθος: όλες οι άλλες ώρες είναι γραμμένες ως «ΩΩ.ΛΛ-ΩΩ.ΛΛ».

## 11 — Εικόνα μέσω http (mixed content)
OLD:
```
src="http://www.imc-math.org.uk/images/imc-logo.jpg"
```
NEW:
```
src="https://www.imc-math.org.uk/images/imc-logo.jpg"
```
Evidence: curl -L https://www.imc-math.org.uk/images/imc-logo.jpg → 200 image/jpeg.

## 11 — IMC 2010: νέα διεύθυνση στο eclass
OLD:
```
href="http://eclass.uoa.gr/modules/document/file.php/MATH206/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%94%CE%B9%CE%B1%CE%B3%CF%89%CE%BD%CE%B9%CF%83%CE%BC%CF%8E%CE%BD%20%CE%95%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%9F%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%B5%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%BF%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC%202010.pdf"
```
NEW:
```
href="https://eclass.uoa.gr/modules/document/file.php/MATH206/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20-%20%CE%9B%CF%8D%CF%83%CE%B5%CE%B9%CF%82%20%CE%94%CE%B9%CE%B1%CE%B3%CF%89%CE%BD%CE%B9%CF%83%CE%BC%CF%8E%CE%BD%20%CE%95%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%9F%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%B4%CE%B9%CE%B1%CE%B3%CF%89%CE%BD%CE%B9%CF%83%CE%BC%CE%BF%CF%8D%20%CE%B5%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%BF%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC%202010"
```
Evidence: Ο παλιός σύνδεσμος δίνει 404 (curl -L). Το μάθημα MATH206 («Φοιτητικοί Μαθηματικοί Διαγωνισμοί») υπάρχει ακόμα: https://eclass.uoa.gr/modules/document/index.php?course=MATH206&openDir=/4fb0f789f8l8 → «Θέματα διαγωνισμού επιλογής ομάδας IMC 2010 107.48 KB 8/10/24». Ο νέος σύνδεσμος (από το href της σελίδας) → 200 application/pdf, 1 σελίδα, κείμενο «Probl mata gia to diagwnismì epilog c gia ton IMC 2010» (παλιά ελληνική γραμματοσειρά: «Προβλήματα για το διαγωνισμό επιλογής για τον IMC 2010»).

## 11 — IMC 2011: δεν υπάρχει πια στο eclass (αφαίρεση συνδέσμου)
OLD:
```
<a href="http://eclass.uoa.gr/modules/document/file.php/MATH206/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%94%CE%B9%CE%B1%CE%B3%CF%89%CE%BD%CE%B9%CF%83%CE%BC%CF%8E%CE%BD%20%CE%95%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%9F%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%B5%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%BF%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC%202011.pdf"><span style="font-size: large;"><span style="color: #741b47;">Θέματα</span> <span style="color: #741b47;">επιλογής</span> <span style="color: #741b47;">ομάδας</span> <span style="color: #741b47;">IMC</span> <span style="color: #741b47;">2011</span></span></a>
```
NEW:
```
<span style="font-size: large;"><span style="color: #741b47;">Θέματα</span> <span style="color: #741b47;">επιλογής</span> <span style="color: #741b47;">ομάδας</span> <span style="color: #741b47;">IMC</span> <span style="color: #741b47;">2011</span></span>
```
Evidence: 404. Ο ίδιος φάκελος του eclass έχει μόνο «IMC 2010», «IMC 2017» και «IMC 2025». Ο κατάλογος του μαθήματος δεν έχει άλλο αρχείο του 2011 (έλεγξα και τους 5 υποφακέλους).

## 11 — IMC 2012: δεν υπάρχει πια στο eclass (αφαίρεση συνδέσμου)
OLD:
```
<a href="http://eclass.uoa.gr/modules/document/file.php/MATH206/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%94%CE%B9%CE%B1%CE%B3%CF%89%CE%BD%CE%B9%CF%83%CE%BC%CF%8E%CE%BD%20%CE%95%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%9F%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC/%CE%98%CE%AD%CE%BC%CE%B1%CF%84%CE%B1%20%CE%B5%CF%80%CE%B9%CE%BB%CE%BF%CE%B3%CE%AE%CF%82%20%CE%BF%CE%BC%CE%AC%CE%B4%CE%B1%CF%82%20IMC%202012.pdf"><span style="font-size: large;"><span style="color: #741b47;">Θέματα</span> <span style="color: #741b47;">επιλογής</span> <span style="color: #741b47;">ομάδας</span> <span style="color: #741b47;">IMC</span> <span style="color: #741b47;">2012</span></span></a>
```
NEW:
```
<span style="font-size: large;"><span style="color: #741b47;">Θέματα</span> <span style="color: #741b47;">επιλογής</span> <span style="color: #741b47;">ομάδας</span> <span style="color: #741b47;">IMC</span> <span style="color: #741b47;">2012</span></span>
```
Evidence: Όπως για το 2011: 404 και δεν υπάρχει στον φάκελο. (Το μάθημα έχει μόνο το «Θέματα προκριματικού διαγωνισμού για τον IMC 2026».)

## 17 — Λάθος «coxy» και cos χωρίς backslash
OLD:
```
$\mid{cosx}\mid + \mid{coxy}\mid+\mid{cosz}\mid\geq1$
```
NEW:
```
$\mid\cos x\mid + \mid\cos y\mid+\mid\cos z\mid\geq1$
```
Evidence: Το «coxy» είναι τυπογραφικό λάθος για το $\cos y$ (οι μεταβλητές είναι $x,y,z$). Χωρίς το \cos το LaTeX βγάζει πλάγια γράμματα «cosx». Έλεγχος (mo11AB_math.py, 300000 δείγματα με $x+y+z=0$): «min sum = 1.0019…» ≥ 1, άρα η ανισότητα στέκει.

## 18 — Ορθογραφία «εφαπτόμενες» και ελληνικά μέσα σε math
OLD:
```
οι εφαππτομένες $εφA, εφB, εφC$ είναι
```
NEW:
```
οι εφαπτόμενες εφ$A$, εφ$B$, εφ$C$ είναι
```
Evidence: Το «εφαππτομένες» έχει διπλό π. Τα ελληνικά «εφ» βγαίνουν από το math mode (κανόνας: όχι ελληνικές λέξεις μέσα σε math). Έλεγχος της απάντησης (mo11AB_math.py): η μόνη τριάδα θετικών ακεραίων με $\tan C=\frac{p+q}{pq-1}$ είναι «{(1, 2, 3)}», δηλαδή γωνίες 45°, 63.4349°, 71.5651°. Η εκφώνηση είναι σωστή. Η αρίθμηση «34th Spanish MO 1998» επιβεβαιώνεται από es.wikipedia (raw) «Olimpiada Matemática Española»: «Edición 54 - Año 2018», άρα το 1998 ήταν η 34η.

## 19 — Λάθος κατάταξη 1983
OLD:
```
Ranking: 32/32
```
NEW:
```
Ranking: 17/32
```
Evidence: imo-official https://www.imo-official.org/results/team/country/HEL/: «['1983', '17', '50%', '96', …, '3' (B)]». Η βαθμολογία 96 και τα 3 χάλκινα της ανάρτησης συμφωνούν, μόνο η κατάταξη είναι λάθος. Από https://www.imo-official.org/editions/1983/: «32 Countries».

## 19 — Λάθος κατάταξη 1992
OLD:
```
Ranking: 48/64
```
NEW:
```
Ranking: 45/64
```
Evidence: imo-official team/country/HEL: «['1992', '45', '21.4%', '37', '3', '8', '2', '20', '0', '4', …]». Οι βαθμοί (3 8 2 20 0 4, σύνολο 37) συμφωνούν, η θέση όχι. editions/1992: «64 Countries».

## 19 — Λείπει η κατάταξη 2009
OLD:
```
Ranking: /104
```
NEW:
```
Ranking: 41/104
```
Evidence: imo-official team/country/HEL: «['2009', '41', '61.5%', '86', '36', '26', '0', '17', '7', '0', '', '', '3', '3', …]». editions/2009: «104 Countries».

## 19 — Λάθος αριθμός χωρών 2007
OLD:
```
Ranking: 33/94
```
NEW:
```
Ranking: 33/93
```
Evidence: https://www.imo-official.org/editions/2007/: «93 Countries». Η θέση 33 είναι σωστή (team/country/HEL: «'2007', '33'»).

## 19 — Λάθος αριθμός χωρών 2010
OLD:
```
Ranking: 37/96
```
NEW:
```
Ranking: 37/95
```
Evidence: https://www.imo-official.org/editions/2010/: «95 Countries». Η θέση 37 είναι σωστή (team/country/HEL: «'2010', '37'»).

## 19 — 1986: ο 6ος αγνώστου ονόματος έχει τα Π4/Π5 ανάποδα
OLD:
```
&nbsp;6&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;0&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;0&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;0&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;6&nbsp;</td>
```
NEW:
```
&nbsp;6&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;0&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;0&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;6&nbsp;</td><td align="center" style="font-size: 14px; padding: 5px;">&nbsp;0&nbsp;</td>
```
Evidence: imo-official https://www.imo-official.org/results/individual/country/HEL/, 1986: «['1986', '*', '133', '37.1%', '', '12', '6', '0', '0', '6', '0', '0']», δηλαδή 6 στο Π4 και 0 στο Π5. Η ανάρτηση έχει 6 0 0 0 6 0. Οι άλλοι πέντε της ομάδας του 1986 συμφωνούν με τον επίσημο πίνακα (σκριπτ mo11AB_cmp19.py).

## 19 — 1986: σύνολα Π4/Π5 της ομάδας
OLD:
```
<b>12</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>19</b></td>
```
NEW:
```
<b>18</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>13</b></td>
```
Evidence: imo-official team/country/HEL: «['1986', '26', '32.4%', '63', '25', '7', '0', '18', '13', '0', …]». Συνέπεια της προηγούμενης διόρθωσης (Π4 = 2+7+6+3+0+0 = 18, Π5 = 5+4+0+3+1+0 = 13).

## 19 — 2009: λείπει η γραμμή «Total»
OLD:
```
<b>9</b></td><td style="font-size: 14px; padding: 5px;">H. mention</td></tr>
<tr><td colspan="11" style="font-size: 14px; padding: 5px;"><br />
</td></tr>
<tr><td colspan="11" style="font-size: 14px; padding: 5px;"><a href="http://www.imomath.com/index.php?mod=20&amp;godzarez=10"
```
NEW:
```
<b>9</b></td><td style="font-size: 14px; padding: 5px;">H. mention</td></tr>
<tr><td style="font-size: 14px; padding: 5px;"><b>Total:</b></td><td style="font-size: 14px; padding: 5px;"><b>6 members</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>36</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>26</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>&nbsp;0&nbsp;</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>17</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>&nbsp;7&nbsp;</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>&nbsp;0&nbsp;</b></td><td align="center" style="font-size: 14px; padding: 5px;"><b>86</b></td><td style="font-size: 14px; padding: 5px;"><b>G:0, S:0, B:3</b></td></tr>
<tr><td colspan="11" style="font-size: 14px; padding: 5px;"><br />
</td></tr>
<tr><td colspan="11" style="font-size: 14px; padding: 5px;"><a href="http://www.imomath.com/index.php?mod=20&amp;godzarez=10"
```
Evidence: Όλες οι άλλες χρονιές έχουν γραμμή «Total». imo-official team/country/HEL 2009: Π1–Π6 = 36 26 0 17 7 0, σύνολο 86, G 0, S 0, B 3. Οι έξι ατομικές γραμμές του 2009 στην ανάρτηση αθροίζουν ακριβώς σε αυτά (7+4+7+7+4+7 = 36, 1+7+3+7+7+1 = 26, 0, 1+5+6+5+0+0 = 17, 1+1+0+4+0+1 = 7, 0), και έχουν 3 «Bronze Medal». Η μορφή HTML είναι ίδια με τις άλλες γραμμές Total. Εφαρμόζεται ΠΡΙΝ από την αντικατάσταση των συνδέσμων (LINKS 19).

## 20 — Νεκρή εικόνα newsbeast μέσω http (αφαίρεση)
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="http://www.newsbeast.gr/files/temp/2114117073449D77544EAFF341B5A169.jpg" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" alt="Στο Μαξίμου οι αριστούχοι της 53ης Μαθηματικής Ολυμπιάδας" border="0" src="http://www.newsbeast.gr/files/temp/2114117073449D77544EAFF341B5A169.jpg" /></a></div>
```
NEW:
```

```
Evidence: curl -L -A "eisatopon-image-research/1.0" → 403 text/html (https://www.newsbeast.gr/files/temp/2114117073449D77544EAFF341B5A169.jpg). Είναι εικόνα μέσω http από ξένο site (/files/temp/). Η ίδια φωτογραφία της συνάντησης υπάρχει ήδη στο blogger (Ston-prwthupourgo-…jpg, 400×266, εικόνα mo11i/20_00.jpg), οπότε η δεύτερη εικόνα δεν χρειάζεται.

## 20 — Λάθος θέση στην παγκόσμια κατάταξη (25η → 26η)
OLD:
```
κατατάσσοντας τη χώρα μας δεύτερη σε επίπεδο χωρών Ευρωζώνης και 25η σε παγκόσμιο επίπεδο»
```
NEW:
```
κατατάσσοντας τη χώρα μας δεύτερη σε επίπεδο χωρών Ευρωζώνης και 25η σε παγκόσμιο επίπεδο» [σημ.: σύμφωνα με την επίσημη κατάταξη της IMO η Ελλάδα ήταν 26η, με 107 βαθμούς, ανάμεσα σε 100 χώρες]
```
Evidence: https://www.imo-official.org/results/team/year/2012/: «Croatia ['25', '110'] … Greece ['26', '107'] … Australia ['27', '106']». https://www.imo-official.org/editions/2012/: «100 Countries 547 Contestants». Τα μετάλλια (1 G, 1 S, 3 B, 1 HM) συμφωνούν. Το «δεύτερη στην Ευρωζώνη» είναι σωστό: μόνο η Ολλανδία (22η, 115) ήταν πιο ψηλά από τις χώρες του ευρώ του 2012. Επειδή είναι αυτούσια δήλωση του προέδρου της ΕΜΕ, δεν αλλάζουμε τα λόγια του· προσθέτουμε μόνο σημείωση της σύνταξης. Το «πάνω από 100 χώρες» της ίδιας δήλωσης είναι επίσης ανακριβές (ακριβώς 100).

## 21 — Λατινικό T στο «Τους»
OLD:
```
>Tους Έλληνες
```
NEW:
```
>Τους Έλληνες
```
Evidence: Έλεγχος με python: το πρώτο γράμμα είναι λατινικό T (U+0054).

## 21 — Λατινικό o στο «ο πρωθυπουργός»
OLD:
```
13:00μ.μ, o πρωθυπουργός
```
NEW:
```
13:00 μ.μ., ο πρωθυπουργός
```
Evidence: Έλεγχος με python: το «o» είναι λατινικό (U+006F). Λείπει επίσης το κενό και η τελεία στο «μ.μ.».

## 21 — Ελληνικά γράμματα στο «IMO»
OLD:
```
στην ΙΜΟ 2012, που
```
NEW:
```
στην IMO 2012, που
```
Evidence: Έλεγχος με python: τα Ι, Μ, Ο είναι ελληνικά (U+0399, U+039C, U+039F). Το ακρωνύμιο είναι λατινικό.

## 22 — Εικόνα μέσω http (1)
OLD:
```
src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Εύρεση πολυωνύμου - 3"/>
```
NEW:
```
src="https://mathcs.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Εύρεση πολυωνύμου - 3"/>
```
Evidence: curl -L http://www.clarku.edu/~djoyce/trig/bar.gif → ανακατεύθυνση σε https://mathcs.clarku.edu/~djoyce/trig/bar.gif (200 image/gif).

## 22 — Εικόνα μέσω http (2)
OLD:
```
src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Εύρεση πολυωνύμου - 3 - Εικόνα 2"/>
```
NEW:
```
src="https://mathcs.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Εύρεση πολυωνύμου - 3 - Εικόνα 2"/>
```
Evidence: Όπως πάνω.

## 23 — Εικόνα μέσω http (1)
OLD:
```
src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Κανονικό $72$-γωνο"/>
```
NEW:
```
src="https://mathcs.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Κανονικό $72$-γωνο"/>
```
Evidence: Όπως στο #22.

## 23 — Εικόνα μέσω http (2)
OLD:
```
src="http://www.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Κανονικό $72$-γωνο - Εικόνα 2"/>
```
NEW:
```
src="https://mathcs.clarku.edu/~djoyce/trig/bar.gif" alt="▪ Κανονικό $72$-γωνο - Εικόνα 2"/>
```
Evidence: Όπως στο #22.

## 23 — Ελληνικά Α, Ο μέσα στα μαθηματικά
OLD:
```
$Α_1Α_2Α_3…..Α_{72}$ με κέντρο $Ο$.
```
NEW:
```
$A_1A_2A_3\ldots A_{72}$ με κέντρο $O$.
```
Evidence: Έλεγχος με python: τα Α και Ο είναι ελληνικά (U+0391, U+039F)· τα σημεία σε LaTeX γράφονται με λατινικά. Το «…..» γίνεται \ldots.

## 23 — Ελληνικά Α, Ο στις γωνίες
OLD:
```
$\angle{Α_{45}ΟΑ_{46}}$ και $\angle{Α_{44}Α_{45}Α_{46}}$.
```
NEW:
```
$\angle{A_{45}OA_{46}}$ και $\angle{A_{44}A_{45}A_{46}}$.
```
Evidence: Όπως πάνω. (Έλεγχος, mo11AB_math.py: εξωτερική = κεντρική = 5°, εσωτερική 175°, διαγώνιες 72·69/2 = 2484· η ανάρτηση δεν δίνει απαντήσεις.)

## 23 — Ερωτηματικό
OLD:
```
έχει το κανονικό $72$-γωνο.<br />
```
NEW:
```
έχει το κανονικό $72$-γωνο;<br />
```
Evidence: Το (β) είναι ερώτηση («Πόσες διαγώνιες ...»).

## 24 — Λατινικά K, A στο «ΚΑΡΟΛΟΣ»
OLD:
```
KAΡΟΛΟΣ ΠΑΠΟΥΛΙΑΣ
```
NEW:
```
ΚΑΡΟΛΟΣ ΠΑΠΟΥΛΙΑΣ
```
Evidence: Έλεγχος με python: τα K και A είναι λατινικά (U+004B, U+0041).

## 24 — Ελληνικά γράμματα στο «IMO»
OLD:
```
(ΙΜΟ 2012)
```
NEW:
```
(IMO 2012)
```
Evidence: Έλεγχος με python: τα Ι, Μ, Ο είναι ελληνικά (U+0399, U+039C, U+039F).

## LINKS 15 — bamo.org: νέο αρχείο (31 σύνδεσμοι, όλοι 404 στην παλιά μορφή)
The site moved to a Jekyll site. The archive pages are https://www.bamo.org/archives/problems_and_solutions (200) and https://www.bamo.org/archives/winners (200). Every new URL below was taken from those pages and checked with curl (200; the PDFs return application/pdf). Spot-check of page 1 with pdftotext: 2012 «14th Bay Area Mathematical Olympiad BAMO Exam February 28, 2012», 2011 «13th … February 22, 2011», 2010 «12th … February 23, 2010», 2006 «8th … February 28, 2006», 2002 «4th Bay Area Mathematical Olympiad February 26, 2002», 1999 «1st Bay Area Mathematical Olympiad February 23, 1999». The winners page for 2011 shows «2011 Prize Winners BAMO 8 …».
The new archive has no separate BAMO-8 / BAMO-12 / BAMO-T exam files and no «Median Scores» pages. I tried the same file names under /archives/examfiles/ and /archives/medianScores/ (404). For those anchors, UNLINK: remove `<a …>` and `</a>` and keep the text. Replace each `href` exactly as listed (old href → new):
```
http://www.bamo.org/attachments/bamo2012examsol.pdf	[2012 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2012examsol.pdf
http://www.bamo.org/attachments/bamo2012-8.pdf	[2012 - BAMO-8 Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2012-12.pdf	[2012 - BAMO-12 Exam (PDF)]	UNLINK
http://www.bamo.org/pastWinners/2012PrizeWinners	[2012 Individual and Team Prize Winners]	https://www.bamo.org/archives/winners/2012PrizeWinners/
http://www.bamo.org/medianScores/2012MedianScores	[2012 Median Scores]	UNLINK
http://www.bamo.org/attachments/bamo2011examsol.pdf	[2011 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2011examsol.pdf
http://www.bamo.org/attachments/bamo2011-8.pdf	[2011 - BAMO-8 Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2011-12.pdf	[2011 - BAMO-12 Exam (PDF)]	UNLINK
http://www.bamo.org/pastWinners/2011PrizeWinners	[2011 Individual and Team Prize Winners]	https://www.bamo.org/archives/winners/2011PrizeWinners/
http://www.bamo.org/attachments/bamoT%202011%20v0.pdf	[2011 - BAMO-T Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2010examsol.pdf	[2010 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2010examsol.pdf
http://www.bamo.org/attachments/bamo2010-8.pdf	[2010 - BAMO-8 Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2010-12.pdf	[2010 - BAMO-12 Exam (PDF)]	UNLINK
http://www.bamo.org/pastWinners/2010PrizeWinners	[2010 Individual and Team Prize Winners]	https://www.bamo.org/archives/winners/2010PrizeWinners/
http://www.bamo.org/attachments/bamoT%202010%20v1.pdf	[2010 - BAMO-T Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2009examsol.pdf	[2009 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2009examsol.pdf
http://www.bamo.org/attachments/bamo2009-8.pdf	[2009 - BAMO-8 Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2009-12.pdf	[2009 - BAMO-12 Exam (PDF)]	UNLINK
http://www.bamo.org/pastWinners/2009PrizeWinners	[2009 Individual and Team Prize Winners]	https://www.bamo.org/archives/winners/2009PrizeWinners/
http://www.bamo.org/attachments/bamo2008examsol.pdf	[2008 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2008examsol.pdf
http://www.bamo.org/attachments/bamo2008-8.pdf	[2008 - BAMO-8 Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2008-12.pdf	[2008 - BAMO-12 Exam (PDF)]	UNLINK
http://www.bamo.org/attachments/bamo2007examsol.pdf	[2007 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2007examsol.pdf
http://www.bamo.org/attachments/bamo2006examsol.pdf	[2006 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2006examsol.pdf
http://www.bamo.org/attachments/bamo2005examsol.pdf	[2005 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2005examsol.pdf
http://www.bamo.org/attachments/bamo2004examsol.pdf	[2004 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2004examsol.pdf
http://www.bamo.org/attachments/bamo2003examsol.pdf	[2003 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2003examsol.pdf
http://www.bamo.org/attachments/bamo2002examsol.pdf	[2002 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2002problems-and-solns.pdf
http://www.bamo.org/attachments/bamo2001examsol.pdf	[2001 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2001examsol.pdf
http://www.bamo.org/attachments/bamo2000examsol.pdf	[2000 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo2000examsol.pdf
http://www.bamo.org/attachments/bamo1999examsol.pdf	[1999 - Problems and Solutions (PDF)]	https://www.bamo.org/archives/examfiles/bamo99draft.pdf
```

## LINKS 19 — 184 νεκροί σύνδεσμοι imomath → imo-official
All `http://www.imomath.com/index.php?mod=20&…` links return 404 (also with https, without www). The new `https://imomath.com/index.cgi?…` gives a JavaScript proof-of-work «Verifying your browser» page for every URL, even the home page, so its content can't be checked by a script. I did not try to get past it. I repoint the links to the official IMO site instead:
- **Year links** (34×): `http://www.imomath.com/index.php?mod=20&amp;godzarez=YY` → `https://www.imo-official.org/results/team/year/YYYY/country/HEL/`. All 34 checked: curl 200, <title> «Greece – IMO YYYY» for each year 1975…2012.
- **Contestant links** (149 distinct): `…&amp;imetakm=<name>` → `https://www.imo-official.org/results/contestant/<id>/`. The id is the one the official table https://www.imo-official.org/results/individual/country/HEL/ itself links for the same person in the same year. Matching was done by year and surname (script mo11AB_map19.py), with two manual fixes checked against the scores: 1990 «Ekaterini Terzoudhi» → Aikaterini Terzoudi 2680 (scores 1 1 1 0 2 0 equal), and 2004 «Thofanis Papamichalis» → Theofanis Papamichalis 7992. The contestant pages are rendered by JavaScript, so curl can't show the name; the ids come from the official site's own links.
- **«?» links** (`imetakm=,?`, 12 anchors for 1981/1986, players without names): UNLINK, keep «?».
Full map (old href exactly as in the HTML → new):
```
http://www.imomath.com/index.php?mod=20&amp;godzarez=00	https://www.imo-official.org/results/team/year/2000/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=01	https://www.imo-official.org/results/team/year/2001/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=02	https://www.imo-official.org/results/team/year/2002/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=03	https://www.imo-official.org/results/team/year/2003/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=04	https://www.imo-official.org/results/team/year/2004/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=05	https://www.imo-official.org/results/team/year/2005/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=06	https://www.imo-official.org/results/team/year/2006/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=07	https://www.imo-official.org/results/team/year/2007/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=08	https://www.imo-official.org/results/team/year/2008/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=09	https://www.imo-official.org/results/team/year/2009/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=10	https://www.imo-official.org/results/team/year/2010/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=11	https://www.imo-official.org/results/team/year/2011/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=12	https://www.imo-official.org/results/team/year/2012/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=75	https://www.imo-official.org/results/team/year/1975/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=76	https://www.imo-official.org/results/team/year/1976/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=79	https://www.imo-official.org/results/team/year/1979/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=81	https://www.imo-official.org/results/team/year/1981/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=82	https://www.imo-official.org/results/team/year/1982/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=83	https://www.imo-official.org/results/team/year/1983/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=84	https://www.imo-official.org/results/team/year/1984/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=85	https://www.imo-official.org/results/team/year/1985/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=86	https://www.imo-official.org/results/team/year/1986/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=87	https://www.imo-official.org/results/team/year/1987/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=88	https://www.imo-official.org/results/team/year/1988/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=89	https://www.imo-official.org/results/team/year/1989/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=90	https://www.imo-official.org/results/team/year/1990/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=91	https://www.imo-official.org/results/team/year/1991/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=92	https://www.imo-official.org/results/team/year/1992/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=94	https://www.imo-official.org/results/team/year/1994/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=95	https://www.imo-official.org/results/team/year/1995/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=96	https://www.imo-official.org/results/team/year/1996/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=97	https://www.imo-official.org/results/team/year/1997/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=98	https://www.imo-official.org/results/team/year/1998/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;godzarez=99	https://www.imo-official.org/results/team/year/1999/country/HEL/
http://www.imomath.com/index.php?mod=20&amp;imetakm=,?	(UNLINK: keep the text «?» only)
http://www.imomath.com/index.php?mod=20&amp;imetakm=A.%20Melas	https://www.imo-official.org/results/contestant/11888/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Adamaras,%20Christos	https://www.imo-official.org/results/contestant/2555/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Aivazidis,%20Stefanos	https://www.imo-official.org/results/contestant/6672/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Alexandros%20Mousatov	https://www.imo-official.org/results/contestant/21034/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Alkistis%20Mavroeidi	https://www.imo-official.org/results/contestant/15549/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Anagnostou,%20Efthimios	https://www.imo-official.org/results/contestant/1466/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Anapolitanos,%20Ioannis	https://www.imo-official.org/results/contestant/6155/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Anastasios%20Stamatis	https://www.imo-official.org/results/contestant/12604/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Anastasios%20Vafeidis	https://www.imo-official.org/results/contestant/15551/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Andreas%20Boudouvis	https://www.imo-official.org/results/contestant/12600/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Andreas%20Oikonomou	https://www.imo-official.org/results/contestant/892/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Antonakopoulos,%20Spyridon	https://www.imo-official.org/results/contestant/4854/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Antonakoudis,%20Stergios	https://www.imo-official.org/results/contestant/7934/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Aretakis,%20Stefanos	https://www.imo-official.org/results/contestant/7125/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Argiriou,%20Andreas	https://www.imo-official.org/results/contestant/2539/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Athanasiadis,%20Christos	https://www.imo-official.org/results/contestant/1656/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Athanasios%20Tsareas	https://www.imo-official.org/results/contestant/19496/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Athinagoras%20Stylianos%20Skiadopoulos	https://www.imo-official.org/results/contestant/21255/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Bartzis,%20Konstantinos	https://www.imo-official.org/results/contestant/3286/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Bourni,%20Theodora	https://www.imo-official.org/results/contestant/4983/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Bregiannis,%20Petros	https://www.imo-official.org/results/contestant/4163/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ch.%20Vazouras	https://www.imo-official.org/results/contestant/11891/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Constantinos%20Ziamas	https://www.imo-official.org/results/contestant/11542/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dandalis,%20Iyannis	https://www.imo-official.org/results/contestant/10566/
http://www.imomath.com/index.php?mod=20&amp;imetakm=David%20Moisis	https://www.imo-official.org/results/contestant/12607/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimakos,%20Michail	https://www.imo-official.org/results/contestant/6266/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimitrios%20Goynopoulos	https://www.imo-official.org/results/contestant/12306/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimitrios%20Kodokostas	https://www.imo-official.org/results/contestant/11541/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimitrios%20Koutsibelas	https://www.imo-official.org/results/contestant/12601/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimitrios%20Papadimitriou	https://www.imo-official.org/results/contestant/15550/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimitrios%20Tabakis	https://www.imo-official.org/results/contestant/12603/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimopoulos,%20Dimitrios	https://www.imo-official.org/results/contestant/2639/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Dimou,%20Anastasios	https://www.imo-official.org/results/contestant/6563/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Drosos%20Kourounis	https://www.imo-official.org/results/contestant/4162/
http://www.imomath.com/index.php?mod=20&amp;imetakm=E.%20Panigirakis	https://www.imo-official.org/results/contestant/11889/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Economou,%20Antonios	https://www.imo-official.org/results/contestant/1745/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Efstratios%20Rappos	https://www.imo-official.org/results/contestant/893/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Efthimiou,%20Kostantin	https://www.imo-official.org/results/contestant/1503/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Eleftherios%20Tsiokos	https://www.imo-official.org/results/contestant/8469/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Eleni%20Stavropoulou	https://www.imo-official.org/results/contestant/9191/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Evangelos%20Kobotis	https://www.imo-official.org/results/contestant/11540/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Evangelos%20Taratoris	https://www.imo-official.org/results/contestant/18877/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Evgeniou,%20Theodoros	https://www.imo-official.org/results/contestant/2599/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Fotios%20Logothetis	https://www.imo-official.org/results/contestant/18874/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Fotis%20Logothetis	https://www.imo-official.org/results/contestant/18874/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Fragkiskos%20Koufogiannis	https://www.imo-official.org/results/contestant/8651/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Galanis,%20Andreas	https://www.imo-official.org/results/contestant/7076/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Garoufalidis,%20Stavros	https://www.imo-official.org/results/contestant/1422/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Georgios%20Doumas	https://www.imo-official.org/results/contestant/12605/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Georgios%20Kalantzis	https://www.imo-official.org/results/contestant/21027/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Georgios%20Solidakis	https://www.imo-official.org/results/contestant/895/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Georgios%20Takos	https://www.imo-official.org/results/contestant/4118/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Georgios%20Vlachos	https://www.imo-official.org/results/contestant/19497/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Haloulos,%20Georgios	https://www.imo-official.org/results/contestant/5847/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Haralambos%20Tamvakis	https://www.imo-official.org/results/contestant/10973/
http://www.imomath.com/index.php?mod=20&amp;imetakm=I.%20Korinthios	https://www.imo-official.org/results/contestant/11887/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Iakovos%20Mavroidis	https://www.imo-official.org/results/contestant/4028/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ikonomou,%20Antonios	https://www.imo-official.org/results/contestant/1745/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ilias%20Giechaskiel	https://www.imo-official.org/results/contestant/17867/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ilias%20Zadik	https://www.imo-official.org/results/contestant/18909/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ioannis%20Ivrissimtzis	https://www.imo-official.org/results/contestant/11538/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ioannis%20Mavroidis	https://www.imo-official.org/results/contestant/891/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ioannis%20Panageas	https://www.imo-official.org/results/contestant/8675/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ioannis%20Sinodinos	https://www.imo-official.org/results/contestant/12307/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Ippokratis%20Polisopoulos	https://www.imo-official.org/results/contestant/12606/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Isaak%20Maradidis	https://www.imo-official.org/results/contestant/12304/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Karelas,%20Alexandros	https://www.imo-official.org/results/contestant/2821/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Karydis,%20Ioannis	https://www.imo-official.org/results/contestant/3345/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Koimas,%20Anastasios	https://www.imo-official.org/results/contestant/4982/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Komontakis,%20Nikolaos	https://www.imo-official.org/results/contestant/2868/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Konstantinos%20Brazitikos	https://www.imo-official.org/results/contestant/19388/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Konstantinos%20Psychas	https://www.imo-official.org/results/contestant/8985/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Konstantinos%20Tsinas	https://www.imo-official.org/results/contestant/21257/
http://www.imomath.com/index.php?mod=20&amp;imetakm=L.%20Polymenakos	https://www.imo-official.org/results/contestant/11890/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Langouretou,%20Athanasia	https://www.imo-official.org/results/contestant/2943/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Malikiosis,%20Romanos-Diogenis	https://www.imo-official.org/results/contestant/5153/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Marios%20Papamichalis	https://www.imo-official.org/results/contestant/7947/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Matsoukas,%20Theofanis	https://www.imo-official.org/results/contestant/5244/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Mavroidis,%20Ioannis	https://www.imo-official.org/results/contestant/891/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Metsovitis,%20Efstathios	https://www.imo-official.org/results/contestant/6597/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Michail%20Savvas	https://www.imo-official.org/results/contestant/15552/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Michalakis,%20Spyridon	https://www.imo-official.org/results/contestant/4892/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Mihai,%20Georgios	https://www.imo-official.org/results/contestant/1737/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Mouroukos,%20Evaggelos	https://www.imo-official.org/results/contestant/1726/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Mouroukos,%20Evangelos	https://www.imo-official.org/results/contestant/1726/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Athanasiou	https://www.imo-official.org/results/contestant/21022/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Bountas	https://www.imo-official.org/results/contestant/9267/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Kapouleas	https://www.imo-official.org/results/contestant/12602/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Michalakis	https://www.imo-official.org/results/contestant/4305/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Panagiotakos	https://www.imo-official.org/results/contestant/17869/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Rapanos	https://www.imo-official.org/results/contestant/9129/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Romanidis	https://www.imo-official.org/results/contestant/9086/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaos%20Zygouras	https://www.imo-official.org/results/contestant/896/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Nikolaou,%20Emmanouil	https://www.imo-official.org/results/contestant/6286/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Oikononou,%20Athina	https://www.imo-official.org/results/contestant/5898/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Pagonakis,%20Minas	https://www.imo-official.org/results/contestant/7902/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Palios,%20Leonidas	https://www.imo-official.org/results/contestant/10546/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Panagiotidis,%20Athinodoros	https://www.imo-official.org/results/contestant/5448/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Panagiotis%20Dimakis	https://www.imo-official.org/results/contestant/21252/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Panagiotis%20Lolas	https://www.imo-official.org/results/contestant/21028/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Panagopoulos,%20Georges	https://www.imo-official.org/results/contestant/1423/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papadopoulos,%20Evangelos	https://www.imo-official.org/results/contestant/3344/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papaioannou,%20Athanasios	https://www.imo-official.org/results/contestant/7283/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papalabros,%20Michail-Romanos	https://www.imo-official.org/results/contestant/6673/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papalambros,%20Michail-Romanos	https://www.imo-official.org/results/contestant/6673/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papalampros,%20Michael-Romanos	https://www.imo-official.org/results/contestant/6673/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papamichalis,%20Marios	https://www.imo-official.org/results/contestant/7947/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papamichalis,%20Thofanis	https://www.imo-official.org/results/contestant/7992/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Papoutsi,%20Georgios	https://www.imo-official.org/results/contestant/1937/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Pappas,%20Georges	https://www.imo-official.org/results/contestant/1496/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Pappelis%20Konstantinos	https://www.imo-official.org/results/contestant/18876/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Paul%20Tzermias	https://www.imo-official.org/results/contestant/12302/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Petros%20Bregiannis	https://www.imo-official.org/results/contestant/4163/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Petros%20Breyiannis	https://www.imo-official.org/results/contestant/4163/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Porfyriadis,%20Achileas	https://www.imo-official.org/results/contestant/8120/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Poulopoulos,%20Dimitrios	https://www.imo-official.org/results/contestant/6551/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Rallis%20Karamichalis	https://www.imo-official.org/results/contestant/9034/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Raptis,%20Georgios	https://www.imo-official.org/results/contestant/6306/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Rassias,%20Michail	https://www.imo-official.org/results/contestant/7435/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Rokas,%20Konstantinos	https://www.imo-official.org/results/contestant/4905/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Romanos-Diogenis%20Malikiosis	https://www.imo-official.org/results/contestant/4377/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Routis,%20Evaggelos	https://www.imo-official.org/results/contestant/7664/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Silouanos%20Brazitikos	https://www.imo-official.org/results/contestant/15548/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Smyrnakis,%20Stelios	https://www.imo-official.org/results/contestant/10581/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Spyridon%20Alexakis	https://www.imo-official.org/results/contestant/4359/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Spyridon%20Kakaroumpas	https://www.imo-official.org/results/contestant/21025/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stamoulis,%20Georgios	https://www.imo-official.org/results/contestant/10562/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stathopoulos,%20Dimitrios	https://www.imo-official.org/results/contestant/1756/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Statopoulos,%20Dimitrios	https://www.imo-official.org/results/contestant/1756/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stavropoulo,%20Konstantinos	https://www.imo-official.org/results/contestant/6219/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stavropoulos,%20Konstantinos	https://www.imo-official.org/results/contestant/6219/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stavropoulos,%20Menelaos	https://www.imo-official.org/results/contestant/5899/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stavropoulos,%20Menelaos%20Constantinos	https://www.imo-official.org/results/contestant/5899/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Stavros%20Routzounis	https://www.imo-official.org/results/contestant/4378/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Symeonidis,%20Prodromos	https://www.imo-official.org/results/contestant/1755/
http://www.imomath.com/index.php?mod=20&amp;imetakm=T.%20Apostolatos	https://www.imo-official.org/results/contestant/11886/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Tambakis,%20Evangellos	https://www.imo-official.org/results/contestant/1485/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Terzoudhi,%20Ekaterini	https://www.imo-official.org/results/contestant/2680/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Terzoudi,%20Aikaterini	https://www.imo-official.org/results/contestant/2680/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Theodoros%20Sangvinatsos	https://www.imo-official.org/results/contestant/894/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Theodosios%20Douvropoulos	https://www.imo-official.org/results/contestant/8468/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Theofanis%20Papamichalis	https://www.imo-official.org/results/contestant/7992/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Tilemahos%20Stamkopoulos	https://www.imo-official.org/results/contestant/10974/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Varsou,%20Ekaterini	https://www.imo-official.org/results/contestant/2679/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Vasilios%20Missoulis	https://www.imo-official.org/results/contestant/12303/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Vetsikas,%20Ioannis	https://www.imo-official.org/results/contestant/3320/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Vlamos%20Panagiotos	https://www.imo-official.org/results/contestant/11539/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Zacharias%20Tsampasidis	https://www.imo-official.org/results/contestant/19495/
http://www.imomath.com/index.php?mod=20&amp;imetakm=Zaharias%20Bobolakis	https://www.imo-official.org/results/contestant/12305/
```

## DEAD 0
The only content is the PDF of the lecture, at https://dl.dropbox.com/u/77659381/…/Βαρβάκειο_Silouanos.pdf → 404 (old Dropbox public folder, closed). WebSearch «"Υποδειγματικές λύσεις" Μπραζιτίκος Βαρβάκειο pdf» found no other copy. What the post says is correct: Silouanos Brazitikos won Bronze at IMO 2008 = 49th IMO. imo-official HEL: «['2008', 'Silouanos Brazitikos', '199', '63%', 'B', '17', …]».

## DEAD 13
All 125 links to `cut-the-knot.org/wiki-math/index.php?n=MathematicalOlympiads.…` return 404 (http and https; some first gave a 200 «One moment, please...» rate-limit page and gave 404 again after a pause). Even https://www.cut-the-knot.org/wiki-math/ is 404. The live home page and changes2010.shtml still link to wiki-math/… URLs, which are also 404. So the wiki was removed and there is no new URL pattern. WebSearch on cut-the-knot.org for several of the problems (Austrian MO 2005, Putnam 2009 A1, Belarus 2000) found only standalone articles under other names, with no 1:1 mapping. The 126th link, http://www.cut-the-knot.org/TMIMO/index.shtml, gives 200 with an empty body (0 bytes). Web.archive.org snapshots exist (e.g. 20210424154506 for AMO2005Problem3, Wayback availability API) but return 403 from here, so they are not verified. The post is only a list of these links. (Also: the post labels the Putnam problems «69th Competition, 2009» / «70th Competition, 2010», but the 69th Putnam was held in Dec. 2008 and the 70th in Dec. 2009. This doesn't matter if the post is deleted.)

## DEAD 14
The only content is https://dl.dropbox.com/u/77659381/JBMO%20Shortlist%202010.pdf → 404. WebSearch «JBMO Shortlist 2010 pdf» finds only unofficial copies (AoPS printable collection, Scribd, mathdb), not an official PDF. There is no other JBMO SL 2010 post in the batches (grep).

## DUP 5 a55#34
KEEP 5, DELETE a55#34 (a55/6431514159506523016, «Ανισότητες - 216η», 2013-02-21). The statement and inequality are the same, character for character. #5 has the condition and the conclusion in one sentence; a55#34 splits «$ab+bc+ca=1$.» onto its own centred line. Otherwise the two are of equal quality, and #5 is the earlier one. The source year differs: #5 says Uzbekistan 2012, a55#34 says 2011 (see UNVERIFIED).

## UNVERIFIED
- #3: all 14 links are old AoPS `Forum/resources.php?c=174&cid=208&year=…` URLs. AoPS answers 403 to bots, so I can't tell whether they still resolve or redirect. WebSearch shows that the current collections live at /community/c… IDs (e.g. c191196 = 2015, c1034073 = 2019), but none was found for 1996–2009 and none could be checked. I fixed only the wrong year parameters (verifiable from the anchor text).
- #5 / a55#34: Uzbekistan 2011 or 2012? WebSearch («Uzbekistan olympiad "1+9b^2ac" …») found no source.
- #6: Lolas's gold at BMO 2012 and at the Mediterranean, and Tsinas's bronze at the Mediterranean. The UK BMO 2012 leader's report (imo-register.org.uk/2012-balkan-report.pdf) has no medal table, and a WebSearch on bmo2012.tubitak.gov.tr / ukmt did not list the Greek medallists. The IMO 2012 medals in #6 (Lolas G, Tsinas B) and #7 (Dimakis S, Skiadopoulos B) are confirmed by imo-official HEL.
- #2 (IMO Longlist 1966) and #8 (Zhautykov 2012): I found no free primary source for the exact wording. I see no sign of an error (#2 checked numerically, see above).
- #19, 1986 individual names: imo-official also lists four unnamed («*») members, so the «?» rows can't be completed.

## NOTE
- #7: the event poster is hot-linked from mathematica.gr/forum/download/file.php?id=27868, which Cloudflare blocks for visitors. It should be re-uploaded to blogger or removed.
- #17: the source line names the problem authors («V. Vajaitu, B. Enescu, Romanian TST 1988»). This is a note only; the title has no author name.
- #20 / #21 / #24: three different texts, not DUPs. #21 is the same-day announcement («θα δεχθεί σήμερα …»), #20 is the report of the meeting with the PM, and #24 is the President's telegram. #21 is stale, but it has no text in common with #20.
- #2: the «=» sits outside math, between two `$…$` (`$\frac{…}{…}$=</span>…$0$`). It renders, but it would be cleaner as one formula.
- #19: imomath data vs imo-official. For pre-1990 years the official site gives no «HM» (empty award), but the post has «H. mention» (1976, 1982, 1984, 1985, 1987); I left these as they are. Some name spellings differ from the official ones (e.g. «Antonios Economou» = official «Antonios Ikonomou», «Petros Breyiannis» = «Petros Bregiannis»); these are transliterations, not errors.

## TITLE 6: 🏅 Τρίκαλα: Βράβευση των Ολυμπιονικών μαθητών Παν. Λώλα και Κων. Τσίνα από τον Δήμο και την Ε.Μ.Ε.
(The current title is 101 characters, has «ΕΜ.Ε» and ends cut off: «Το παράρτημά της ΕΜ.Ε».)
## TITLE 7: 🏅 Αριστεία στην ελληνική εκπαίδευση: Ημερίδα στο Χαροκόπειο Πανεπιστήμιο (8/12/2012)
(The current title ends with «Πανεπιστήμιο\xa0 Π.Μ.Σ»: a truncated fragment with a no-break space.)

## IMG2TEX
(none: no problem in my group exists only as an image)

## DESC
- 0: Διάλεξη του Σιλουανού Μπραζιτίκου, χάλκινου ολυμπιονίκη της 49ης IMO, στο Βαρβάκειο Λύκειο με θέμα «Υποδειγματικές λύσεις τεσσάρων μαθηματικών προβλημάτων».
- 1: Πόσα σφαιρίδια ακτίνας 1/2 χωρούν το πολύ σε κουτί διαστάσεων 10×10×1; Ένα κλασικό πρόβλημα διαγωνισμών για πυκνή διάταξη σφαιρών.
- 2: Τριγωνομετρική εξίσωση με παράμετρο m από το IMO Longlist 1966: ένα κλάσμα με ημίτονα και συνημίτονα που πρέπει να μηδενίζεται.
- 3: Σύνδεσμοι προς τα θέματα της Τουρκικής Μαθηματικής Ολυμπιάδας Νέων (Turkey JNMO) για τα έτη 1996 έως 2009, από το artofproblemsolving.
- 4: Υπάρχει ακέραιος N ώστε (√1997 − √1996)^1998 = √N − √(N−1); Πρόβλημα από τον διμερή διαγωνισμό Ουγγαρίας–Ισραήλ του 1997.
- 5: Ανισότητα με θετικούς a, b, c και ab+bc+ca=1, με κυβικούς όρους και κάτω φράγμα (a+b+c)³/18, από την Εθνική Ολυμπιάδα του Ουζμπεκιστάν.
- 6: Ο Δήμος Τρικκαίων και το παράρτημα της Ε.Μ.Ε. Τρικάλων βράβευσαν τους ολυμπιονίκες Π. Λώλα και Κ. Τσίνα· ομιλία του Θ. Μπόλη για «παράξενα» Μαθηματικά.
- 7: Πρόγραμμα της ημερίδας του Χαροκοπείου Πανεπιστημίου (8/12/2012) για την αριστεία, με αφηγήσεις μαθητών και φοιτητών με διακρίσεις σε Ολυμπιάδες.
- 8: Αν P(Q(x)) + P(R(x)) είναι σταθερό, να αποδειχθεί ότι το P είναι σταθερό ή το Q + R είναι σταθερό. Πρόβλημα από τη Zhautykov Olympiad 2012.
- 9: Για τις πλευρές x, y, z τριγώνου να αποδειχθεί ότι |x²(y−z) + y²(z−x) + z²(x−y)| < xyz. Πρόβλημα από την Ολυμπιάδα της Ινδίας 2001.
- 10: Αν x⁵ − x³ + x = a, να αποδειχθεί ότι x⁶ ≥ 2a − 1. Μια ανισότητα πολυωνύμων από την Ολυμπιάδα της Ινδίας του 1994.
- 11: Σύνδεσμοι προς τα θέματα των διαγωνισμών επιλογής της ελληνικής ομάδας για τον φοιτητικό διαγωνισμό IMC (2010–2012), από το eclass του ΕΚΠΑ.
- 12: Να βρεθούν όλοι οι φυσικοί m που γράφονται ως 1/a₁ + 2/a₂ + … + 1378/a₁₃₇₈ με φυσικούς a_i. Πρόβλημα της Ιρανικής Ολυμπιάδας 1999.
- 13: Ευρετήριο προβλημάτων από Μαθηματικές Ολυμπιάδες πολλών χωρών και τον διαγωνισμό Putnam, με συνδέσμους προς λύσεις στο wiki του cut-the-knot.
- 14: Σύνδεσμος προς τα προτεινόμενα προβλήματα (shortlist) της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2010 σε αρχείο PDF.
- 15: Θέματα και λύσεις της Bay Area Mathematical Olympiad (BAMO) από το 1999 έως το 2012, με τα BAMO-8/12 και τους βραβευθέντες.
- 16: Για θετικούς a, b, c με abc = 1 να αποδειχθεί ότι Σ√(9+16a²) ≥ 3 + 4(a+b+c). Ανισότητα από τη Middle European Mathematical Olympiad 2012.
- 17: Αν x + y + z = 0, να αποδειχθεί ότι |cos x| + |cos y| + |cos z| ≥ 1. Τριγωνομετρική ανισότητα από το Romanian TST 1988.
- 18: Σε τρίγωνο οι εφαπτόμενες των γωνιών είναι θετικοί ακέραιοι· να βρεθούν οι γωνίες. Πρόβλημα από την 34η Ισπανική Μαθηματική Ολυμπιάδα (1998).
- 19: Αναλυτικά αποτελέσματα των ελληνικών ομάδων στις Διεθνείς Μαθηματικές Ολυμπιάδες 1975–2012: κατάταξη, βαθμοί ανά πρόβλημα και μετάλλια κάθε μαθητή.
- 20: Ο πρωθυπουργός Α. Σαμαράς υποδέχτηκε στο Μαξίμου τους ολυμπιονίκες της 53ης IMO· οι δηλώσεις του και του προέδρου της ΕΜΕ Γ. Καλογερόπουλου.
- 21: Ανακοίνωση: ο πρωθυπουργός Α. Σαμαράς δέχεται στο Μέγαρο Μαξίμου τους Έλληνες μαθητές που διακρίθηκαν στην 53η IMO της Αργεντινής.
- 22: Να βρεθούν όλα τα πολυώνυμα P με xP(y/x) + yP(x/y) = x + y για όλα τα μη μηδενικά x, y. Από τη Rioplatense Olympiad 2004.
- 23: Κανονικό 72-γωνο: εξωτερική γωνία, κεντρική γωνία, γωνία του πολυγώνου και πλήθος διαγωνίων. Θέμα της 6ης Ελληνικής Μαθηματικής Ολυμπιάδας (1989).
- 24: Το συγχαρητήριο τηλεγράφημα του Προέδρου της Δημοκρατίας Κ. Παπούλια προς την ελληνική αποστολή στην 53η Διεθνή Μαθηματική Ολυμπιάδα (Αργεντινή 2012).
