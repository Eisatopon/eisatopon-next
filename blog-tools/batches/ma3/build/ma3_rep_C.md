# ma3 group C: posts 52–77

## DUP ma3#68 6840876361889723364 ma8#30 4165964989106440550
KEEP ma8#30 (4165964989106440550), DELETE ma3#68 (6840876361889723364). Same source text (Andrew Boyd, Engines of Our Ingenuity, episode 2933): ma3#68 gives only the first two paragraphs in English, ma8#30 the whole text in Greek with three pictures. Kept post live: curl 200 https://www.eisatopon.gr/2023/11/blog-post_586.html . Nothing of ma3#68 needs to be moved.

No other duplicates start in the range 52–77. Checked and kept: ma3#70, #71, #72 (Perelman: an expository paper and two different videos, none used in another post; the other Perelman posts of the blog are articles), ma3#53–#56 (four different curves), ma3#62 (subject ranking 2024; 4927946094646246789 is the general ranking and 6124164966063715567 the year 2013), ma3#75 (7203733950043441935 and 1057445961566595041 have other links and videos), ma3#77 (other Simpsons posts have other clips).

## DEADLINK 73
2692737862446406214 — main link https://learning.sciencemuseumgroup.org.uk/related/maths-gallery/ answers with «Page not found | Science Museum Group» (curl today). The post has only a screenshot of that page and «Κάντε κλικ στην εικόνα».

## DEADLINK 74
4562495052753164977 — the student paper is at http://www.box.com/s/b6ac6d570a9fd839ea6e ; its real address https://app.box.com/s/b6ac6d570a9fd839ea6e answers 404. The post has only one slide and that link; the theorem is covered by 3537702337903020029 (live, curl 200) and 6079735887709729956.

