# un1, group C (posts 50–74)

## DUP un1#56 721624562091684974 live 5088009768747298056
KEEP 5088009768747298056, DELETE 721624562091684974 (IMO 2024 problem 6; the live post has the full Greek statement, #56 only a picture with a link to Evan Chen's notes. The link and the answer are moved to the live post, see un1_live_C.md).

## DUP un1#57 5725366483242803473 live 1736792011932788324
KEEP 1736792011932788324, DELETE 5725366483242803473 (Norwegian final Abelkonkurransen 2024; the Drive PDF of the live post is the same AoPS compilation c3776774 as the AoPS link of #57, which answers 403).

## DUP un1#60 7436587860573352941 live 4706690560990183632 live 2615686584152423944
KEEP 4706690560990183632, DELETE 7436587860573352941, DELETE 2615686584152423944 (the same card «Newcastle – South Shields, average speed» three times; the kept one has the Greek statement, the answer is added in un1_live_C.md).

## DUP un1#61 1847236270223616592 live 9109766943365873723
KEEP 9109766943365873723, DELETE 1847236270223616592 (AMC 10A 2004, problem 25, the same text; Greek statement and answer for the live post in un1_live_C.md).

## DUP un1#63 310888603405528322 live 2631318687196119013
KEEP 310888603405528322 (un1#63, it gets the full text here), DELETE 2631318687196119013 (the same card «Saturn», bare picture).

## DUP un1#64 8676964249650927106 live 5849528093979772623
KEEP 5849528093979772623, DELETE 8676964249650927106 (the same card «10:23:42»; the kept one has the Greek statement, the answer is added in un1_live_C.md).

## DUP un1#66 8551203587626949549 live 1213408610004077432
KEEP 1213408610004077432, DELETE 8551203587626949549 (the same table of the Putnam archive; the live one covers 1985–2023, #66 only 1985–2021).

## DUP un1#70 999287424066301062 live 2137594640089427320
KEEP 2137594640089427320, DELETE 999287424066301062 (Crux Mathematicorum archive; the live post of December 2026 presents the whole archive 1975–2026 in Greek and links to the official page, #70 is 320 KB of copied HTML of that page, up to 2023).

All kept posts outside the batch answered 200 with curl. No duplicate for 52, 55, 58, 59 (2441571238996201197 has another number, a7389b), 62, 65, 68, 69, 71, 72, 74; 53 and 54 are two different years of the KöMaL series, and each year has one post.

## DEADLINK 50
https://spacemath.gsfc.nasa.gov/Geometry/5Page88.pdf: the host has no address any more (dns.google and cloudflare-dns: no A, AAAA or CNAME record; curl «Could not resolve host»). The post has only a two-line English blurb and the general cover «Space Math I».

## DEADLINK 51
https://spacemath.gsfc.nasa.gov/Geometry/6Page1.pdf: the same dead host. The post has only the English blurb and the cover «Earth Math».

## DEADLINK 67
All 189 links people.missouristate.edu/lesreid/Adv….html are dead (404; 189 of 189 in un1_links.txt, Adv01.html and the main page verified by curl). Without them only a list of problem titles remains.

## DEADLINK 73
The post is only one animated GIF on blogger.googleusercontent.com, and it answers 404 in every size (s320, s568, s1600). No text. The year 2025 is covered by the live post 7937610121317585949.


## 52 — το 2023 με τους αριθμούς 1–10
OLD:
```
alt="New Year 2023"/></a></div>
```
NEW:
```
alt="Ευχετήρια κάρτα για το 2023: η παράσταση {(10×9×8×7×6)/5 ÷ 3} + 4 + 2 + 1 = 2023"/></a></div>
<div style="text-align: justify;">
<p style="text-align: justify;">Η ευχετήρια κάρτα γράφει το \(2023\) με τους δέκα πρώτους θετικούς ακέραιους, από το \(1\) ως το \(10\), τον καθένα ακριβώς μία φορά, και με τις τέσσερις πράξεις:</p>
\[\begin{aligned}&\left(\frac{10\times 9\times 8\times 7\times 6}{5}\div 3\right)\\&\quad+4+2+1=2023.\end{aligned}\]
<p style="text-align: justify;">Ο έλεγχος γίνεται σε τέσσερα βήματα: \(10\cdot 9\cdot 8\cdot 7\cdot 6=30240\), \(30240:5=6048\), \(6048:3=2016\) και \(2016+4+2+1=2023\).</p>
<p style="text-align: justify;">Η κάρτα κλείνει με ευχές για το νέο έτος 2023.</p>
</div>
```
Evidence: un1C_calc.py line «52»: Rational(10*9*8*7*6,5)/3+4+2+1 = 2023; numbers used 10,9,8,7,6,5,3,4,2,1, each once.

## 53 — KöMaL 2007/2008
OLD:
```
<p></p> <div style="text-align: center;">
```
NEW:
```
<p style="text-align: justify;">Το KöMaL (<i>Középiskolai Matematikai és Fizikai Lapok</i>) είναι ουγγρικό περιοδικό μαθηματικών και φυσικής για μαθητές λυκείου. Το ίδρυσε ο καθηγητής Dániel Arany και εκδίδεται από το 1894. Παρακάτω βρίσκονται, ανά μήνα, τα προβλήματα του διαγωνισμού του για το σχολικό έτος 2007–2008. Οι εκφωνήσεις είναι στα αγγλικά, ενώ οι λύσεις, όπου υπάρχουν, είναι στα ουγγρικά.</p>
<div style="text-align: center;">
```
Evidence: https://en.wikipedia.org/w/index.php?title=K%C3%B6z%C3%A9piskolai_Matematikai_%C3%A9s_Fizikai_Lapok&action=raw «is a Hungarian mathematics and physics journal for high school students. It was founded by Dániel Arany, a high school teacher from Győr, Hungary and has been continually published since 1894»; the page https://www.komal.hu/feladat?a=honap&h=200709&t=mat&l=en shows English statements and «solution (in Hungarian), statistics».

OLD:
```
alt="Problems of KöMaL Contest from Year 2007/2008"
```
NEW:
```
alt="Λογότυπο του περιοδικού KöMaL: έξι πράσινοι κύκλοι γύρω από κίτρινο εξάγωνο"
```
Evidence: Alt text describes the picture.

## 54 — KöMaL 2011/2012
OLD:
```
<div style="text-align: justify;">September, 2011</div>
```
NEW:
```
<p style="text-align: justify;">Το KöMaL (<i>Középiskolai Matematikai és Fizikai Lapok</i>) είναι ουγγρικό περιοδικό μαθηματικών και φυσικής για μαθητές λυκείου. Το ίδρυσε ο καθηγητής Dániel Arany και εκδίδεται από το 1894. Παρακάτω βρίσκονται, ανά μήνα, τα προβλήματα του διαγωνισμού του για το σχολικό έτος 2011–2012. Οι εκφωνήσεις είναι στα αγγλικά, ενώ οι λύσεις, όπου υπάρχουν, είναι στα ουγγρικά.</p>
<div style="text-align: justify;">Σεπτέμβριος 2011</div>
```
Evidence: https://en.wikipedia.org/w/index.php?title=K%C3%B6z%C3%A9piskolai_Matematikai_%C3%A9s_Fizikai_Lapok&action=raw «is a Hungarian mathematics and physics journal for high school students. It was founded by Dániel Arany, a high school teacher from Győr, Hungary and has been continually published since 1894»; the page https://www.komal.hu/feladat?a=honap&h=200709&t=mat&l=en shows English statements and «solution (in Hungarian), statistics».

OLD:
```
alt="Problems of KöMaL Contest from Year 2011/2012 (pdf)"
```
NEW:
```
alt="Λογότυπο του περιοδικού KöMaL: έξι πράσινοι κύκλοι γύρω από κίτρινο εξάγωνο"
```
Evidence: Alt text describes the picture; the links are web pages, not PDF.

OLD:
```
h=201109&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201109&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201109&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201109&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>October, 2011<
```
NEW:
```
>Οκτώβριος 2011<
```
Evidence: Translation.

OLD:
```
h=201110&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201110&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201110&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201110&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>November, 2011<
```
NEW:
```
>Νοέμβριος 2011<
```
Evidence: Translation.

OLD:
```
h=201111&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201111&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201111&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201111&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>December, 2011<
```
NEW:
```
>Δεκέμβριος 2011<
```
Evidence: Translation.

OLD:
```
h=201112&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201112&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=20112&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201112&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Wrong month code h=20112 opens an empty page (title only «KöMaL»); h=201112 opens «KöMaL Problems in Physics, December 2011» (curl, 200).

OLD:
```
>January, 2012<
```
NEW:
```
>Ιανουάριος 2012<
```
Evidence: Translation.

OLD:
```
h=201201&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201201&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201201&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201201&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>February, 2012<
```
NEW:
```
>Φεβρουάριος 2012<
```
Evidence: Translation.

OLD:
```
h=201202&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201202&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201202&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201202&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>March, 2012<
```
NEW:
```
>Μάρτιος 2012<
```
Evidence: Translation.

OLD:
```
h=201203&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201203&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201203&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201203&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>April, 2012<
```
NEW:
```
>Απρίλιος 2012<
```
Evidence: Translation.

OLD:
```
h=201204&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201204&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201204&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201204&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

OLD:
```
>May, 2012<
```
NEW:
```
>Μάιος 2012<
```
Evidence: Translation.

OLD:
```
h=201205&amp;t=mat&amp;l=en">Exercises and problems in Mathematics<
```
NEW:
```
h=201205&amp;t=mat&amp;l=en">Ασκήσεις και προβλήματα στα Μαθηματικά<
```
Evidence: Translation; link alive (un1_links.txt).

OLD:
```
h=201205&amp;t=fiz&amp;l=en">Problems in Physics<
```
NEW:
```
h=201205&amp;t=fiz&amp;l=en">Προβλήματα στη Φυσική<
```
Evidence: Translation; link alive.

## 55 — ολυμπιακοί κύκλοι σε μία ανισότητα
OLD:
```
alt="Olympic Rings"/></a></div>
```
NEW:
```
alt="Οι πέντε ολυμπιακοί δακτύλιοι σχεδιασμένοι με μία ανισότητα σε σύστημα αξόνων στο Desmos"/></a></div>
<div style="text-align: justify;">
<p style="text-align: justify;">Και οι πέντε δακτύλιοι προκύπτουν από μία μόνο ανισότητα. Θέτουμε</p>
\[u=\bigl||x|-1\bigr|-\tfrac12\]
<p style="text-align: justify;">και σχεδιάζουμε τα σημεία \((x,y)\) με</p>
\[\Bigl||y+u|-\bigl|u^2+y^2-\tfrac13\bigr|\Bigr|\le\tfrac16.\]
<p style="text-align: justify;"><b>Γιατί βγαίνουν δακτύλιοι;</b> Η σχέση \(\bigl||p|-|q|\bigr|\le\tfrac16\) σημαίνει ότι ένας τουλάχιστον από τους αριθμούς \(q-p\), \(q+p\) βρίσκεται από \(-\tfrac16\) ως \(\tfrac16\). Με \(p=y+u\) και \(q=u^2+y^2-\tfrac13\) παίρνουμε</p>
\[\tfrac23\le\left(u\mp\tfrac12\right)^2+\left(y\mp\tfrac12\right)^2\le 1,\]
<p style="text-align: justify;">όπου τα δύο πρόσημα είναι τα ίδια. Οι απόλυτες τιμές στο \(u\) «διπλώνουν» τον άξονα \(x\) και πολλαπλασιάζουν τον κάθε δακτύλιο. Τα κέντρα των πέντε δακτυλίων είναι τα \((-2,\tfrac12)\), \((0,\tfrac12)\), \((2,\tfrac12)\), \((-1,-\tfrac12)\) και \((1,-\tfrac12)\). Ο καθένας έχει εξωτερική ακτίνα \(1\) και εσωτερική \(\sqrt{2/3}\approx 0{,}816\).</p>
</div>
```
Evidence: Desmos state (curl -H «Accept: application/json» https://www.desmos.com/calculator/2uoveongri): latex \left|\left|y+\left|\left|x\right|-1\right|-\frac{1}{2}\right|-\left|(...)^{2}+y^{2}-\frac{1}{3}\right|\right|\le\frac{1}{6}. un1C_calc.py line «55»: on a 1401×801 grid the inequality and the union of the five rings agree at every point (0 mismatches).

OLD:
```
Click here:&nbsp;<a href="https://www.desmos.com/calculator/2uoveongri">Olympic Rings</a>
```
NEW:
```
Το γράφημα στο Desmos: <a href="https://www.desmos.com/calculator/2uoveongri">Olympic Rings</a>
```
Evidence: Translation; link alive (200).

## 58 — Chinese postman problem (βίντεο)
OLD:
```
width:100%;"></iframe></div></div>
```
NEW:
```
width:100%;"></iframe></div></div>
<div style="text-align: justify;">
<p style="text-align: justify;"><b>Το πρόβλημα του Κινέζου ταχυδρόμου</b> ζητά την πιο σύντομη κλειστή διαδρομή που περνά τουλάχιστον μία φορά από κάθε δρόμο ενός δικτύου και επιστρέφει στην αφετηρία. Το μελέτησε το 1960 ο Κινέζος μαθηματικός Meigu Guan. Σε έναν συνεκτικό γράφο όπου σε κάθε κορυφή συναντιούνται άρτιοι σε πλήθος δρόμοι, αρκεί να περάσουμε από κάθε δρόμο μία φορά (κύκλος Euler). Διαφορετικά, ενώνουμε ανά δύο τις κορυφές με περιττό πλήθος δρόμων, με το μικρότερο δυνατό συνολικό μήκος, και τα τμήματα αυτά τα διανύουμε ξανά.</p>
<p style="text-align: justify;"><b>Παράδειγμα:</b> σε ορθογώνιο ABCD με πλευρές \(3\) και \(4\) και δρόμο τη διαγώνιο AC, μήκους \(5\), όλοι οι δρόμοι έχουν μήκος \(2\cdot 3+2\cdot 4+5=19\). Περιττές κορυφές είναι μόνο οι A και C, με απόσταση \(5\), άρα η συντομότερη διαδρομή έχει μήκος \(19+5=24\).</p>
<p style="text-align: justify;">Το βίντεο «Chinese Postman problem / Route Inspection Problem (Decision Maths 1)» είναι από το κανάλι HEGARTYMATHS, στα αγγλικά.</p>
</div>
```
Evidence: https://en.wikipedia.org/w/index.php?title=Chinese_postman_problem&action=raw «to find a shortest closed path or circuit that visits every edge of an (connected) undirected graph at least once … originally studied by the Chinese mathematician Meigu Guan in 1960»; oembed 200, title and channel as quoted; example checked with networkx (line «58»: total 19, odd vertices A, C, distance 5).

## 59 — A4273B διαιρετός με το 72
OLD:
```
alt="Math Olympiads for Elementary and Middle Schools (MOEMS) - Problem of the Week (12/26/22)"/></p>
```
NEW:
```
alt="Κάρτα με την εκφώνηση: ο εξαψήφιος A4273B διαιρείται με το 72, ποια είναι τα ψηφία A και B;"/></p>
<div style="text-align: justify;">
<p style="text-align: justify;">Στον εξαψήφιο αριθμό \(\overline{A4273B}\) τα \(A\) και \(B\) είναι ψηφία. Ο αριθμός διαιρείται ακριβώς με το \(72\). Ποια είναι τα ψηφία \(A\) και \(B\);</p>
<p style="text-align: justify;">Πηγή: Math Olympiads for Elementary and Middle Schools (MOEMS), κάρτα της 26ης Δεκεμβρίου 2022.</p>
<details><summary>Απάντηση</summary><p style="text-align: justify;">Επειδή \(72=8\cdot 9\) και οι \(8\), \(9\) δεν έχουν κοινό διαιρέτη μεγαλύτερο του \(1\), ο αριθμός πρέπει να διαιρείται και με το \(8\) και με το \(9\).</p><p style="text-align: justify;">Με το \(8\): αρκεί να διαιρείται ο αριθμός των τριών τελευταίων ψηφίων, \(\overline{73B}\). Από το \(730\) ως το \(739\) μόνο το \(736=8\cdot 92\) είναι πολλαπλάσιο του \(8\), άρα \(B=6\).</p><p style="text-align: justify;">Με το \(9\): το άθροισμα των ψηφίων είναι \(A+4+2+7+3+6=A+22\) και πρέπει να είναι πολλαπλάσιο του \(9\), άρα \(A=5\).</p><p style="text-align: justify;">Πράγματι \(542736=72\cdot 7538\).</p></details>
</div>
```
Evidence: un1C_calc.py line «59»: brute force gives the single solution A=5, B=6, 542736/72 = 7538. Text of the card read in 59_00.jpg.

## 62 — Εδιμβούργο–Λονδίνο
OLD:
```
alt="Problem of the week: Edinburgh to London"/></a></div>
```
NEW:
```
alt="Τρένο ανάμεσα σε δύο πινακίδες: «London 150 miles» και «Edinburgh 250 miles»"/></a></div>
<div style="text-align: justify;">
<p style="text-align: justify;">Ταξιδεύοντας με τρένο από το Εδιμβούργο στο Λονδίνο, πέρασα μια πινακίδα που έγραφε «Λονδίνο \(150\) μίλια». Αφού διανύσαμε άλλα \(7\) μίλια, πέρασα μια δεύτερη πινακίδα που έγραφε «Εδιμβούργο \(250\) μίλια». Πόσο απέχει το Εδιμβούργο από το Λονδίνο;</p>
<p style="text-align: justify;">(Junior Mathematical Challenge, 2006)</p>
<details><summary>Απάντηση</summary><p style="text-align: justify;">Στη δεύτερη πινακίδα απομένουν ως το Λονδίνο \(150-7=143\) μίλια, ενώ από το Εδιμβούργο έχουμε ήδη διανύσει \(250\). Η απόσταση είναι \(250+143=393\) μίλια.</p></details>
</div>
```
Evidence: un1C_calc.py line «62»: 150 − 7 + 250 = 393. Statement read in 62_00.jpg.

## 63 — 2005 σοκολάτες Saturn
OLD:
```
alt="Problem of the Week: Saturn"/></a></div>
```
NEW:
```
alt="Σοκολάτα Saturn και η ερώτηση πόσα κουτιά των 5 ή των 12 χρειάζονται για 2005 σοκολάτες"/></a></div>
<div style="text-align: justify;">
<p style="text-align: justify;">Οι σοκολάτες <i>Saturn</i> συσκευάζονται σε κουτιά των \(5\) ή σε κουτιά των \(12\). Ποιος είναι ο μικρότερος αριθμός γεμάτων κουτιών που χρειάζονται για να συσκευαστούν ακριβώς \(2005\) σοκολάτες;</p>
<p style="text-align: justify;">(Junior Mathematical Challenge, 2005)</p>
<details><summary>Απάντηση</summary><p style="text-align: justify;">Θέλουμε όσο γίνεται περισσότερα μεγάλα κουτιά. Αν πάρουμε \(a\) κουτιά των \(5\) και \(b\) κουτιά των \(12\), τότε \(5a+12b=2005\). Το \(12b=2005-5a\) είναι πολλαπλάσιο του \(5\), άρα και ο \(b\) είναι πολλαπλάσιο του \(5\).</p><p style="text-align: justify;">Αφού \(12b\le 2005\), έχουμε \(b\le 167\), οπότε ο μεγαλύτερος δυνατός είναι \(b=165\). Τότε \(12\cdot 165=1980\) και μένουν \(25\) σοκολάτες, δηλαδή \(a=5\). Χρειάζονται \(165+5=170\) κουτιά.</p></details>
</div>
```
Evidence: un1C_calc.py line «63»: minimum (170, a=5, b=165) among all 34 solutions. Statement read in 63_00.jpg.

## 65 — Putnam 1993 A1
OLD:
```
alt="Problem A1, Putnam 1993"
```
NEW:
```
alt="Η καμπύλη y = 2x − 3x³ στο πρώτο τεταρτημόριο, η ευθεία y = c και δύο σκιασμένες περιοχές"
```
Evidence: Alt text describes the picture.

OLD:
```
<div style="text-align: justify;">The horizontal line $y = c$ intersects the curve $y = 2x−3x^3$ in the first quadrant as in the figure. Find, with proof, c so that the areas of the two shaded regions are equal.</div>
```
NEW:
```
<div style="text-align: justify;">
<p style="text-align: justify;">Η οριζόντια ευθεία $y=c$ τέμνει την καμπύλη $y=2x-3x^3$ στο πρώτο τεταρτημόριο, όπως στο σχήμα. Να βρείτε, με απόδειξη, το $c$ ώστε τα εμβαδά των δύο σκιασμένων περιοχών να είναι ίσα.</p>
<p style="text-align: justify;">(Διαγωνισμός William Lowell Putnam 1993, πρόβλημα A1)</p>
<details><summary>Απάντηση</summary><p style="text-align: justify;">Έστω $q$ η τετμημένη του δεύτερου σημείου τομής, άρα $c=2q-3q^3$. Η αριστερή περιοχή είναι κάτω από την ευθεία και πάνω από την καμπύλη, η δεξιά το αντίστροφο. Τα εμβαδά είναι ίσα ακριβώς όταν</p>$$\int_0^q\left(2x-3x^3-c\right)dx=0.$$<p style="text-align: justify;">Δηλαδή $q^2-\frac34q^4=cq$, οπότε $q-\frac34q^3=c$. Εξισώνουμε με το $c=2q-3q^3$:</p>$$\frac94q^3=q\quad\Rightarrow\quad q=\frac23.$$<p style="text-align: justify;">Άρα $c=\frac43-\frac89=\frac49$. Η ευθεία τέμνει την καμπύλη για $x\approx 0{,}244$ και $x=\frac23$, και τα δύο εμβαδά είναι περίπου $0{,}0516$.</p></details>
</div>
```
Evidence: Statement as in https://kskedlaya.org/putnam-archive/1993.pdf, translated. un1C_calc.py line «65»: c=4/9, q=2/3; roots 0.244016935856292 and 0.6666…; both areas 0.0515668461264172.

## 68 — σφαιρικό ζάρι
OLD:
```
<b>έξι ίσα (συγκεκριμένα, congruent) σφαιρικά καπάκια</b>
```
NEW:
```
<b>έξι ίσα σφαιρικά τμήματα («καπάκια»)</b>
```
Evidence: English word left in the Greek text.

OLD:
```
      \frac{\text{(εμβαδόν των 6 εδρών)}}{\text{(συνολικό εμβαδόν επιφάνειας του ζαριού)}}.
    \]
  </p>
```
NEW:
```
      \frac{\text{εμβαδόν των 6 εδρών}}{\text{συνολικό εμβαδόν του ζαριού}}.
    \]
  </p>
  <details><summary>Απάντηση</summary>
  <p>Έστω ότι η σφαίρα έχει ακτίνα \(1\) και ότι τα επίπεδα των εδρών απέχουν \(d\) από το κέντρο. Δύο γειτονικές έδρες βρίσκονται σε κάθετα επίπεδα και εφάπτονται όταν η ακτίνα της έδρας είναι ίση με \(d\). Άρα \(d^2+d^2=1\), δηλαδή \(d=\frac{1}{\sqrt2}\).</p>
  <p>Οι έξι έδρες έχουν εμβαδόν \(6\cdot\frac{\pi}{2}=3\pi\). Κάθε τμήμα που κόβεται έχει ύψος \(1-d\) και σφαιρική επιφάνεια \(2\pi(1-d)\), οπότε από τη σφαίρα μένουν</p>
  \[4\pi-12\pi\left(1-\tfrac{1}{\sqrt2}\right)=\left(6\sqrt2-8\right)\pi.\]
  <p>Το συνολικό εμβαδόν του ζαριού είναι \(\left(6\sqrt2-5\right)\pi\) και ο λόγος</p>
  \[\frac{3}{6\sqrt2-5}=\frac{18\sqrt2+15}{47}\approx 0{,}861.\]
  </details>
```
Evidence: un1C_calc.py line «68»: (30π+36√2π)/(94π) = (18√2+15)/47 = 0.8607626409; Monte Carlo with 4·10⁶ points on the sphere 0.86084. Shorter words in the fraction so that it fits 390 px.

OLD:
```
      \frac{\text{area of the 6 faces}}{\text{total surface area of the die}}\,?
    \]
  </p>
```
NEW:
```
      \frac{\text{area of the 6 faces}}{\text{total surface area of the die}}\,?
    \]
  </p>
  <details><summary>Answer</summary>
  <p>Let the sphere have radius \(1\) and let the face planes be at distance \(d\) from the centre. Adjacent faces lie in perpendicular planes and touch when the radius of a face equals \(d\). Hence \(d^2+d^2=1\), so \(d=\frac{1}{\sqrt2}\).</p>
  <p>The six faces have area \(6\cdot\frac{\pi}{2}=3\pi\). Each removed cap has curved area \(2\pi(1-d)\), so the remaining part of the sphere has area \(4\pi-12\pi(1-d)=(6\sqrt2-8)\pi\). The ratio is</p>
  \[\frac{3}{6\sqrt2-5}=\frac{18\sqrt2+15}{47}\approx 0.861.\]
  </details>
```
Evidence: Same computation as above.

OLD:
```
alt="Unusual die made from a sphere by cutting six congruent caps, creating six circular faces tangent to adjacent faces."
```
NEW:
```
alt="Σφαίρα κομμένη με έξι επίπεδα μέσα σε κύβο: έξι κυκλικές έδρες που εφάπτονται μεταξύ τους"
```
Evidence: Greek alt text; the picture (68_00.jpg) agrees with the statement.

OLD:
```
height="520" src=
```
NEW:
```
style="height:auto;max-width:100%;" src=
```
Evidence: Fixed size 508×520 is wider than a phone screen (scroll width 557 px at 390 px in Chromium); with this style the picture shrinks.

OLD:
```
style="margin-left: 1em; margin-right: 1em;"
```
NEW:
```
style="display:block;"
```
Evidence: Side margins push the picture past the edge of a 390 px screen.

## 69 — εμβαδόν με τεταρτοκύκλια
OLD:
```
alt="Find area"/></a></div>
```
NEW:
```
alt="Τετράγωνο χωρισμένο σε 9 ίσα τετράγωνα πλευράς 2 και σκιασμένο σχήμα που ορίζουν τέσσερα τεταρτοκύκλια"/></a></div>
<div style="text-align: justify;">
<p style="text-align: justify;">Ένα τετράγωνο χωρίζεται σε \(9\) ίσα τετράγωνα πλευράς \(2\). Το σκιασμένο σχήμα ορίζεται από τέσσερα τεταρτοκύκλια με ακτίνες \(2\), \(4\), \(4\) και \(6\). Με αρχή την κάτω αριστερή κορυφή του μεγάλου τετραγώνου, τα τόξα είναι:</p>
<ul><li>από το \((0,0)\) στο \((4,4)\), με κέντρο \((4,0)\) και ακτίνα \(4\)</li><li>από το \((2,2)\) στο \((4,4)\), με κέντρο \((4,2)\) και ακτίνα \(2\)</li><li>από το \((2,2)\) στο \((6,6)\), με κέντρο \((2,6)\) και ακτίνα \(4\)</li><li>από το \((0,0)\) στο \((6,6)\), με κέντρο \((0,6)\) και ακτίνα \(6\)</li></ul>
<p style="text-align: justify;">Να βρεθεί το εμβαδόν του σκιασμένου σχήματος.</p>
<details><summary>Απάντηση</summary><p style="text-align: justify;">Υπολογίζουμε το εμβαδόν ανάμεσα σε κάθε τόξο και στην κάτω πλευρά του τετραγώνου, με τη σειρά που δόθηκαν τα τόξα:</p><ul><li>τεταρτοκύκλιο ακτίνας \(4\): \(4\pi\)</li><li>ορθογώνιο \(2\times 2\) και πάνω του τεταρτοκύκλιο ακτίνας \(2\): \(4+\pi\)</li><li>ορθογώνιο \(4\times 6\) χωρίς τεταρτοκύκλιο ακτίνας \(4\): \(24-4\pi\)</li><li>τετράγωνο \(6\times 6\) χωρίς τεταρτοκύκλιο ακτίνας \(6\): \(36-9\pi\)</li></ul><p style="text-align: justify;">Το πρώτο και το τρίτο τόξο είναι πάνω όρια του σχήματος, το δεύτερο και το τέταρτο κάτω όρια. Άρα</p>\[\begin{aligned}E&=4\pi-(4+\pi)+(24-4\pi)\\&\quad-(36-9\pi)\\&=8\pi-16\approx 9{,}13.\end{aligned}\]</details>
</div>
```
Evidence: Arcs read from 69_00.jpg and checked at the grid lines (at x=2 the upper arc is at 3.46 = √12, at x=4 the arcs are at 2.52 ≈ 6−√12 and 1.55 ≈ 6−√20). un1C_calc.py line «69»: numerical integral 9.13274122871835 = 8π − 16.

## 71 — Crux 50(5)
OLD:
```
<ul><li>MathemAttic: Problems - Solutions</li><li>Problem Solving Vignettes</li><li>Olympiad Corner: Problems - Solutions</li><li>Gregarious and Reclusive Triples</li></ul>
```
NEW:
```
<p style="text-align: justify;">Το τεύχος 5 του 50ού τόμου (Μάιος 2024) του <i>Crux Mathematicorum</i>, του περιοδικού επίλυσης προβλημάτων της Μαθηματικής Εταιρείας του Καναδά (Canadian Mathematical Society). Απευθύνεται σε μαθητές δευτεροβάθμιας εκπαίδευσης και προπτυχιακούς φοιτητές, και διατίθεται δωρεάν. Το αρχείο PDF έχει 61 σελίδες, στα αγγλικά. Περιέχει:</p><ul><li>MathemAttic: τα προβλήματα MA271–MA275 και οι λύσεις των MA246–MA250</li><li>Problem Solving Vignettes, αρ. 32 (Shawn Godin)</li><li>Olympiad Corner: τα προβλήματα OC681–OC685 και οι λύσεις των OC656–OC660</li><li>Gregarious and Reclusive Triples, μέρος B (Ed Barbeau)</li><li>Reading a Math Book, αρ. 3 (Yagub Aliyev)</li><li>τα προβλήματα 4941–4950 και οι λύσεις των 4891–4900</li></ul>
```
Evidence: Contents page of https://cms.math.ca/wp-content/uploads/2024/05/Wholeissue_50_5.pdf (200, 61 pages): «219 Problems: MA271–MA275 … 244 Gregarious and Reclusive Triples: Part B Ed Barbeau, 248 Reading a Math Book: No. 3 Yagub Aliyev, 255 Problems: 4941–4950, 260 Solutions: 4891–4900»; «problem-solving journal at the secondary and university undergraduate levels, published online by the Canadian Mathematical Society».

OLD:
```
alt="Crux Mathematicorum Vol. 50, No. 5"
```
NEW:
```
alt="Εξώφυλλο του Crux Mathematicorum, τόμος 50, τεύχος 5, Μάιος 2024, με βόρειο σέλας πάνω από δάσος"
```
Evidence: Alt text.

OLD:
```
Click <a href="https://cms.math.ca/wp-content/uploads/2024/05/Wholeissue_50_5.pdf">here</a>.
```
NEW:
```
<a href="https://cms.math.ca/wp-content/uploads/2024/05/Wholeissue_50_5.pdf">Το τεύχος σε PDF</a>.
```
Evidence: Translation; link alive.

## 72 — Crux 49(9)
OLD:
```
alt="Crux Mathematicorum, Volume 49, Novenber 2023 (pdf)"
```
NEW:
```
alt="Εξώφυλλο του Crux Mathematicorum, τόμος 49, τεύχος 9, Νοέμβριος 2023"
```
Evidence: Typo «Novenber»; Greek alt text.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<div style="text-align: justify;">
<p style="text-align: justify;">Το τεύχος 9 του 49ου τόμου (Νοέμβριος 2023) του <i>Crux Mathematicorum</i>, του περιοδικού επίλυσης προβλημάτων της Μαθηματικής Εταιρείας του Καναδά (Canadian Mathematical Society). Απευθύνεται σε μαθητές δευτεροβάθμιας εκπαίδευσης και προπτυχιακούς φοιτητές, και διατίθεται δωρεάν. Το αρχείο PDF έχει 55 σελίδες, στα αγγλικά. Περιέχει:</p>
<ul><li>MathemAttic: τα προβλήματα MA241–MA245 και οι λύσεις των MA216–MA220</li><li>Problem Solving Vignettes, αρ. 29 (Shawn Godin)</li><li>Olympiad Corner: τα προβλήματα OC651–OC655 και οι λύσεις των OC626–OC630</li><li>Focus On…, αρ. 58: το τελευταίο κείμενο της στήλης που έγραφε ο Michel Bataille από τον Μάρτιο του 2012</li><li>τα προβλήματα 4881–4890 και οι λύσεις των 4831–4840</li></ul>
<p style="text-align: justify;"><a href="https://cms.math.ca/wp-content/uploads/2023/11/Wholeissue_49_9_2.pdf">Το τεύχος σε PDF</a>.</p>
</div>
```
Evidence: Contents page of https://cms.math.ca/wp-content/uploads/2023/11/Wholeissue_49_9_2.pdf (200, 55 pages): «462 Problems: MA241–MA245, 466 Solutions: MA216–MA220, 470 Problem Solving Vignettes: No. 29, 475 Problems: OC651–OC655, 477 Solutions: OC626–OC630, 482 Focus On . . . : No. 58 Michel Bataille, 490 Problems: 4881–4890, 495 Solutions: 4831–4840»; editorial «the last edition of the column Focus On... that has been led by Michel Bataille since March of 2012».

## 74 — επιστήμη, τέχνη, wonder
OLD:
```
style="margin-left: -100em; margin-right: -100em;"
```
NEW:
```
style="margin-left: 1em; margin-right: 1em;"
```
Evidence: Negative margins of 100em, left over from an old template, can push the picture off the page.

OLD:
```
alt="▪ wonder"/></a></div>
```
NEW:
```
alt="Διάγραμμα Venn: ο κύκλος science με ολοκληρώματα, ο κύκλος art με χρώματα και η τομή τους με τη λέξη wonder"/></a></div>
<div style="text-align: justify;">
<p style="text-align: justify;">Ένα διάγραμμα Venn με δύο σύνολα: την επιστήμη (science), γεμάτη ολοκληρώματα, και την τέχνη (art), γεμάτη χρώματα. Στην τομή τους βρίσκεται η λέξη <i>wonder</i>, που στα ελληνικά αποδίδεται ως «θαυμασμός» αλλά και «απορία»:</p>
\[\text{επιστήμη}\cap\text{τέχνη}=\text{θαυμασμός}.\]
<p style="text-align: justify;">Οι τύποι στον αριστερό κύκλο δεν είναι τυχαίοι. Είναι τα βήματα για τον υπολογισμό, με το θεώρημα των υπολοίπων, του ολοκληρώματος</p>
\[\int_{-\infty}^{\infty}\frac{k}{k^2+\mu^2}\,e^{ikr}\,dk=\pi i\,e^{-\mu r},\]
<p style="text-align: justify;">όπου \(\mu\) και \(r\) είναι θετικοί αριθμοί.</p>
</div>
```
Evidence: 74_00.jpg enlarged: lines k/((k+iμ)(k−iμ)) e^{ikr}dk = 2πi·iμe…/…, last line «= πie^{−…». un1C_calc.py line «74»: for μ=1.3, r=0.7 the imaginary part 2∫₀^∞ k sin(kr)/(k²+μ²)dk = 1.264567145116 = πe^{−μr} (real part vanishes, odd integrand).

## TITLE 52: Το 2023 με τους αριθμούς από το 1 ως το 10, τον καθένα ακριβώς μία φορά
## TITLE 53: Προβλήματα μαθηματικών και φυσικής του περιοδικού KöMaL, σχολικό έτος 2007/2008
## TITLE 54: Προβλήματα μαθηματικών και φυσικής του περιοδικού KöMaL, σχολικό έτος 2011/2012
## TITLE 55: Οι πέντε ολυμπιακοί δακτύλιοι με μία μόνο ανισότητα στο Desmos
## TITLE 58: Το πρόβλημα του Κινέζου ταχυδρόμου: Συντομότερη διαδρομή από όλους τους δρόμους
## TITLE 59: Ο εξαψήφιος A4273B διαιρείται με το 72: Ποια είναι τα ψηφία A και B; (MOEMS)
## TITLE 62: Πόσο απέχει το Εδιμβούργο από το Λονδίνο; Δύο πινακίδες και ένα τρένο (JMC 2006)
## TITLE 63: Πόσα κουτιά των 5 ή των 12 χρειάζονται το λιγότερο για 2005 σοκολάτες; (JMC 2005)
## TITLE 65: Για ποιο c η y = c ορίζει ίσα εμβαδά με την y = 2x − 3x³; (Putnam 1993, A1)
## TITLE 68: Ζάρι από σφαίρα με έξι εφαπτόμενες κυκλικές έδρες: Βρείτε τον λόγο των εμβαδών
## TITLE 69: Εμβαδόν σχήματος ανάμεσα σε τέσσερα τεταρτοκύκλια, μέσα σε πλέγμα 3 × 3
## TITLE 71: Crux Mathematicorum, Μάιος 2024 (τόμος 50, τεύχος 5): Τα περιεχόμενα και το PDF
## TITLE 72: Crux Mathematicorum, Νοέμβριος 2023 (τόμος 49, τεύχος 9): Περιεχόμενα και PDF
## TITLE 74: Επιστήμη, τέχνη και θαυμασμός σε ένα διάγραμμα Venn με ολοκληρώματα και χρώματα

## IMG 74: keep
Venn diagram science – wonder – art; the integrals in the left circle are cut by the edge but correct as far as they can be read.

## IMG 68: keep
The picture shows the sphere inside the wire cube, the six circles touch as in the statement.

## UNVERIFIED
- 74: the creator of the picture is not named in it; not searched further.

## NOTES
- spacemath.gsfc.nasa.gov: the Wayback Machine has a 200 copy of the main page from 6 May 2026, so the host went off recently and might return. 36 live posts of the blog link to it (label «SPACE MATH @ NASA» and others), un1#49 among them. One decision for all of them is better than deleting two now; the coordinator may want to test the host once more before deletion.
- 54: the link «Problems in Physics», December 2011, had the month code 20112 instead of 201112 (corrected).
- 56: the answer of IMO 2024/6 is c = 2.
- 60, 61, 63, 64: checked answers 240/7, 3 + √69/3, 170, 360.
- 68: the language buttons and the script are right (el/en, both blocks exist); both versions got the answer.
- 73: also a duplicate in subject, but DEADLINK is enough.
- Other Crux archive copies outside the batch, for the group that has them: 969024436666373850 (305 KB), 2570551803852973110 (864 KB), 6038833423751918623 and 3884848906360641062 are the same subject as 2137594640089427320.
- 807657408703148925 («A Circle Bitangent to a Parabola») links its solution to the same dead site people.missouristate.edu/lesreid.
- Pairs with the same «Problem of the week» card in bare live posts outside the batch (seen in the pictures): 1320571851360627712 = 2262236002078670017; 1546355729039457082 = 2732443115424286773; 1701836414076741109 = 2461983282537336062; 2159302715123404647 = 838941824507279305; 295177320803531483 = 5188921641346419373; 3184255330122683358 = 4733819694096910565; 3872888494028970038 = 7438583723769018120; 4469644594079469562 = 5024576187811505908; 5255459809163995842 = 7835944844570141352; 530359987479930162 = 4239539361365371227; 90885160838417892 = 9023286387501417523; 1226617922346081023 = 7801449605554394197.

## LABELS
- 52: Αριθμοί
- 53: Μαθηματικοί διαγωνισμοί
- 54: Μαθηματικοί διαγωνισμοί
- 55: Ανισότητες | Κύκλος | Αναλυτική Γεωμετρία
- 58: Γράφοι | Video
- 59: Θεωρία Αριθμών | Μαθηματικοί διαγωνισμοί
- 62: Problem of the week | Γρίφοι | Μαθηματικοί διαγωνισμοί
- 63: Problem of the week | Γρίφοι | Μαθηματικοί διαγωνισμοί
- 65: Μαθηματικοί διαγωνισμοί | Ολοκληρώματα | εμβαδόν
- 68: Στερεομετρία | εμβαδόν
- 69: Γεωμετρία | εμβαδόν | Κύκλος
- 71: Μαθηματικά περιοδικά
- 72: Μαθηματικά περιοδικά
- 74: Τέχνη και Μαθηματικά | Σύνολα

## DESC
- 52: Ευχετήρια κάρτα που γράφει το 2023 με τους αριθμούς 1 έως 10, από μία φορά τον καθένα, και ο έλεγχος των πράξεων βήμα βήμα.
- 53: Τα προβλήματα μαθηματικών και φυσικής του ουγγρικού περιοδικού KöMaL στα αγγλικά, ανά μήνα, από τον Σεπτέμβριο του 2007 ως τον Μάιο του 2008.
- 54: Τα προβλήματα μαθηματικών και φυσικής του ουγγρικού περιοδικού KöMaL στα αγγλικά, ανά μήνα, από τον Σεπτέμβριο του 2011 ως τον Μάιο του 2012.
- 55: Μία ανισότητα με απόλυτες τιμές σχεδιάζει και τους πέντε ολυμπιακούς δακτυλίους στο Desmos. Εξηγείται γιατί προκύπτουν πέντε ίσοι δακτύλιοι.
- 58: Πώς βρίσκουμε τη συντομότερη κλειστή διαδρομή που περνά από κάθε δρόμο ενός δικτύου, με αριθμητικό παράδειγμα και βίντεο στα αγγλικά.
- 59: Ο εξαψήφιος αριθμός A4273B διαιρείται ακριβώς με το 72. Ζητούνται τα ψηφία A και B, με λύση από τα κριτήρια διαιρετότητας του 8 και του 9.
- 62: Μια πινακίδα γράφει «Λονδίνο 150 μίλια» και 7 μίλια μετά μια άλλη «Εδιμβούργο 250 μίλια». Πόσο απέχουν οι δύο πόλεις;
- 63: Σοκολάτες συσκευάζονται σε κουτιά των 5 ή των 12. Ποιος είναι ο μικρότερος αριθμός γεμάτων κουτιών για ακριβώς 2005 σοκολάτες;
- 65: Η ευθεία y = c τέμνει την καμπύλη y = 2x − 3x³ και ορίζει δύο περιοχές. Για ποιο c έχουν ίσα εμβαδά; Πρόβλημα Putnam 1993 με λύση.
- 68: Από μια σφαίρα κόβουμε έξι ίσα τμήματα ώστε οι κυκλικές έδρες να εφάπτονται. Ποιο μέρος της επιφάνειας του ζαριού είναι οι έδρες;
- 69: Τέσσερα τεταρτοκύκλια με ακτίνες 2, 4, 4 και 6 ορίζουν ένα σχήμα μέσα σε τετράγωνο πλευράς 6. Ζητείται το εμβαδόν του, με αναλυτική λύση.
- 71: Τα περιεχόμενα του τεύχους Μαΐου 2024 του καναδικού περιοδικού προβλημάτων Crux Mathematicorum και ο σύνδεσμος για το PDF.
- 72: Τα περιεχόμενα του τεύχους Νοεμβρίου 2023 του καναδικού περιοδικού προβλημάτων Crux Mathematicorum και ο σύνδεσμος για το PDF.
- 74: Σε ένα διάγραμμα Venn η τομή της επιστήμης και της τέχνης είναι ο θαυμασμός. Ποιο ολοκλήρωμα κρύβουν οι τύποι του αριστερού κύκλου.