## 52 — Map of Mathematics (video)
OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Πόσοι κλάδοι χωρούν στη λέξη «μαθηματικά» και πώς συνδέονται μεταξύ τους; Το βίντεο «The Map of Mathematics» του καναλιού Domain of Science (στα αγγλικά, δημοσιεύτηκε την 1η Φεβρουαρίου 2017) τους τοποθετεί σε έναν ενιαίο χάρτη: από τη μία πλευρά τα καθαρά μαθηματικά, από την άλλη τα εφαρμοσμένα, με τους επιμέρους κλάδους τους.</p>
<p style="text-align: justify;">Ο δημιουργός σημειώνει στην περιγραφή και λάθη που του ξέφυγαν. Δύο από αυτά: ο αριθμός \(1\) δεν είναι πρώτος, γιατί πρώτος λέγεται ένας ακέραιος μεγαλύτερος από το \(1\) που διαιρείται μόνο με το \(1\) και τον εαυτό του· και το συνημίτονο οξείας γωνίας ορθογωνίου τριγώνου είναι ο λόγος της προσκείμενης κάθετης πλευράς προς την υποτείνουσα.</p>
</article>
```
Evidence: Video page https://www.youtube.com/watch?v=OmJ-4B-mS-Y : «The entire field of mathematics summarised in a single map! This shows how pure mathematics and applied mathematics relate to each other», date «Feb 1, 2017», errata 1 «The number one is not a prime number», errata 2 «It should be cos(theta) = adjacent / hypotenuse». Channel «Domain of Science» (oembed).

## 53 — book curve
OLD:
```
alt="1 - Mathematics !"
```
NEW:
```
alt="Κόκκινο περίγραμμα ανοιχτού βιβλίου σε άξονες και από κάτω η ανίσωση που το σχεδιάζει"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το ανοιχτό βιβλίο της εικόνας είναι το σύνολο των σημείων \((x,y)\) που ικανοποιούν μία μόνο ανίσωση:</p>
<div>\[\left|\max\left(\frac{|x|}{8},\ \frac{\left|y-2\left|\sin\frac{x}{3}\right|\right|}{5}\right)-1\right|\le\frac{1}{10}\]</div>
<p><strong>Πώς λειτουργεί ο τύπος</strong></p>
<ul>
<li>Η εξίσωση \(\max\left(\frac{|x|}{8},\frac{|y|}{5}\right)=1\) δίνει το περίγραμμα ενός ορθογωνίου με πλευρές πάνω στις ευθείες \(x=\pm 8\) και \(y=\pm 5\).</li>
<li>Αν στη θέση του \(y\) μπει η διαφορά \(y-2\left|\sin\frac{x}{3}\right|\), η πάνω και η κάτω πλευρά κυματίζουν και παίρνουν το σχήμα των σελίδων. Η «ράχη» βρίσκεται στο \(x=0\), όπου το ημίτονο μηδενίζεται.</li>
<li>Το «\(\le\frac{1}{10}\)» δίνει πάχος στη γραμμή: το μέγιστο παίρνει τιμές από \(0{,}9\) ως \(1{,}1\), άρα τα πλαϊνά απλώνονται από \(|x|=7{,}2\) ως \(|x|=8{,}8\).</li>
</ul>
</article>
```
Evidence: Region recomputed on a grid (ma3C_plot.py): same shape as the picture. 0.9·8 = 7.2 and 1.1·8 = 8.8; at x = 0 the band is 4.5 ≤ |y| ≤ 5.5, as in the picture.

## 54 — lens curve
OLD:
```
alt="2 - Mathematics !"
```
NEW:
```
alt="Γαλάζιος μεγεθυντικός φακός με λουλούδι δέκα πετάλων στο κέντρο και από κάτω η ανίσωση που τον σχεδιάζει"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ο φακός και το λουλούδι προκύπτουν μαζί από μία ανίσωση της μορφής \(\frac{A}{B}\le 0\), όπου</p>
<div>\[\begin{aligned}A&=\left|(x-y)^2+m^2-10\right|-2,\\ m&=\max(x+y,\,-3{,}4)\end{aligned}\]</div>
<div>\[\begin{aligned}B&=\left|r-\frac{\sin(10\theta)}{3}-\frac12\right|-\frac14,\\ r&=\sqrt{x^2+y^2}\end{aligned}\]</div>
<p style="text-align: justify;">Το \(\theta\) είναι η πολική γωνία του σημείου, στην εικόνα γραμμένη ως \(\arctan(y,x)\).</p>
<ul>
<li><strong>Δακτύλιος.</strong> Όταν \(x+y\ge -3{,}4\), ισχύει \((x-y)^2+(x+y)^2=2r^2\). Η \(A\le 0\) γίνεται \(|2r^2-10|\le 2\), δηλαδή \(2\le r\le\sqrt6\).</li>
<li><strong>Λαβή.</strong> Όταν \(x+y\lt -3{,}4\), το μέγιστο μένει σταθερό και η \(A\le 0\) δίνει \((x-y)^2\le 0{,}44\): μια λωρίδα γύρω από την ευθεία \(y=x\).</li>
<li><strong>Λουλούδι.</strong> Η \(B=0\) είναι το διπλό περίγραμμα γύρω από την καμπύλη \(r=\frac12+\frac13\sin(10\theta)\), που έχει δέκα πέταλα. Εκεί το \(B\) γίνεται αρνητικό και το \(A\) είναι θετικό, άρα το πηλίκο είναι αρνητικό.</li>
</ul>
</article>
```
Evidence: Region recomputed on a grid (ma3C_plot.py): same lens, handle and ten petals. |2r²−10| ≤ 2 ⇔ 4 ≤ r² ≤ 6; for x+y < −3.4: |(x−y)²+11.56−10| ≤ 2 ⇔ (x−y)² ≤ 0.44; largest petal radius 1/2+1/3+1/4 = 13/12 < 2, where A > 0.

## 55 — spiral curve
OLD:
```
alt="3 - Mathematics !"
```
NEW:
```
alt="Δύο οδοντωτές σπείρες, πορτοκαλί και κιτρινοπράσινη, και από κάτω η ανίσωση της μίας"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Η ανίσωση της εικόνας σχεδιάζει την πορτοκαλί σπείρα. Με πολικές συντεταγμένες, \(r=\sqrt{x^2+y^2}\) και \(\theta\) την πολική γωνία (στην εικόνα γραμμένη ως \(\arctan(y,x)\)), γράφεται:</p>
<div>\[\cos(5\ln r+\theta)\ \ge\ \max\left(\sin(30\theta),\,0\right)\]</div>
<ul>
<li><strong>Σπείρα.</strong> Οι καμπύλες \(5\ln r+\theta=c\) είναι οι λογαριθμικές σπείρες \(r=e^{(c-\theta)/5}\). Σε κάθε πλήρη στροφή η απόσταση από το κέντρο πολλαπλασιάζεται ή διαιρείται με \(e^{2\pi/5}\approx 3{,}51\).</li>
<li><strong>Δόντια.</strong> Όπου \(\sin(30\theta)\le 0\), αρκεί το συνημίτονο να μην είναι αρνητικό. Όπου \(\sin(30\theta)\gt 0\), η συνθήκη είναι αυστηρότερη και η ταινία στενεύει. Έτσι σχηματίζονται \(30\) δόντια σε κάθε στροφή.</li>
</ul>
<p style="text-align: justify;">Η κιτρινοπράσινη σπείρα στρίβει αντίθετα: προκύπτει αν το \(+\theta\) γίνει \(-\theta\) μέσα στο συνημίτονο.</p>
</article>
```
Evidence: Grid plots of both signs (ma3C_plot.py) match the two coloured bands: at θ = 90° the «+θ» band is e^(−π/5) = 0.533 ≤ r ≤ 1 and, one turn inside, 0.152–0.285, which are the orange parts of the picture; the yellow-green band is the «−θ» one. exp(2π/5) = 3.5135856.

## 56 — spiral mosaic
OLD:
```
alt="4 - Mathematics !"
```
NEW:
```
alt="Πράσινο σπειροειδές μωσαϊκό γύρω από την αρχή των αξόνων και από κάτω η ανίσωση που το σχεδιάζει"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το πράσινο σχέδιο είναι το σύνολο των σημείων που ικανοποιούν την ανίσωση</p>
<div>\[\cos(5\ln r-\theta)\ \le\ \sin(20\theta)\]</div>
<p style="text-align: justify;">όπου \(r=\sqrt{x^2+y^2}\) και \(\theta\) η πολική γωνία, στην εικόνα γραμμένη ως \(\arctan(y,x)\).</p>
<p style="text-align: justify;"><strong>Γιατί βγαίνουν σπείρες;</strong> Στα σύνορα ισχύει ισότητα. Αφού \(\sin(20\theta)=\cos\left(\frac{\pi}{2}-20\theta\right)\), πρέπει</p>
<div>\[5\ln r-\theta=\pm\left(\frac{\pi}{2}-20\theta\right)+2k\pi\]</div>
<p style="text-align: justify;">με \(k\) ακέραιο. Άρα το \(\ln r\) είναι γραμμική συνάρτηση της γωνίας, με κλίση \(-\frac{19}{5}\) ή \(\frac{21}{5}\). Πρόκειται για δύο οικογένειες λογαριθμικών σπειρών με αντίθετη φορά, που διασταυρώνονται και σχηματίζουν τα «πλακίδια». Το σχέδιο μένει ίδιο αν μεγεθυνθεί \(e^{2\pi/5}\approx 3{,}51\) φορές, γιατί τότε το \(5\ln r\) αυξάνεται κατά \(2\pi\).</p>
</article>
```
Evidence: Grid plot (ma3C_plot.py) gives the same pattern. 5 ln r = θ ± (π/2 − 20θ) + 2kπ gives slopes (1−20)/5 = −19/5 and (1+20)/5 = 21/5; exp(2π/5) = 3.5135856.

## 57 — acrostic
OLD:
```
alt="MATHEMATICS"
```
NEW:
```
alt="Η λέξη MATHEMATICS με μία μαθηματική έννοια κάτω από κάθε γράμμα"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Στην εικόνα κάθε γράμμα της αγγλικής λέξης <em>MATHEMATICS</em> είναι το αρχικό ενός κλάδου ή μιας έννοιας των μαθηματικών:</p>
<ul>
<li><strong>M</strong> – Matrix theory: θεωρία πινάκων</li>
<li><strong>A</strong> – Algebra: άλγεβρα</li>
<li><strong>T</strong> – Trigonometry: τριγωνομετρία</li>
<li><strong>H</strong> – Hilbert space: χώρος Hilbert, χώρος με εσωτερικό γινόμενο που είναι πλήρης</li>
<li><strong>E</strong> – Ergodicity: εργοδικότητα, ιδιότητα που συνδέει χρονικούς και χωρικούς μέσους όρους</li>
<li><strong>M</strong> – Measure theory: θεωρία μέτρου</li>
<li><strong>A</strong> – Analysis: ανάλυση</li>
<li><strong>T</strong> – Topology: τοπολογία</li>
<li><strong>I</strong> – Integration: ολοκλήρωση</li>
<li><strong>C</strong> – Complex number: μιγαδικός αριθμός</li>
<li><strong>S</strong> – Set theory: θεωρία συνόλων</li>
</ul>
</article>
```
Evidence: Transcription of the picture; the initials spell MATHEMATICS (11 letters).

## 58 — magic
OLD:
```
alt="Mathematics is ..."
```
NEW:
```
alt="Κάρτα με τις λέξεις Mathematics is Geometry, Probability, Algebra, Statistics, Calculus και κόκκινα γράμματα στη μέση"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Η κάρτα γράφει «Mathematics is» («τα μαθηματικά είναι») και από κάτω πέντε κλάδους. Σε καθέναν ένα γράμμα είναι κόκκινο:</p>
<ul>
<li>Geo<strong>m</strong>etry: γεωμετρία</li>
<li>Prob<strong>a</strong>bility: πιθανότητες</li>
<li>Al<strong>g</strong>ebra: άλγεβρα</li>
<li>Stat<strong>i</strong>stics: στατιστική</li>
<li>Cal<strong>c</strong>ulus: απειροστικός λογισμός</li>
</ul>
<p style="text-align: justify;">Τα κόκκινα γράμματα, διαβασμένα από πάνω προς τα κάτω, σχηματίζουν τη λέξη <strong>magic</strong>: «Mathematics is magic», δηλαδή «τα μαθηματικά είναι μαγεία».</p>
</article>
```
Evidence: Transcription of the picture; script check: the red letters spell «magic».

## 59 — Forum of Mathematics, Pi
OLD:
```
alt="📄 Forum of Mathematics, Pi – Υποβάλετε τη Μαθηματική Εργασία σας-"
```
NEW:
```
alt="Αφίσα του περιοδικού Forum of Mathematics, Pi με τη φράση Submit your article"
```
Evidence: What the picture shows.

OLD:
```
</a></div>📄 Forum of Mathematics, Pi – Πρόσκληση για Υποβολή Εργασιών
```
NEW:
```
</a></div>Forum of Mathematics, Pi: Υποβολή εργασιών
```
Evidence: Emoji removed from the heading; no separate call exists, the journal accepts papers continuously.

OLD:
```
προσκαλεί μαθηματικούς να υποβάλουν πρωτότυπες ερευνητικές εργασίες.
```
NEW:
```
δέχεται πρωτότυπες ερευνητικές εργασίες μαθηματικών.
```
Evidence: Journal page https://www.cambridge.org/core/journals/forum-of-mathematics-pi/information/author-instructions : «Strong research papers from all parts of pure mathematics and related areas are welcomed.» «We accept the following types of article: Research Article».

OLD:
```
Οι υποβολές περνούν από διαδικασία αξιολόγησης από ομοτίμους (<em>peer review</em>).
```
NEW:
```
Οι υποβολές περνούν από αξιολόγηση από ομοτίμους (<em>peer review</em>) και τα δημοσιευμένα άρθρα διαβάζονται δωρεάν. Για το κόστος δημοσίευσης υπάρχουν συμφωνίες με ιδρύματα· όσοι δεν καλύπτονται και δεν έχουν χρηματοδότηση μπορούν να ζητήσουν απαλλαγή.
```
Evidence: Same page: «All published papers are free online to readers in perpetuity.» «For authors not covered by an agreement, and without APC funding, please see this journal's open access options for instructions on how to request an APC waiver.»

OLD:
```
<a href="https://www.cambridge.org/core/journals/forum-of-mathematics-pi/information/author-instructions" rel="noopener noreferrer" style="background: rgb(107, 82, 125); border-radius: 6px; color: white; display: inline-block; margin: 5px; padding: 10px 18px; text-decoration: none;" target="_blank">
Υποβολή εργασίας
</a>
```
NEW:
```
<span style="display: block; font-size: 14px;">Η υποβολή γίνεται από την ίδια σελίδα, με την επιλογή «Submit manuscript».</span>
```
Evidence: The second button had the same address as the first. The page contains «Submit manuscript … Proceed to submission system».

## 60 — GRE
OLD:
```
alt="Mathematics GRE Forum: The GRE Subject Test in Mathematics"
```
NEW:
```
alt="Λογότυπο MathematicsGRE.com, για νυν και μελλοντικούς μεταπτυχιακούς φοιτητές μαθηματικών"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
alt="Mathematics GRE Forum: The GRE Subject Test in Mathematics - Εικόνα 2"
```
NEW:
```
alt="Σύνθεση με το γράμμα π, το σύμβολο του απείρου, μια σφαίρα και γεωμετρικά σχήματα"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Το <a href="http://www.mathematicsgre.com/">MathematicsGRE.com</a> είναι αγγλόφωνο φόρουμ για όσους κάνουν ή σχεδιάζουν μεταπτυχιακές σπουδές στα μαθηματικά. Το όνομά του προέρχεται από το GRE Subject Test in Mathematics, εξέταση του οργανισμού ETS που ζητούν ορισμένα μεταπτυχιακά προγράμματα, κυρίως στις ΗΠΑ.</p>
<p style="text-align: justify;">Σύμφωνα με την <a href="https://www.ets.org/gre/test-takers/subject-tests/about/content-structure.html">ETS</a> (στοιχεία Δεκεμβρίου 2026), η εξέταση έχει περίπου 66 ερωτήσεις πολλαπλής επιλογής, γίνεται σε υπολογιστή και διαρκεί 2 ώρες και 50 λεπτά. Η ύλη μοιράζεται κατά προσέγγιση ως εξής:</p>
<ul>
<li>50% απειροστικός λογισμός και εφαρμογές,</li>
<li>25% στοιχειώδης, γραμμική και αφηρημένη άλγεβρα και θεωρία αριθμών,</li>
<li>25% άλλα προπτυχιακά θέματα.</li>
</ul>
<p style="text-align: justify;">Στη σελίδα της ETS υπάρχει και δωρεάν τεύχος εξάσκησης με ένα πλήρες δοκιμαστικό τεστ.</p>
</div>
```
Evidence: ETS page, fetched today: «approximately 66 multiple-choice questions», «computer-delivered format», «2 hours and 50 minutes for the Mathematics Test», «Calculus: 50% Algebra: 25% Additional Topics: 25%», «See the free practice book … as well as a full-length practice test». Use: https://en.wikipedia.org/wiki/GRE_Mathematics_Test (raw): «Admissions in graduate programs … mostly in universities in the United States». Logo: «for current and prospective graduate students in mathematics».

## 61 — MSC2020
OLD:
```
alt="MSC2020-Mathematics Subject Classification System"
```
NEW:
```
alt="Οι πρώτες 24 βασικές κατηγορίες του MSC2020, από το 00 ως το 34"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">The current 2020 Mathematics Subject Classification (MSC2020) is a revision of the MSC2010 that has been used by MR and Zbl since 2010. MSC2020 is the result of a collaborative effort by the editors of MR and Zbl to update their shared classification. These editors acknowledge the many helpful suggestions from the mathematical community during the revision process over more than two years.</div>
```
NEW:
```
<p style="text-align: justify;">Όποιος διαβάζει μια μαθηματική εργασία συναντά στην πρώτη σελίδα κωδικούς όπως «53A45». Προέρχονται από το σύστημα <strong>Mathematics Subject Classification</strong>. Η έκδοση <strong>MSC2020</strong> είναι αναθεώρηση του MSC2010 και τη συνέταξαν από κοινού οι συντάκτες των βάσεων Mathematical Reviews και zbMATH, αφού δέχτηκαν προτάσεις από τη μαθηματική κοινότητα.</p>
<p style="text-align: justify;">Οι κωδικοί έχουν τρία επίπεδα. Ο διψήφιος αριθμός δίνει τον κλάδο, το γράμμα την περιοχή και τα δύο τελευταία ψηφία το ειδικό θέμα: 53 διαφορική γεωμετρία, 53A κλασική διαφορική γεωμετρία, 53A45 διανυσματική και τανυστική ανάλυση. Οι βασικοί κλάδοι είναι 63, από το 00 (γενικά θέματα) ως το 97 (μαθηματική εκπαίδευση).</p>

```
Evidence: PDF https://msc2020.org/MSC_2020.pdf : «an MSC revision produced jointly by the editorial staffs of Mathematical Reviews (MR) and Zentralblatt für Mathematik (zbMATH) in consultation with the mathematical community». Script count of the headings NN-XX in the PDF: 63, first 00, last 97. Example 53A45: https://en.wikipedia.org/wiki/Mathematics_Subject_Classification (raw): «53A45 is the classification for vector and tensor analysis». Text moved out of the separator div and translated.

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;">Με κλικ στην εικόνα ανοίγει το <a href="https://msc2020.org/MSC_2020.pdf">επίσημο PDF</a> (224 σελίδες, στα αγγλικά).</div>
```
Evidence: pdfinfo: Pages 224.

## 62 — QS 2024
OLD:
```
alt="QS World University Rankings by Subject 2024: Mathematics"
```
NEW:
```
alt="Πίνακας QS 2024 για τα Μαθηματικά: MIT, Cambridge, Stanford, Oxford με βαθμολογίες"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
<div style="text-align: left;"><a href="https://www.topuniversities.com/university-subject-rankings/mathematics?sort_by=rank&amp;order_by=asc">View full list</a></div>
```
NEW:
```
<p style="text-align: justify;">Στην κατάταξη <strong>QS World University Rankings by Subject 2024</strong> για τα Μαθηματικά, οι τέσσερις πρώτες θέσεις ήταν:</p>
<ol>
<li>Massachusetts Institute of Technology (MIT), ΗΠΑ: 96,8</li>
<li>University of Cambridge, Ηνωμένο Βασίλειο: 93,6</li>
<li>Stanford University, ΗΠΑ: 93</li>
<li>University of Oxford, Ηνωμένο Βασίλειο: 92,9</li>
</ol>
<p style="text-align: justify;">Οι αριθμοί είναι η συνολική βαθμολογία στην κλίμακα της QS. Η κατάταξη ανανεώνεται κάθε χρόνο, οπότε ο <a href="https://www.topuniversities.com/university-subject-rankings/mathematics?sort_by=rank&amp;order_by=asc">σύνδεσμος προς τον πλήρη πίνακα</a> μπορεί να δείχνει νεότερη έκδοση. Στην έκδοση του 2026 πρώτο ήταν και πάλι το MIT.</p>

```
Evidence: Transcription of the picture (96.8, 93.6, 93, 92.9). 2026: https://e.vnexpress.net/news/tech/tech-news/singapore-the-only-asian-country-with-university-in-global-top-10-for-mathematics-5058206.html and .../mit-named-world-s-best-for-mathematics-for-nine-straight-years-5064404.html (WebSearch): MIT «ranked first in the 2026 QS World University Rankings by subject for mathematics».

## 63 — stadium podcast
OLD:
```
Amid much controversy, the 2022 World Cup has begun and the action has now moved onto the football pitches inside the many newly built stadiums in Qatar. But how are these stadiums turned from architectural sketches into real buildings?&nbsp;
```
NEW:
```
Πώς γίνεται ένα στάδιο από αρχιτεκτονικό σκίτσο πραγματικό κτίριο; Με αφορμή τα γήπεδα που χτίστηκαν στο Κατάρ για το Μουντιάλ του 2022, το podcast <em>Maths on the Move</em> του περιοδικού Plus ξαναπαρουσίασε μια συνέντευξη από το αρχείο του (στα αγγλικά).
```
Evidence: Translation. The player opens in Chromium: «Maths on the Move | Stadium maths | Play». Past tense: the World Cup of 2022 is over.

OLD:
```
For this week's episode we delve back far into our archive to hear from Paul Shepherd from the University of Bath, an expert in building football stadiums such as the famous Emirates stadium in London. In this interview, first recorded back in 2007, he tells us about what kind of things are important in building a stadium, how maths is an integral part of the design process, and why his work required him to listen to Belgian techno.
```
NEW:
```
Ο Paul Shepherd από το Πανεπιστήμιο του Bath έχει ειδικευτεί στην κατασκευή ποδοσφαιρικών σταδίων, όπως το Emirates στο Λονδίνο. Στη συνέντευξη, που ηχογραφήθηκε το 2007, εξηγεί τι μετράει όταν χτίζεται ένα στάδιο, γιατί τα μαθηματικά είναι αναπόσπαστο μέρος του σχεδιασμού και γιατί η δουλειά του τον υποχρέωσε να ακούσει βελγική τέκνο.
```
Evidence: https://plus.maths.org/content/node/7127 : «Paul Shepherd who is an expert in building football stadiums such as the famous Emirates stadium in London … how maths is an integral part of the design process, and why his work required him to listen to Belgian techno. This is an excerpt of a longer podcast recorded in 2007.»

## 64 — chaos or order podcast
OLD:
```
alt="Is Mathematics Mostly Chaos or Mostly Order?"
```
NEW:
```
alt="Εξώφυλλο του podcast του Quanta με ομόκεντρους μοβ κύκλους και κουμπί Play"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
As weird as it sounds, infinity comes in many shapes and sizes. And attempting to quantify it is sort of like a dog chasing its own tail. Or like infinities chasing infinities infinite numbers of times. But some mathematicians are obsessed with the quest.
```
NEW:
```
Το άπειρο έχει πολλά μεγέθη. Στη δεκαετία του 1870 ο Georg Cantor απέδειξε ότι οι πραγματικοί αριθμοί είναι περισσότεροι από τους ακέραιους, αν και τα δύο σύνολα είναι άπειρα. Από τότε οι ειδικοί της θεωρίας συνόλων ορίζουν όλο και μεγαλύτερους άπειρους πληθάριθμους, που σχηματίζουν μια αναπάντεχα τακτοποιημένη ιεραρχία.
```
Evidence: Quanta, 20 June 2025, https://www.quantamagazine.org/is-mathematics-mostly-chaos-or-mostly-order-20250620/ : «known since the 1870s, when the German mathematician Georg Cantor proved that the set of real numbers … is larger than the set of whole numbers»; «These “large cardinals” fall into a surprisingly neat hierarchy.»

OLD:
```
<i>Click on the image.</i>
```
NEW:
```
<i>Κλικ στην εικόνα για το επεισόδιο.</i>
```
Evidence: Translation; link alive.

OLD:
```
In this episode, host Samir Patel and 𝘘𝘶𝘢𝘯𝘵𝘢 math editor Jordana Cepelewicz probe the bizarre edges of the mathematical universe, a realm *almost* impossible to put into words. This topic was covered by Greg Barber in a recent story for 𝘘𝘶𝘢𝘯𝘵𝘢 𝘔𝘢𝘨𝘢𝘻𝘪𝘯𝘦.
```
NEW:
```
Οι Juan Aguilera, Joan Bagaria και Philipp Lücke όρισαν δύο νέα είδη τέτοιων πληθαρίθμων, τους <em>exacting</em> και τους <em>ultraexacting</em>, που φαίνεται να μη χωρούν στην ιεραρχία. Αν συνδυαστούν με μικρότερους πληθάριθμους, «εκρήγνυνται» και οδηγούν σε πολύ μεγαλύτερους. Για ορισμένους αυτό είναι ένδειξη ότι στο μαθηματικό σύμπαν κυριαρχεί το χάος. Άλλοι, όπως ο Hugh Woodin, δεν πείθονται.
```
Evidence: Same article: «two novel types of infinity, which they named exacting and ultraexacting cardinals»; «add a smaller cardinal to one of the new infinities, and “they kind of blow up,” Bagaria said»; «“I don’t buy it at all,” said Hugh Woodin».

OLD:
```
Each week on 𝘛𝘩𝘦 𝘘𝘶𝘢𝘯𝘵𝘢 𝘗𝘰𝘥𝘤𝘢𝘴𝘵, 𝘘𝘶𝘢𝘯𝘵𝘢 𝘔𝘢𝘨𝘢𝘻𝘪𝘯𝘦 editor in chief Samir Patel speaks with the people behind the award-winning publication to navigate through some of the most important and mind-expanding questions in science and math.
```
NEW:
```
Στο επεισόδιο (στα αγγλικά, 28 λεπτά, 22 Ιουλίου 2025) ο αρχισυντάκτης του Quanta Magazine, Samir Patel, συζητά το θέμα με την Jordana Cepelewicz, συντάκτρια του περιοδικού για τα μαθηματικά. Το σχετικό άρθρο του Gregory Barber είναι <a href="https://www.quantamagazine.org/is-mathematics-mostly-chaos-or-mostly-order-20250620/">εδώ</a>.
```
Evidence: Apple Podcasts page: «host Samir Patel and Quanta math editor Jordana Cepelewicz», «Published July 22, 2025», «Length 28 min». The special Unicode italic letters are removed.

## 65 — Hannah Fry
OLD:
```
We're very excited that <a href="https://hannahfry.co.uk/">Hannah Fry</a> is coming to join us in Cambridge in January 2025. Fry is a brilliant mathematician, best-selling author, award winning science presenter and host of popular podcasts and television shows. She'll be Cambridge's first Professor for the Public Understanding of Mathematics.
```
NEW:
```
Η <a href="https://hannahfry.co.uk/">Hannah Fry</a>, μαθηματικός, συγγραφέας και παρουσιάστρια εκπομπών για την επιστήμη, είναι η πρώτη καθηγήτρια του Πανεπιστημίου του Cambridge για την κατανόηση των μαθηματικών από το κοινό (<em>Professor of the Public Understanding of Mathematics</em>). Πριν από την άφιξή της εκεί, που είχε προγραμματιστεί για τον Ιανουάριο του 2025, μίλησε στο podcast <em>Maths on the Move</em> του περιοδικού Plus (στα αγγλικά).
```
Evidence: https://en.wikipedia.org/wiki/Hannah_Fry (raw): «English mathematician, author and broadcaster. She is the first Professor of the Public Understanding of Mathematics at the University of Cambridge». The old text spoke of January 2025 as the future.

OLD:
```
In this episode of Maths on the Move Hannah explains how her interest in public engagement grew directly out of her work as a mathematician, talks about how she got into maths in the first place, and shares one of her favourite mathematical moments.
```
NEW:
```
Στο επεισόδιο εξηγεί πώς το ενδιαφέρον της για την επικοινωνία με το κοινό γεννήθηκε από την ίδια τη δουλειά της ως μαθηματικού, λέει πώς μπήκε στα μαθηματικά και μοιράζεται μια αγαπημένη της μαθηματική στιγμή.
```
Evidence: Translation of the episode description. The player opens in Chromium: «Maths on the Move | Hannah Fry: Mathematics for the people | Play».

## 66 — HMM
OLD:
```
στα Ελληνικά, είναι ένας στατιστικός μοντέλο
```
NEW:
```
στα ελληνικά, είναι ένα στατιστικό μοντέλο
```
Evidence: Grammar.

OLD:
```
alt="Hidden Markov Model (HMM)"
```
NEW:
```
alt="Διάγραμμα κρυφού μοντέλου Μάρκοφ: βροχή, συννεφιά, ήλιος και οι παρατηρήσεις λυπημένος ή χαρούμενος"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
βασίζονται στη θεωρία των Μοντέλων Μάρκοφ,
```
NEW:
```
βασίζονται στις αλυσίδες Μάρκοφ,
```
Evidence: https://web.stanford.edu/~jurafsky/slp3/A.pdf : «The HMM is based on augmenting the Markov chain.»

OLD:
```
Βασικά Στοιχεία ενός HMM:Καταστάσεις (States):&nbsp;</h3>
```
NEW:
```
Βασικά στοιχεία ενός HMM</h3>
```
Evidence: The name of the first list item was glued to the heading.

OLD:
```
<li>Υπάρχουν μια σειρά από καταστάσεις που το σύστημα μπορεί να βρίσκεται,
```
NEW:
```
<li>Καταστάσεις (States): Υπάρχει μια σειρά από καταστάσεις στις οποίες μπορεί να βρίσκεται το σύστημα,
```
Evidence: Same; grammar.

OLD:
```
ακολουθούν τους κανόνες των Μοντέλων Μάρκοφ, όπου
```
NEW:
```
έχουν την ιδιότητα Μάρκοφ:
```
Evidence: Same source: «all that matters is the current state».

OLD:
```
Εφαρμογές των HMM:Αναγνώριση Λόγου:&nbsp;</h3>
```
NEW:
```
Εφαρμογές των HMM</h3>
```
Evidence: The name of the first list item was glued to the heading.

OLD:
```
<li>Προσδιορισμός της ακολουθίας
```
NEW:
```
<li>Αναγνώριση Λόγου: Προσδιορισμός της ακολουθίας
```
Evidence: Same.

OLD:
```
και τον αλγόριθμο Forward-Backward
```
NEW:
```
και ο αλγόριθμος Forward-Backward
```
Evidence: Grammar (list of subjects in the nominative).

OLD:
```
</article>
```
NEW:
```
<h3>Παράδειγμα με τους αριθμούς της εικόνας</h3>
<p style="text-align: justify;">Ο καιρός (βροχή, συννεφιά, ήλιος) είναι κρυφός· βλέπουμε μόνο αν ένας φίλος μας είναι λυπημένος ή χαρούμενος. Έστω ότι σήμερα βρέχει. Αύριο ο καιρός θα είναι βροχή με πιθανότητα 0,5, συννεφιά με 0,3 και ήλιος με 0,2. Ο φίλος είναι χαρούμενος με πιθανότητα 0,1 στη βροχή, 0,4 στη συννεφιά και 0,8 στον ήλιο. Άρα</p>
<div>\[\begin{aligned}P(\text{χαρούμενος αύριο})&=0{,}5\cdot 0{,}1+0{,}3\cdot 0{,}4\\&\quad+0{,}2\cdot 0{,}8=0{,}33\end{aligned}\]</div>
<p style="text-align: justify;">και η πιθανότητα να είναι λυπημένος είναι 0,67. Αν αύριο τον δούμε λυπημένο, ποιος καιρός είναι πιθανότερος; Από τον κανόνα του Bayes:</p>
<div>\[P(\text{βροχή}\mid\text{λυπημένος})=\frac{0{,}5\cdot 0{,}9}{0{,}67}\approx 0{,}67\]</div>
<p style="text-align: justify;">Για τη συννεφιά βγαίνει περίπου 0,27 και για τον ήλιο 0,06. Έτσι, από την παρατήρηση συμπεραίνουμε κάτι για την κρυφή κατάσταση.</p>
</article>
```
Evidence: Numbers read from the picture; rows sum to 1 (0.5+0.3+0.2; 0.4+0.2+0.4; 0.3+0.7; emissions 0.9+0.1, 0.6+0.4, 0.2+0.8). Script: 0.05+0.12+0.16 = 0.33; 0.45/0.67 = 0.6716, 0.18/0.67 = 0.2687, 0.04/0.67 = 0.0597.

## 67 — Markov blanket
OLD:
```
In a Bayesian Network, the Markov Blanket of a variable is the minimal set of variables that provides all the necessary information to predict the value of that variable. Once you know the variables in a Markov Blanket, the rest of the network doesn't contribute additional predictive power.
```
NEW:
```
Σε ένα δίκτυο Bayes (μπεϋζιανό δίκτυο), <strong>κουβέρτα Μάρκοφ</strong> (<em>Markov blanket</em>) μιας μεταβλητής λέγεται ένα σύνολο μεταβλητών που περιέχει όλη τη χρήσιμη πληροφορία του δικτύου για αυτήν: όταν γνωρίζουμε τις τιμές τους, οι υπόλοιπες μεταβλητές δεν προσθέτουν τίποτα στην πρόβλεψη. Αν δεν περισσεύει καμία, η κουβέρτα λέγεται και σύνορο Μάρκοφ (<em>Markov boundary</em>). Τους δύο όρους εισήγαγε ο Judea Pearl το 1988.
```
Evidence: https://en.wikipedia.org/wiki/Markov_blanket (raw): «renders the variable conditionally independent of all other variables»; «If a Markov blanket is minimal … it is called a Markov boundary»; «coined by Judea Pearl in 1988». The old text gave the minimal set as the definition of the blanket.

OLD:
```
<div style="text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:380px;max-width:100%;" border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKLCf5RKIlI5h0HtBZrshsXTSHIhyphenhyphen0Kiob4JY_1tT_uCLXce27fVEqKHlH-J2wIDmM8AmhiJacgAF__zEY66ck30zNKhpA_Wb_q22lHCxFRbmGdkFSnOm8H71XVZvUqgAgn4m0MYkXYceTiTceHIMnBtqh_rZB4xnY9xz5W8cIOcBMW4gWKx0do6DQpK4/s1600/ssstwitter.com_1736574352579-ezgif.com-resize.gif" alt="What Are Markov Blankets?"/></div>
```
NEW:
```
<svg aria-label="Δίκτυο με επτά κόμβους. Η κουβέρτα του Χ αποτελείται από τους κόμβους Α, Β, Γ και Δ. Οι Ε και Ζ μένουν έξω." role="img" style="display: block; height: auto; margin: 16px auto; max-width: 460px; width: 100%;" viewBox="0 0 460 400" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="0" width="460" height="400" rx="12" fill="#f5f8fa"></rect>
<line x1="85.1" y1="51.8" x2="132.4" y2="64.7" stroke="#455a64" stroke-width="2.5"></line>
<polygon points="144.0,67.9 130.8,70.5 134.0,58.9" fill="#455a64"></polygon>
<line x1="185.2" y1="96.1" x2="212.2" y2="133.4" stroke="#455a64" stroke-width="2.5"></line>
<polygon points="219.2,143.1 207.3,136.9 217.0,129.9" fill="#455a64"></polygon>
<line x1="287.6" y1="67.9" x2="253.6" y2="130.7" stroke="#455a64" stroke-width="2.5"></line>
<polygon points="247.9,141.3 248.3,127.8 258.9,133.6" fill="#455a64"></polygon>
<line x1="251.8" y1="184.8" x2="294.7" y2="235.3" stroke="#455a64" stroke-width="2.5"></line>
<polygon points="302.5,244.4 290.2,239.2 299.3,231.4" fill="#455a64"></polygon>
<line x1="383.8" y1="185.3" x2="344.4" y2="234.5" stroke="#455a64" stroke-width="2.5"></line>
<polygon points="336.9,243.9 339.7,230.8 349.0,238.3" fill="#455a64"></polygon>
<line x1="320.0" y1="291.0" x2="320.0" y2="316.0" stroke="#455a64" stroke-width="2.5"></line>
<polygon points="320.0,328.0 314.0,316.0 326.0,316.0" fill="#455a64"></polygon>
<circle cx="60" cy="45" r="25" fill="#ffffff" stroke="#455a64" stroke-width="2"></circle>
<text x="60" y="53" fill="#263238" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Ε</text>
<circle cx="170" cy="75" r="25" fill="#ffcc80" stroke="#455a64" stroke-width="2"></circle>
<text x="170" y="83" fill="#263238" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Α</text>
<circle cx="300" cy="45" r="25" fill="#ffcc80" stroke="#455a64" stroke-width="2"></circle>
<text x="300" y="53" fill="#263238" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Β</text>
<circle cx="235" cy="165" r="25" fill="#1565c0" stroke="#455a64" stroke-width="2"></circle>
<text x="235" y="173" fill="#ffffff" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Χ</text>
<circle cx="400" cy="165" r="25" fill="#ffcc80" stroke="#455a64" stroke-width="2"></circle>
<text x="400" y="173" fill="#263238" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Δ</text>
<circle cx="320" cy="265" r="25" fill="#ffcc80" stroke="#455a64" stroke-width="2"></circle>
<text x="320" y="273" fill="#263238" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Γ</text>
<circle cx="320" cy="355" r="25" fill="#ffffff" stroke="#455a64" stroke-width="2"></circle>
<text x="320" y="363" fill="#263238" font-family="Arial,sans-serif" font-size="22" text-anchor="middle">Ζ</text>
</svg>
<p style="font-size: 15px; text-align: center;">Με πορτοκαλί η κουβέρτα Μάρκοφ του Χ. Οι Ε και Ζ μένουν έξω.</p>

```
Evidence: The GIF (122 frames, all sampled in five steps) shows coloured dots and digits flying through three frames; it shows no Bayesian network and no blanket. Replaced by an exact drawing: X has parents A, B, child Γ and co-parent Δ.

OLD:
```
<p>The Markov Blanket consists of:</p>
```
NEW:
```
<p>Σε ένα τέτοιο δίκτυο η κουβέρτα αποτελείται από:</p>
```
Evidence: Translation.

OLD:
```
<strong>Parents</strong>: The variables that directly influence the variable in question.
```
NEW:
```
<strong>Γονείς</strong>: οι μεταβλητές που επηρεάζουν άμεσα τη μεταβλητή. Στο σχήμα, οι Α και Β.
```
Evidence: https://en.wikipedia.org/wiki/Markov_blanket (raw): «its parents, its children, and its children's other parents (i.e., co-parents)».

OLD:
```
<strong>Children</strong>: The variables that are directly influenced by it.
```
NEW:
```
<strong>Παιδιά</strong>: οι μεταβλητές που επηρεάζονται άμεσα από αυτήν. Στο σχήμα, η Γ.
```
Evidence: Same.

OLD:
```
<strong>Co-parents</strong>: Other variables that influence the children of the variable.
```
NEW:
```
<strong>Άλλοι γονείς των παιδιών</strong>: στο σχήμα, η Δ. Χρειάζονται, γιατί μια τιμή της Γ μπορεί να οφείλεται είτε στη Χ είτε στη Δ.
```
Evidence: Same; explaining away.

OLD:
```
In essence, the Markov Blanket isolates a variable from the rest of the network, allowing for more efficient predictions and computations.
```
NEW:
```
Με άλλα λόγια, η κουβέρτα απομονώνει τη μεταβλητή από το υπόλοιπο δίκτυο, και αυτό περιορίζει τους υπολογισμούς.
```
Evidence: Translation.

OLD:
```
Read more:
```
NEW:
```
Για περισσότερα (στα αγγλικά):
```
Evidence: Translation.

OLD:
```
The Markov blankets of life: autonomy, active inference and the free energy principle</a>
```
NEW:
```
Kirchhoff κ.ά., «The Markov blankets of life: autonomy, active inference and the free energy principle», Journal of the Royal Society Interface, 2018</a>
```
Evidence: Crossref, DOI 10.1098/rsif.2017.0792: Kirchhoff, Parr, Palacios, Friston, Kiverstein; vol. 15, January 2018.

## 69 — codivergences
OLD:
```
alt="Codivergences and information matrices (pdf)"
```
NEW:
```
alt="Επιφάνεια με τρία σημεία P0, P1, P2 και τη γωνία D(P0|P1,P2) στο P0"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
he codivergence between \(P_1\) and \(P_2\) at \(P_0\) measures the position of \(P_1\) and \(P_2\) relative to \(P_0\).
```
NEW:
```
Μια απόκλιση (<em>divergence</em>) μετρά πόσο διαφέρουν δύο κατανομές πιθανότητας. Οι Alexis Derumigny και Johannes Schmidt-Hieber εισάγουν την <em>codivergence</em> \(D(P_0|P_1,P_2)\), που μετρά τη θέση των \(P_1\) και \(P_2\) ως προς μια κατανομή αναφοράς \(P_0\). Κοντά στο \(P_0\) συμπεριφέρεται σαν εσωτερικό γινόμενο των διαφορών \(P_1-P_0\) και \(P_2-P_0\).
```
Evidence: arXiv 2303.08122, abstract: «quantifies the similarity between two probability measures P1, P2 relative to a reference probability measure P0. In the neighborhood of the reference measure P0, a codivergence behaves like an inner product between the measures P1 − P0 and P2 − P0». The first letter of the English sentence was missing.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on image.</div>
```
NEW:
```
<p style="text-align: justify;">Παράδειγμα είναι η \(\chi^2\)-codivergence. Για κανονικές κατανομές \(P_j=N(\theta_j,1)\) με μέση τιμή \(\theta_j\) και διασπορά \(1\) ισχύει</p>
<div>\[\begin{aligned}\chi^2(P_0|P_1,P_2)&=\int\frac{p_1p_2}{p_0}\,dx-1\\&=e^{(\theta_1-\theta_0)(\theta_2-\theta_0)}-1\end{aligned}\]</div>
<p style="text-align: justify;">Είναι θετική όταν οι δύο μέσες τιμές βρίσκονται από την ίδια πλευρά της \(\theta_0\), αρνητική όταν βρίσκονται σε αντίθετες πλευρές και μηδέν όταν μία από τις δύο συμπίπτει με τη \(\theta_0\).</p>
<p style="text-align: justify;">Η εργασία «Codivergences and information matrices» (στα αγγλικά) δημοσιεύτηκε στο περιοδικό <em>Information Geometry</em>, τόμος 7 (2024), σελ. 253–282. Με κλικ στην εικόνα ανοίγει το PDF.</p>

```
Evidence: Table 1 of the paper: P_j = N(θ_j, σ²I): exp(α²⟨θ1−θ0, θ2−θ0⟩/σ²) − 1, with α = 1 for χ². Numerical check θ0=0, θ1=0.3, θ2=0.5: integral − 1 = 0.16183424272828 = e^0.15 − 1. Crossref: Information Geometry 7, 253–282, 22 May 2024, CC BY 4.0. Text moved out of the separator.

## 70 — Lott on Perelman
OLD:
```
<a href="http://math.berkeley.edu/~lott/preport.pdf"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" src="http://go2load.net/user/go2bodya/images/news/pereliman_02.jpg" alt="Grigory Perelman"/></a><br />
```
NEW:
```

```
Evidence: The picture is a hotlink that exists only over http: https://go2load.net/… does not answer (curl 000), so browsers block or fail to load it on an https page. See IMG.

OLD:
```
Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p style="text-align: justify;">Το κείμενο <a href="https://math.berkeley.edu/~lott/preport.pdf">«The Work of Grigory Perelman»</a> του John Lott (8 σελίδες, στα αγγλικά) παρουσιάζει το έργο για το οποίο απονεμήθηκε στον Γκριγκόρι Πέρελμαν το μετάλλιο Fields του 2006, που εκείνος δεν δέχτηκε. Απευθύνεται σε αναγνώστες με γνώσεις διαφορικής γεωμετρίας.</p>
<p style="text-align: justify;">Ξεκινά από την εικασία της ψυχής (<em>Soul Conjecture</em>), που διατύπωσαν οι Cheeger και Gromoll το 1972 και απέδειξε ο Πέρελμαν το 1994. Συνεχίζει με τη ροή Ricci και τις τρεις εργασίες που ανέβασε ο Πέρελμαν στο arXiv το 2002 και το 2003, με αποδείξεις για δύο εικασίες:</p>
<ul>
<li><strong>Εικασία του Πουανκαρέ (1904).</strong> Κάθε κλειστή, απλά συνεκτική, λεία πολλαπλότητα τριών διαστάσεων είναι διαφορομορφική με την τρισδιάστατη σφαίρα.</li>
<li><strong>Εικασία γεωμετροποίησης του Thurston.</strong> Κάθε κλειστή, προσανατολίσιμη πολλαπλότητα τριών διαστάσεων κόβεται με κανονικό τρόπο σε «γεωμετρικά κομμάτια».</li>
</ul>
<p style="text-align: justify;">Όταν γράφτηκε το κείμενο, ο έλεγχος των αποδείξεων συνεχιζόταν. Το 2010 το Ινστιτούτο Clay αναγνώρισε τη λύση της εικασίας του Πουανκαρέ.</p>
</div>
```
Evidence: Read in the PDF (pdfinfo: 8 pages): «Soul Conjecture (conjectured by Cheeger-Gromoll [2] in 1972, proved by Perelman [19] in 1994)», «three preprints posted on the arXiv in 2002-2003», «The Poincaré conjecture dates back to 1904», «At the time of this writing, the work is still being examined.» https://en.wikipedia.org/wiki/Grigori_Perelman (raw): «Fields Medal (2006, declined)», «On 18 March 2010, it was announced that he had met the criteria to receive the first Clay Millennium Prize».

## 71 — Perelman video 1
OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το βίντεο του καναλιού EisatoponAI (3 λεπτά και 38 δευτερόλεπτα, 11 Δεκεμβρίου 2024) είναι αφιερωμένο στον Ρώσο μαθηματικό Γκριγκόρι Πέρελμαν, που γεννήθηκε στις 13 Ιουνίου 1966 και απέδειξε την εικασία του Πουανκαρέ. Ο Πέρελμαν αρνήθηκε τρεις διακρίσεις:</p>
<ul>
<li>το 1996 το βραβείο της Ευρωπαϊκής Μαθηματικής Εταιρείας,</li>
<li>το 2006 το μετάλλιο Fields,</li>
<li>το 2010 το έπαθλο του ενός εκατομμυρίου δολαρίων του Ινστιτούτου Clay.</li>
</ul>
<p style="text-align: justify;">Για το τελευταίο είπε ότι θεωρεί άδικη την απόφαση του Ινστιτούτου, γιατί η δική του συμβολή στη λύση δεν ήταν μεγαλύτερη από του Richard Hamilton, που εισήγαγε τη ροή Ricci.</p>
</article>
```
Evidence: https://en.wikipedia.org/wiki/Grigori_Perelman (raw): «On 1 July 2010, he rejected the prize … unfair, in that his contribution to solving the Poincaré conjecture was no greater than that of Richard S. Hamilton, the mathematician who pioneered the Ricci flow», «born 13 June 1966», «EMS Prize (1996, declined)», «Fields Medal (2006, declined)», «Millennium Prize (2010, declined)»; https://en.wikipedia.org/wiki/Millennium_Prize_Problems (raw): «he declined the award because it was not also offered to Richard S. Hamilton, upon whose work Perelman built», «the only Millennium Prize Problem to have been officially declared solved is the Poincaré conjecture». Video page https://www.youtube.com/watch?v=x0CJk6R2_MM : lengthSeconds 218, publishDate 2024-12-11.

## 72 — Perelman video 2
OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τι λέει η εικασία του Πουανκαρέ; Στην επιφάνεια μιας σφαίρας κάθε κλειστός βρόχος μπορεί να συρρικνωθεί ως ένα σημείο, ενώ στην επιφάνεια ενός κουλουριού όχι. Το 1904 ο Πουανκαρέ ρώτησε αν η ιδιότητα αυτή χαρακτηρίζει και την τρισδιάστατη σφαίρα ανάμεσα στους κλειστούς χώρους τριών διαστάσεων. Ο Γκριγκόρι Πέρελμαν απέδειξε με τρεις εργασίες του 2002–2003 ότι η απάντηση είναι ναι.</p>
<p style="text-align: justify;">Το βίντεο του καναλιού Newsthink (στα αγγλικά, 10 λεπτά και 45 δευτερόλεπτα, 23 Ιουλίου 2024) αφηγείται την ιστορία του Πέρελμαν και πώς εγκατέλειψε τα μαθηματικά. Ως το τέλος του 2026 η εικασία του Πουανκαρέ είναι το μόνο από τα επτά προβλήματα της χιλιετίας που το Ινστιτούτο Clay έχει κηρύξει επίσημα λυμένο.</p>
</article>
```
Evidence: https://en.wikipedia.org/wiki/Grigori_Perelman (raw): «On 1 July 2010, he rejected the prize … unfair, in that his contribution to solving the Poincaré conjecture was no greater than that of Richard S. Hamilton, the mathematician who pioneered the Ricci flow», «born 13 June 1966», «EMS Prize (1996, declined)», «Fields Medal (2006, declined)», «Millennium Prize (2010, declined)»; https://en.wikipedia.org/wiki/Millennium_Prize_Problems (raw): «he declined the award because it was not also offered to Richard S. Hamilton, upon whose work Perelman built», «the only Millennium Prize Problem to have been officially declared solved is the Poincaré conjecture». Video page https://www.youtube.com/watch?v=Gc4pwxr6ZDc : «Grigori Perelman solved one of the world's hardest math problems, then called it quits», lengthSeconds 645, publishDate 2024-07-23, channel Newsthink. Lott, https://math.berkeley.edu/~lott/preport.pdf : «dates back to 1904», «three preprints … 2002-2003».

## 75 — Sipser lecture
OLD:
```
In a remarkable 1956 letter, the great logician Kurt Gödel asked the famous mathematician and computer pioneer John von Neumann whether certain computational problems could be solved without resorting to brute force search.
```
NEW:
```
Το 1956 ο Kurt Gödel ρώτησε με γράμμα του τον John von Neumann αν ορισμένα υπολογιστικά προβλήματα, όπως η αναζήτηση αποδείξεων, μπορούν να λυθούν χωρίς να δοκιμάζονται μία μία όλες οι δυνατότητες. Σήμερα το ερώτημα λέγεται <strong>P έναντι NP</strong>: αν μια λύση <em>ελέγχεται</em> γρήγορα, μπορεί και να <em>βρεθεί</em> γρήγορα; «Γρήγορα» σημαίνει σε χρόνο πολυωνυμικό ως προς το μέγεθος των δεδομένων.
```
Evidence: https://en.wikipedia.org/wiki/P_versus_NP_problem (raw): «In a 1956 letter to John von Neumann, Kurt Gödel asked whether theorem-proving … could be solved in quadratic or linear time»; video description: «whether certain computational problems could be solved without resorting to brute force search».

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Για παράδειγμα, ένα συμπληρωμένο σουντόκου ελέγχεται εύκολα, όσο μεγάλο κι αν είναι. Δεν γνωρίζουμε όμως πολυωνυμικό αλγόριθμο που να λύνει κάθε σουντόκου διαστάσεων \(n^2\times n^2\).</p>
<p style="text-align: justify;">Στο βίντεο ο Michael Sipser του MIT δίνει διάλεξη για το ευρύ κοινό στο Harvard, στις 3 Οκτωβρίου 2006 (στα αγγλικά, 1 ώρα και 2 λεπτά περίπου). Το πρόβλημα είναι ένα από τα επτά προβλήματα της χιλιετίας του Ινστιτούτου Clay και τον Δεκέμβριο του 2026 παραμένει ανοιχτό.</p>
</article>
```
Evidence: Video page https://www.youtube.com/watch?v=msp2y_Y5MLE : «Michael Sipser, MIT, Tuesday, October 3, 2006 at 7:00 PM, Harvard University Science Center — Hall B», lengthSeconds 3698 = 61 min 38 s, clay «public_lectures». https://en.wikipedia.org/wiki/P_versus_NP_problem (raw): «As of 2026, like P vs. NP, the answer is unknown» (the 2026 announcements concern VP ≠ VNP, a different problem). Generalized sudoku is NP-complete: https://en.wikipedia.org/wiki/P_versus_NP_problem .

## 76 — tan100+4sin100
OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Σε εργασία ερευνητών της OpenAI με τίτλο <a href="https://arxiv.org/abs/2305.20050">«Let’s Verify Step by Step»</a> (Μάιος 2023) υπάρχει ένα πρόβλημα τριγωνομετρίας όπου μόλις το 0,1% των λύσεων που παρήγαγε το GPT-4 ήταν σωστό. Ζητείται να απλοποιηθεί η παράσταση</p>
<div>\[\tan 100^\circ+4\sin 100^\circ\]</div>
<details><summary>Λύση</summary>
<p>Με κοινό παρονομαστή και \(2\sin 100^\circ\cos 100^\circ=\sin 200^\circ\):</p>
<div>\[\begin{aligned}&\tan 100^\circ+4\sin 100^\circ\\&=\frac{\sin 100^\circ+2\sin 200^\circ}{\cos 100^\circ}\\&=\frac{\cos 10^\circ-2\sin 20^\circ}{-\sin 10^\circ}\\&=\frac{2\sin 20^\circ-\cos 10^\circ}{\sin 10^\circ}\end{aligned}\]</div>
<p>Γράφουμε \(20^\circ=30^\circ-10^\circ\), οπότε \(2\sin 20^\circ=\cos 10^\circ-\sqrt3\sin 10^\circ\). Ο αριθμητής γίνεται \(-\sqrt3\sin 10^\circ\) και η παράσταση ισούται με \(-\sqrt3\).</p>
</details>
<p style="text-align: justify;">Το πρόβλημα παρουσιάζει το βίντεο του καναλιού Nice Math Problems (στα αγγλικά, 30 Νοεμβρίου 2023). Η εργασία δεν αφορά το «Q*», όνομα που ακουγόταν τότε σε δημοσιεύματα για ένα μοντέλο της OpenAI. Περιγράφει έναν βοηθητικό αξιολογητή, που βαθμολογεί κάθε βήμα και επιλέγει την καλύτερη από πολλές λύσεις του GPT-4.</p>
</article>
```
Evidence: https://arxiv.org/pdf/2305.20050 , p. 23: «Problem 1. Generator pass-rate: 0.1%. This challenging trigonometry problem requires applying several identities in a not-at-all obvious succession», problem «Simplify tan 100° + 4 sin 100°», «Answer: −√3»; «All examples shown come from the large-scale generator (GPT-4)». The description of the video https://www.youtube.com/watch?v=TX8lo_OeVrE quotes this passage; date Nov 30, 2023; its present title is «GPT-4 Makes Progress in Math». mpmath: tan 100° + 4 sin 100° = -1.73205080756887729352744634151 = −√3. The paper has no mention of Q* (text search).

## 77 — Bart Gets a Z
OLD:
```
src="http://www.qedcat.com/movieclips/bart.jpg"
```
NEW:
```
src="https://www.qedcat.com/movieclips/bart.jpg"
```
Evidence: The https address answers 200 image/jpeg; http pictures are not loaded safely on an https page.

OLD:
```
alt="▪ Math clips: The Simpsons: Bart Gets a Z (1988)"
```
NEW:
```
alt="Σκηνή από τους Simpsons: ένα χέρι κρατά κινητό με την εικόνα ενός νεαρού με μπλούζα που γράφει 7"
```
Evidence: Alt text describes what is seen in the picture.

OLD:
```
<a href="http://vimeo.com/59867466">
```
NEW:
```
<a href="https://vimeo.com/59867466">
```
Evidence: https address, video alive (oembed 200).

OLD:
```
Κάντε κλικ στην εικόνα, για να δείτε το βίντεο.</div>
```
NEW:
```
<p style="text-align: justify;">Με κλικ στην εικόνα ανοίγει ένα απόσπασμα 34 δευτερολέπτων (στα αγγλικά) από το επεισόδιο <em>«Bart Gets a 'Z'»</em> των Simpsons. Είναι το δεύτερο επεισόδιο της 21ης σεζόν και προβλήθηκε πρώτη φορά στις ΗΠΑ στις 4 Οκτωβρίου 2009.</p>
<p style="text-align: justify;">Στην ιστορία η κυρία Κραμπάπελ απολύεται εξαιτίας μιας φάρσας του Μπαρτ και των συμμαθητών του. Τη θέση της παίρνει ο νεαρός Zachary Vaughn, που βάζει τα παιδιά να χρησιμοποιούν τα κινητά τους στο μάθημα. Το απόσπασμα το ανέβασε στο Vimeo ο λογαριασμός Maths Masters και η εικόνα προέρχεται από τον ιστότοπο QED Cat.</p>
</div>
```
Evidence: https://en.wikipedia.org/wiki/Bart_Gets_a_%22Z%22 (raw): «second episode of the twenty-first season», «originally aired … October 4, 2009»; «instructs them to use their devices for classwork». The year 1988 of the old title is wrong. Vimeo oembed: title «bart», author «Maths Masters», duration 34.

## TITLE 52: Ο χάρτης των μαθηματικών: Πώς συνδέονται οι κλάδοι τους (βίντεο)
## TITLE 53: Ανοιχτό βιβλίο από μία ανίσωση: Το γράφημα με max, |x| και ημίτονο
## TITLE 54: Μεγεθυντικός φακός και λουλούδι από μία ανίσωση με x και y
## TITLE 55: Λογαριθμική σπείρα με «δόντια»: Η ανίσωση που τη σχεδιάζει
## TITLE 56: Σπειροειδές μωσαϊκό από την ανίσωση συν(5 ln r − θ) ≤ ημ(20θ)
## TITLE 57: Ακροστιχίδα MATHEMATICS: Έντεκα γράμματα, έντεκα έννοιες των μαθηματικών
## TITLE 58: «Mathematics is magic»: Η λέξη που κρύβεται σε πέντε κλάδους των μαθηματικών
## TITLE 59: Forum of Mathematics, Pi: Πώς υποβάλλετε μια μαθηματική εργασία
## TITLE 60: GRE Subject Test στα Μαθηματικά: Τι εξετάζει και φόρουμ υποψηφίων
## TITLE 61: MSC2020: Οι 63 κλάδοι της ταξινόμησης των μαθηματικών (PDF)
## TITLE 62: Κατάταξη QS 2024 στα Μαθηματικά: Τα τέσσερα πρώτα πανεπιστήμια
## TITLE 63: Μαθηματικά στα γήπεδα ποδοσφαίρου: Πώς σχεδιάζεται ένα στάδιο (podcast)
## TITLE 64: Χάος ή τάξη στα μαθηματικά; Τα νέα είδη απείρου και το σύμπαν των συνόλων
## TITLE 65: Η Hannah Fry για τα μαθηματικά και το κοινό: Συνέντευξη στο Maths on the Move
## TITLE 66: Κρυφό μοντέλο Μάρκοφ (HMM): Τι είναι, με παράδειγμα καιρού και διάθεσης
## TITLE 67: Κουβέρτα Μάρκοφ (Markov blanket): Ποιες μεταβλητές αρκούν για μια πρόβλεψη
## TITLE 69: Codivergence: Πόσο «ίδια κατεύθυνση» έχουν δύο κατανομές ως προς μια τρίτη (PDF)
## TITLE 70: «The Work of Grigory Perelman»: Ο John Lott για το μετάλλιο Fields 2006 (PDF)
## TITLE 71: Γκριγκόρι Πέρελμαν: Τα τρία βραβεία που αρνήθηκε και γιατί (σύντομο βίντεο)
## TITLE 72: Πέρελμαν και εικασία του Πουανκαρέ: Βίντεο για τη λύση και την αποχώρησή του
## TITLE 75: Το πρόβλημα P έναντι NP: Διάλεξη του Michael Sipser και το γράμμα του Gödel
## TITLE 76: Πόσο κάνει εφ100° + 4ημ100°; Το πρόβλημα που δυσκόλεψε το GPT-4
## TITLE 77: The Simpsons, «Bart Gets a Z»: Απόσπασμα 34 δευτερολέπτων από τα Math Clips

## IMG 70: the painted portrait (hotlink http://go2load.net/user/go2bodya/images/news/pereliman_02.jpg) exists only over http, so it does not load on the https blog; it is removed by the edit. A copy is in ma3i/70_00.jpg if the owner wants it uploaded.
## IMG 67: the GIF (coloured dots and digits flying through frames) has nothing to do with Markov blankets; replaced by an inline SVG.
## IMG 55: the picture has two spirals but only one inequality (that of the orange one); the text now says how the other one is obtained.

## UNVERIFIED
- 77: what the mathematics of the 34-second clip is. Searched: qedcat.com/moviemath, qedcat.com/tvmath, Simpsons Wiki quotes, WebSearch. The clip itself could not be opened by script, so the text describes only the episode and the source of the clip.
- 65: that Hannah Fry actually took up the chair in January 2025 (sources give the post, not the month); worded as «είχε προγραμματιστεί».

## NOTES
- 60 and 62: mathematicsgre.com and topuniversities.com answer 403 to scripts (bot check), not dead.
- 59: labels of the post include «Άρθρα»; the page is a standing offer, not an event with a deadline.

## DESC
- 52: Βίντεο του καναλιού Domain of Science που βάζει σε έναν χάρτη τα καθαρά και τα εφαρμοσμένα μαθηματικά, με διόρθωση δύο λαθών που παραδέχεται ο δημιουργός.
- 53: Μία ανίσωση με μέγιστο, απόλυτες τιμές και ημίτονο σχεδιάζει στο επίπεδο ένα ανοιχτό βιβλίο· εξηγείται τι κάνει κάθε μέρος του τύπου.
- 54: Ένα κλάσμα που πρέπει να είναι μη θετικό σχεδιάζει έναν μεγεθυντικό φακό με λουλούδι μέσα του· εξηγείται από πού προκύπτουν ο δακτύλιος, η λαβή και τα πέταλα.
- 55: Μία ανίσωση με συνημίτονο, λογάριθμο και πολική γωνία σχεδιάζει μια οδοντωτή λογαριθμική σπείρα· εξηγείται ο ρόλος κάθε όρου.
- 56: Μια ανίσωση σε πολικές συντεταγμένες χρωματίζει το επίπεδο σαν σπειροειδές μωσαϊκό, με σύνορα λογαριθμικές σπείρες δύο οικογενειών.
- 57: Κάθε γράμμα της αγγλικής λέξης MATHEMATICS αντιστοιχεί σε έναν κλάδο ή μια έννοια, από τη θεωρία πινάκων ως τη θεωρία συνόλων, με ελληνική απόδοση.
- 58: Εικόνα με πέντε κλάδους των μαθηματικών στα αγγλικά, όπου τα κόκκινα γράμματα σχηματίζουν μία λέξη, με εξήγηση και ελληνική απόδοση.
- 59: Το περιοδικό ανοικτής πρόσβασης του Cambridge University Press δέχεται ερευνητικές εργασίες στα καθαρά μαθηματικά· σύνδεσμος για τις οδηγίες προς συγγραφείς.
- 60: Τι είναι το GRE Subject Test στα Μαθηματικά, ποια ύλη καλύπτει και σύνδεσμος προς το φόρουμ MathematicsGRE.com για υποψήφιους μεταπτυχιακών.
- 61: Τι είναι η ταξινόμηση Mathematics Subject Classification 2020, πώς διαβάζονται οι κωδικοί της και το επίσημο αρχείο PDF με όλες τις κατηγορίες.
- 62: Η πρώτη τετράδα της κατάταξης QS 2024 για τα Μαθηματικά, με MIT, Cambridge, Stanford και Oxford και τη συνολική βαθμολογία τους.
- 63: Ο Paul Shepherd του Πανεπιστημίου του Bath μιλά στο podcast Maths on the Move για τον ρόλο των μαθηματικών στον σχεδιασμό σταδίων όπως το Emirates.
- 64: Επεισόδιο του Quanta Podcast για δύο νέες έννοιες απείρου, τους exacting και ultraexacting πληθάριθμους, και τη συζήτηση που άνοιξαν στη θεωρία συνόλων.
- 65: Η Hannah Fry, πρώτη καθηγήτρια του Cambridge για την κατανόηση των μαθηματικών από το κοινό, μιλά στο podcast Maths on the Move για τη διαδρομή της.
- 66: Τι είναι ένα κρυφό μοντέλο Μάρκοφ, από ποια στοιχεία αποτελείται, πού χρησιμοποιείται και ένα αριθμητικό παράδειγμα με καιρό και διάθεση.
- 67: Τι είναι η κουβέρτα Μάρκοφ μιας μεταβλητής σε ένα μπεϋζιανό δίκτυο: γονείς, παιδιά και οι άλλοι γονείς των παιδιών, με σχήμα και παράδειγμα.
- 69: Εργασία των Derumigny και Schmidt-Hieber για την codivergence, ένα τοπικό εσωτερικό γινόμενο ανάμεσα σε κατανομές, με παράδειγμα κανονικών κατανομών.
- 70: Οκτασέλιδη παρουσίαση του John Lott για το έργο του Πέρελμαν: ροή Ricci, εικασία του Πουανκαρέ και γεωμετροποίηση, στα αγγλικά σε PDF.
- 71: Σύντομο βίντεο για τον Γκριγκόρι Πέρελμαν και οι τρεις διακρίσεις που αρνήθηκε: το βραβείο της EMS, το μετάλλιο Fields και το έπαθλο του Ινστιτούτου Clay.
- 72: Αγγλόφωνο βίντεο του Newsthink για τον Πέρελμαν, που έλυσε την εικασία του Πουανκαρέ, με σύντομη εξήγηση του τι λέει το θεώρημα.
- 75: Διάλεξη του Michael Sipser του MIT για το πρόβλημα P έναντι NP, με αφετηρία το γράμμα του Gödel στον von Neumann το 1956, και τι ζητά το πρόβλημα.
- 76: Η παράσταση εφ100° + 4ημ100° απλοποιείται με τριγωνομετρικές ταυτότητες· το GPT-4 τα κατάφερε σε 0,1% των προσπαθειών σε εργασία της OpenAI.
- 77: Απόσπασμα 34 δευτερολέπτων από το επεισόδιο «Bart Gets a Z» των Simpsons (2009), από τη συλλογή Math Clips των μαθηματικών του QED Cat.
