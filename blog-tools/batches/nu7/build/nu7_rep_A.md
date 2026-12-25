## 0 — Πρόσθεση κλασμάτων με τον λάθος τρόπο: Επτά παραστ
OLD:
```
alt="Άθροισμα κλασμάτων"/></a></div>
```
NEW:
```
alt="Άθροισμα κλασμάτων"/></a></div>
<div style="text-align: justify;">Στις επτά παραστάσεις της εικόνας, αν κάνουμε τις πράξεις χωριστά στους αριθμητές και χωριστά στους παρονομαστές, προκύπτει το σωστό αποτέλεσμα:</div>
<div>$$\begin{aligned}\frac{1}{2}+\frac{13}{30}-\frac{7}{20}&=\frac{1+13-7}{2+30-20}=\frac{7}{12}\\[4pt] \frac{1}{3}+\frac{13}{45}-\frac{7}{30}&=\frac{1+13-7}{3+45-30}=\frac{7}{18}\\[4pt] \frac{2}{3}+\frac{23}{42}-\frac{18}{35}&=\frac{2+23-18}{3+42-35}=\frac{7}{10}\\[4pt] \frac{2}{5}+\frac{13}{30}-\frac{10}{21}&=\frac{2+13-10}{5+30-21}=\frac{5}{14}\\[4pt] \frac{3}{5}+\frac{17}{30}-\frac{11}{21}&=\frac{3+17-11}{5+30-21}=\frac{9}{14}\\[4pt] \frac{7}{24}+\frac{7}{40}-\frac{13}{60}&=\frac{7+7-13}{24+40-60}=\frac{1}{4}\\[4pt] \frac{17}{28}+\frac{26}{35}-\frac{41}{60}&=\frac{17+26-41}{28+35-60}=\frac{2}{3}\end{aligned}$$</div>
<div style="text-align: justify;">Πρόκειται για συμπτώσεις με ειδικά διαλεγμένα κλάσματα και όχι για γενικό κανόνα: για παράδειγμα, $\frac12+\frac12=1$, ενώ $\frac{1+1}{2+2}=\frac12$.</div>
```
Evidence: nu7A_calc.py (python Fractions): all 7 rows, true value = 'wrong-way' value = printed result (7/12, 7/18, 7/10, 5/14, 9/14, 1/4, 2/3).

## 1 — Ο αριθμός 0588235294117647: Κυκλική μετάθεση ψηφίω
OLD:
```
με άλλους αριθμούς, παρατηρήστε πώς δίνει αριθμούς με την ίδια σειρά αλλά με διαφορετικό σημείο εκκίνησης.
```
NEW:
```
με τους αριθμούς από το $1$ έως το $16$ και γράψουμε κάθε γινόμενο με $16$ ψηφία (με ένα $0$ μπροστά, όπου χρειάζεται), παίρνουμε τα ίδια ψηφία με την ίδια κυκλική σειρά αλλά με διαφορετικό σημείο εκκίνησης.
```
Evidence: nu7A_calc.py: all 16 image lines True, each product a rotation of 0588235294117647; 588235294117647/(10^16-1) = 1/17; x17 = 9999999999999999.

OLD:
```
alt="Αριθμός $588235294117647$"/></a></div>
```
NEW:
```
alt="Πολλαπλάσια του αριθμού 0588235294117647 από το 1 έως το 16"/></a></div>
<div>$$\begin{aligned}0588235294117647\times 1&=0588235294117647\\ 0588235294117647\times 10&=5882352941176470\\ 0588235294117647\times 15&=8823529411764705\\ 0588235294117647\times 14&=8235294117647058\\ 0588235294117647\times 4&=2352941176470588\\ 0588235294117647\times 6&=3529411764705882\\ 0588235294117647\times 9&=5294117647058823\\ 0588235294117647\times 5&=2941176470588235\\ 0588235294117647\times 16&=9411764705882352\\ 0588235294117647\times 7&=4117647058823529\\ 0588235294117647\times 2&=1176470588235294\\ 0588235294117647\times 3&=1764705882352941\\ 0588235294117647\times 13&=7647058823529411\\ 0588235294117647\times 11&=6470588235294117\\ 0588235294117647\times 8&=4705882352941176\\ 0588235294117647\times 12&=7058823529411764\end{aligned}$$</div>
```
Evidence: nu7A_calc.py: all 16 image lines True, each product a rotation of 0588235294117647; 588235294117647/(10^16-1) = 1/17; x17 = 9999999999999999.

OLD:
```
πρώτα ψηφία του αριθμού $588235294117647$ πηγαίνουν στο τέλος του αριθμού για να σχηματιστεί το γινόμενο!
```
NEW:
```
τα πρώτα ψηφία του $0588235294117647$ πηγαίνουν στο τέλος του αριθμού για να σχηματιστεί το γινόμενο! Αυτό συμβαίνει επειδή τα $16$ αυτά ψηφία είναι η περίοδος του $\frac{1}{17}=0{,}\overline{0588235294117647}$. Με το $17$ το μοτίβο σταματά: $0588235294117647\times 17=9999999999999999$.
```
Evidence: nu7A_calc.py: all 16 image lines True, each product a rotation of 0588235294117647; 588235294117647/(10^16-1) = 1/17; x17 = 9999999999999999.

## 2 — Γιατί πολλοί επιλέγουν το 37 όταν τους ζητούν έναν
OLD:
```
Όταν τους ζητείται από τους ανθρώπους να επιλέξουν έναν τυχαίο αριθμό, οι άνθρωποι συχνά
```
NEW:
```
Όταν ζητείται από τους ανθρώπους να επιλέξουν έναν τυχαίο αριθμό, συχνά
```
Evidence: Grammar (double subject/pronoun).

OLD:
```
είναι μια αρκετά κοινή επιλογή σε τέτοιες επιλογές.
```
NEW:
```
είναι μια αρκετά κοινή επιλογή.
```
Evidence: Text repetition; https://www.upworthy.com/pick-a-random-number-between-100-you-probably-chose-37-and-there-s-a-big-reason-for-that : "Veritasium surveyed 200,000 people, asking them to select a random number. The ones that came up most often were 7, 73, 77 and 37."; "the least-selected numbers were 90, followed by 30, 40, 70, 80, and 60".

OLD:
```
Για τον αριθμό 37 έχει καταγραφεί σε διάφορες ανεπίσημες έρευνες και ψυχολογικά πειράματα ότι όντως αυτό συμβαίνει. Αυτό μπορεί να εξηγηθεί από διάφορους λόγους:
```
NEW:
```
Αυτό έχει φανεί σε ανεπίσημες έρευνες. Πιθανές εξηγήσεις:
```
Evidence: No psychology experiment with 37 found (two searches); only informal survey. https://www.upworthy.com/pick-a-random-number-between-100-you-probably-chose-37-and-there-s-a-big-reason-for-that : "Veritasium surveyed 200,000 people, asking them to select a random number. The ones that came up most often were 7, 73, 77 and 37."; "the least-selected numbers were 90, followed by 30, 40, 70, 80, and 60".

OLD:
```
Αποφυγή άκρων: Οι άνθρωποι αποφεύγουν αριθμούς που θεωρούνται "πολύ προφανείς", όπως το 1, το 100, ή ακόμα και οι στρογγυλοί αριθμοί (π.χ. 50).
```
NEW:
```
Αποφυγή «προφανών» αριθμών: Οι στρογγυλοί αριθμοί (π.χ. 30, 40, 90) δεν φαίνονται αρκετά «τυχαίοι».
```
Evidence: https://www.upworthy.com/pick-a-random-number-between-100-you-probably-chose-37-and-there-s-a-big-reason-for-that : "Veritasium surveyed 200,000 people, asking them to select a random number. The ones that came up most often were 7, 73, 77 and 37."; "the least-selected numbers were 90, followed by 30, 40, 70, 80, and 60". The ranking is given only after 'Setting aside the extreme values and the number 50', so the source does not support that 1, 100 and 50 are avoided.

OLD:
```
Εσωτερική ισορροπία: Βρίσκεται κάπου στη μέση του φάσματος (1–100) χωρίς να είναι ακριβώς στο κέντρο.
```
NEW:
```
Θέση: Δεν βρίσκεται ούτε στα άκρα του διαστήματος 1–100 ούτε ακριβώς στο κέντρο.
```
Evidence: 37 is not in the middle of 1–100 (midpoint 50.5); vague wording softened.

OLD:
```
Υπάρχουν αρκετές μελέτες και πειράματα που εξετάζουν ποιοι αριθμοί επιλέγονται συνήθως από τους ανθρώπους όταν τους ζητείται να επιλέξουν έναν "τυχαίο αριθμό".
```
NEW:
```
Υπάρχουν μελέτες και έρευνες που εξετάζουν ποιους αριθμούς επιλέγουν συνήθως οι άνθρωποι.
```
Evidence: Softened; Kubovy & Psotka 1976, https://gwern.net/doc/psychology/cognitive-bias/1976-kubovy.pdf, abstract: "When asked to report the first digit that comes to mind, a predominant number (28.4%) of the respondents choose 7".

OLD:
```
Ένα μεγάλο ποσοστό ανθρώπων επιλέγει τον αριθμό 37, ειδικά όταν το εύρος είναι 1–100. Σε κάποια πειράματα, η επιλογή του 37 έφτανε μέχρι και το 30% των συμμετεχόντων.
```
NEW:
```
Σε διαδικτυακή έρευνα του καναλιού Veritasium (2024) με 200.000 συμμετέχοντες, ανάμεσα στους αριθμούς από το 1 έως το 100 που επιλέχθηκαν συχνότερα, αν εξαιρεθούν τα άκρα και λίγοι ειδικοί αριθμοί, ήταν οι 7, 37, 73 και 77.
```
Evidence: No source for 30%. https://www.upworthy.com/pick-a-random-number-between-100-you-probably-chose-37-and-there-s-a-big-reason-for-that : "Veritasium surveyed 200,000 people, asking them to select a random number. The ones that came up most often were 7, 73, 77 and 37."; "the least-selected numbers were 90, followed by 30, 40, 70, 80, and 60". Also https://tomrocksmaths.com/wp-content/uploads/2026/07/the-mystique-of-37-aditya-bhutoria-aditya-1.pdf: "In a study in March 2024, by Veritasium, 200,000 people were asked to 'enter a random number between 1 and 100.' Excluding the extremes, the most common answers were 37 and 73, followed by 7 and 77". Special numbers 42 and 69 were also dropped (search result for tech.onliner.by/2026/01/29/samoe-zagadochnoe-chislo).

OLD:
```
<b>Προτίμηση μονοψήφιων αριθμών</b>
```
NEW:
```
<b>Το 7 ως «πρώτο ψηφίο που έρχεται στο μυαλό»</b>
```
Evidence: Kubovy & Psotka 1976, https://gwern.net/doc/psychology/cognitive-bias/1976-kubovy.pdf, abstract: "When asked to report the first digit that comes to mind, a predominant number (28.4%) of the respondents choose 7".

OLD:
```
Οι άνθρωποι τείνουν να επιλέγουν μονοψήφιους αριθμούς δυσανάλογα συχνά, όπως τους αριθμούς 3, 7 και 9. Αυτοί οι αριθμοί φαίνονται "ξεχωριστοί" ή "καλότυχοι" για πολλούς.
```
NEW:
```
Σε μελέτη των Kubovy και Psotka (1976), όταν ζητήθηκε από τους συμμετέχοντες το πρώτο ψηφίο που τους έρχεται στο μυαλό, το 28,4% απάντησε 7.
```
Evidence: Kubovy & Psotka 1976, https://gwern.net/doc/psychology/cognitive-bias/1976-kubovy.pdf, abstract: "When asked to report the first digit that comes to mind, a predominant number (28.4%) of the respondents choose 7". The claim about 3, 7 and 9 within 1–100 has no source.

OLD:
```
Αριθμοί όπως το 10, 20, 50, 100 αποφεύγονται συχνά, επειδή θεωρούνται "προφανείς" και όχι αρκετά τυχαίοι.
```
NEW:
```
Στην ίδια έρευνα του Veritasium οι λιγότερο δημοφιλείς επιλογές ήταν το 90 και, στη συνέχεια, τα 30, 40, 70, 80 και 60.
```
Evidence: https://www.upworthy.com/pick-a-random-number-between-100-you-probably-chose-37-and-there-s-a-big-reason-for-that : "Veritasium surveyed 200,000 people, asking them to select a random number. The ones that came up most often were 7, 73, 77 and 37."; "the least-selected numbers were 90, followed by 30, 40, 70, 80, and 60".

OLD:
```
Παγκόσμιες έρευνες δείχνουν ότι ο αριθμός 7 είναι ο πιο αγαπημένος αριθμός για πολλούς ανθρώπους, κάτι που εξηγεί γιατί εμφανίζεται συχνά στις επιλογές. Αυτό συνδέεται με πολιτισμικούς και ψυχολογικούς παράγοντες.
```
NEW:
```
Σε διαδικτυακή ψηφοφορία του συγγραφέα Άλεξ Μπέλος (2014) για τον αγαπημένο αριθμό του κόσμου, το 7 βγήκε πρώτο. Αυτό ίσως σχετίζεται με το ότι εμφανίζεται συχνά και στις «τυχαίες» επιλογές.
```
Evidence: https://time.com/55279/world-favorite-number-alex-bellos (title: "Seven Is World's Favorite Number, Says Math Writer Alex Bellos"); Deccan Chronicle 9/4/2014 "'Seven' is world's favourite number: study". Online poll, not 'worldwide studies'.

OLD:
```
Σε κάποιες περιπτώσεις, όταν το εύρος είναι μεγαλύτερο (π.χ. 1–1000), ο αριθμός 73 εμφανίζεται συχνά. Αυτό μπορεί να οφείλεται στο ότι θεωρείται "ιδιαίτερος" (είναι πρώτος αριθμός και έχει ενδιαφέρουσες μαθηματικές ιδιότητες).
```
NEW:
```
Και το 73, το 37 με αντεστραμμένα ψηφία, επιλέγεται συχνά ανάμεσα στο 1 και το 100. Είναι κι αυτό πρώτος αριθμός.
```
Evidence: No source for a 1–1000 experiment; 73 was among the top picks in 1–100. https://www.upworthy.com/pick-a-random-number-between-100-you-probably-chose-37-and-there-s-a-big-reason-for-that : "Veritasium surveyed 200,000 people, asking them to select a random number. The ones that came up most often were 7, 73, 77 and 37."; "the least-selected numbers were 90, followed by 30, 40, 70, 80, and 60".

OLD:
```
<div style="text-align: justify;">Στατιστικά από ένα πείραμα (εύρος: 1–100):</div><div style="text-align: justify;"><b>37</b>: 30%</div><div style="text-align: justify;"><b>7</b>: 15%</div><div style="text-align: justify;"><b>17</b>: 10%</div><div style="text-align: justify;"><b>73</b>: 8%</div><div style="text-align: justify;">Οι υπόλοιποι αριθμοί μοιράζονται μικρότερα ποσοστά.</div>
```
NEW:
```

```
Evidence: Percentages from an unnamed experiment, not found in any source (two searches; the known 200,000-person survey ranks 7, 73, 77, 37 as top, not 37 at 30%).

## 3 — Πόσα δευτερόλεπτα έχει ένας χρόνος; Η προσέγγιση 1
OLD:
```
alt="Μια προσέγγιση του αριθμού των δευτερολέπτων ενός έτους !"/></div>
```
NEW:
```
alt="Μια προσέγγιση του αριθμού των δευτερολέπτων ενός έτους !"/></div>
<div style="text-align: justify;">Η παράσταση της εικόνας δίνει κατά προσέγγιση τα δευτερόλεπτα ενός έτους:</div>
<div>$$10^7\times\frac{22}{7}\approx 31{.}428{.}571$$</div>
<div style="text-align: justify;">Ένα έτος $365$ ημερών έχει $365\cdot 24\cdot 60\cdot 60=31{.}536{.}000$ δευτερόλεπτα, άρα το σφάλμα είναι περίπου $0{,}34\%$. Επειδή $\frac{22}{7}\approx\pi$, συχνά λέμε και ότι ένα έτος έχει περίπου $\pi\cdot 10^7$ δευτερόλεπτα.</div>
```
Evidence: nu7A_calc.py: 1e7*22/7 = 31428571.42857143; 365*86400 = 31536000; relative error -0.3407 %.

## 4 — Γιατί διαιρούμε τον κύκλο σε 360 μοίρες; Οι Βαβυλώ
OLD:
```
Οι Βαβυλώνιοι διαιρούσαν τον κύκλο σε $360º$ επειδή ευθυγραμμίζονταν με το σεληνιακό ημερολόγιό τους, το οποίο είχε $12$ μήνες των $30$ ημερών ο καθένας.
```
NEW:
```
Η διαίρεση του κύκλου σε $360^\circ$ έχει τις ρίζες της στη βαβυλωνιακή αστρονομία, αλλά ο ακριβής λόγος της επιλογής δεν είναι γνωστός. Σύμφωνα με μια θεωρία, συνδέεται με το σχηματικό έτος των $360$ ημερών που χρησιμοποιούσαν οι Βαβυλώνιοι στη διοίκηση και στην αστρονομία, με $12$ μήνες των $30$ ημερών ο καθένας. Μια άλλη θεωρία τη συνδέει με το εξηκονταδικό (με βάση το $60$) σύστημα αρίθμησής τους.
```
Evidence: https://en.wikipedia.org/wiki/Babylonian_calendar : "The administrative year consisted of 12 months of exactly 30 days each"; the civil lunisolar calendar "never used a specified number of days in any month". https://en.wikipedia.org/wiki/Degree_(angle) : "The original motivation for choosing the degree as a unit of rotations and angles is unknown. One theory states that it is related to the fact that 360 is approximately the number of days in a year."

OLD:
```
alt="Γιατί διαιρούμε τον κύκλο σε $360º$ ?"
```
NEW:
```
alt="Κύκλος χωρισμένος σε 360 μοίρες, με σημειωμένες τις γωνίες ανά 10 μοίρες"
```
Evidence: Raw LaTeX in alt; image is a 0–360 protractor with labels every 10°.

OLD:
```
είναι επίσης ένας ιδιαίτερα σύνθετος αριθμός με πολλούς διαιρέτες, γεγονός
```
NEW:
```
είναι επίσης υπερσύνθετος αριθμός: έχει $24$ διαιρέτες, περισσότερους από κάθε μικρότερο θετικό ακέραιο, γεγονός
```
Evidence: nu7A_calc.py: d(360) = 24, max d(n) for n<360 = 20.

## 5 — Δυαδική αρίθμηση με ξύλινα πλακίδια: Μέτρημα από τ
OLD:
```
alt="Οπτικοποίηση της δυαδικής αρίθμησης"/></a></div>
```
NEW:
```
alt="Οπτικοποίηση της δυαδικής αρίθμησης"/></a></div>
<div style="text-align: justify;">Στην κινούμενη εικόνα, οκτώ ξύλινα πλακίδια με τα ψηφία $0$ και $1$ μετρούν στο δυαδικό σύστημα από το $00000000$ έως το $00001111$, δηλαδή από το $0$ έως το $15$. Κάθε φορά που ένα ψηφίο αλλάζει από $1$ σε $0$, αλλάζει και το ψηφίο στα αριστερά του (το «κρατούμενο»).</div>
```
Evidence: 20 of 300 GIF frames viewed: 00000000, …001, 010, 011, 100, …, 1110, 00001111 (last frame); int('00001111',2)=15.

## 6 — Τα κλάσματα 3/7, 4/7, 5/7 ως δεκαδικοί: Τα ίδια ψη
OLD:
```
alt="Ωραίοι αριθμοί !"/></a></div>
```
NEW:
```
alt="Τα κλάσματα 3/7, 4/7 και 5/7 ως δεκαδικοί αριθμοί"/></a></div>
<div>$$\begin{aligned}\frac37&=0{,}\overline{428571}\\[4pt] \frac47&=0{,}\overline{571428}\\[4pt] \frac57&=0{,}\overline{714285}\end{aligned}$$</div>
<div style="text-align: justify;">Και στα τρία κλάσματα επαναλαμβάνονται τα ίδια έξι ψηφία με την ίδια κυκλική σειρά, αλλά με διαφορετική αρχή. Στην εικόνα οι δεκαδικοί είναι στρογγυλοποιημένοι στο 16ο δεκαδικό ψηφίο.</div>
```
Evidence: mpmath: 3/7=0.42857142857142857, 4/7=0.57142857142857143, 5/7=0.71428571428571429; image values 0.4285714285714286, 0.5714285714285714, 0.7142857142857143 are the correct 16-place roundings.

## 7 — Οι αριθμοί 0 έως 15 σε δύο ομάδες με ίσα αθροίσματ
OLD:
```
alt="Ωραίοι αριθμοί !"/></a></div>
```
NEW:
```
alt="Δύο οκτάδες των αριθμών 0 έως 15 με ίσα αθροίσματα δυνάμεων"/></a></div>
<div style="text-align: justify;">Οι αριθμοί από το $0$ έως το $15$ χωρίζονται σε δύο οκτάδες με ίσα αθροίσματα πρώτων, δεύτερων και τρίτων δυνάμεων:</div>
<div style="overflow-x:auto;">$$\begin{aligned}0+3+5+6+9+10+12+15&=1+2+4+7+8+11+13+14=60\\ 0^2+3^2+5^2+6^2+9^2+10^2+12^2+15^2&=1^2+2^2+4^2+7^2+8^2+11^2+13^2+14^2=620\\ 0^3+3^3+5^3+6^3+9^3+10^3+12^3+15^3&=1^3+2^3+4^3+7^3+8^3+11^3+13^3+14^3=7200\end{aligned}$$</div>
<div style="text-align: justify;">Η εικόνα περιλαμβάνει και τις μηδενικές δυνάμεις (με τη σύμβαση $0^0=1$), που δίνουν απλώς $8=8$, όσο το πλήθος των αριθμών κάθε ομάδας. Στην πρώτη ομάδα βρίσκονται οι αριθμοί που έχουν άρτιο πλήθος μονάδων στο δυαδικό σύστημα. Η ιδέα συνδέεται με την ακολουθία Thue–Morse και το πρόβλημα Prouhet–Tarry–Escott. Για τις τέταρτες δυνάμεις η ισότητα δεν ισχύει πια.</div>
```
Evidence: nu7A_calc.py: sums 8/8, 60/60, 620/620, 7200/7200, 4th powers 89924 vs 88388; first group = numbers 0–15 with even popcount: True. https://en.wikipedia.org/wiki/Thue–Morse_sequence section 'Prouhet–Tarry–Escott problem'.

## 8 — Πόσα λεπτά έχει μια εβδομάδα; Η σχέση με το 7 παρα
OLD:
```
alt="Ο ακριβής αριθμός λεπτών σε μια εβδομάδα !"/></a></div>
```
NEW:
```
alt="Ο ακριβής αριθμός λεπτών σε μια εβδομάδα !"/></a></div>
<div style="text-align: justify;">Μια εβδομάδα έχει ακριβώς $2\times 7!$ λεπτά:</div>
<div>$$7\cdot 24\cdot 60=10{.}080=2\cdot 5{.}040=2\times 7!$$</div>
```
Evidence: nu7A_calc.py: 7*24*60 = 10080 = 2*5040 = 2*7!.

## 9 — Δυαδικό σύστημα αρίθμησης: Ο Λάιμπνιτς και τα ψηφί
OLD:
```
ανέπτυξε το <a href
```
NEW:
```
μελέτησε συστηματικά το <a href
```
Evidence: https://en.wikipedia.org/wiki/Binary_number : "The modern binary number system was first studied in Europe … by Thomas Harriot, and decades later by Gottfried Leibniz"; "His first known work on binary, 'On the Binary Progression', in 1679"; "Explication de l'Arithmétique Binaire (published in 1703)".

OLD:
```
(βάση $2$), το $1679$.
```
NEW:
```
(βάση $2$) σε χειρόγραφό του το $1679$ και δημοσίευσε τη σχετική εργασία του το $1703$. Παλαιότερα το είχε μελετήσει, χωρίς να το δημοσιεύσει, και ο Άγγλος Τόμας Χάριοτ.
```
Evidence: https://en.wikipedia.org/wiki/Binary_number : "The modern binary number system was first studied in Europe … by Thomas Harriot, and decades later by Gottfried Leibniz"; "His first known work on binary, 'On the Binary Progression', in 1679"; "Explication de l'Arithmétique Binaire (published in 1703)". Harriot "did not publish his results".

## 10 — Googol και μεγάλοι αριθμοί: Πώς συγκρίνεται το 10¹
OLD:
```
Με νέες ανακαλύψεις, προέκυψε ένας αριθμός που ονομάζεται
```
NEW:
```
Ένας πολύ μεγάλος αριθμός με δικό του όνομα είναι ο
```
Evidence: The googol did not come from 'new discoveries'; https://en.wikipedia.org/wiki/Googol : "The term was coined in 1920 by nine-year-old Milton Sirotta".

OLD:
```
Αυτός ο αριθμός  είναι ίσος με
```
NEW:
```
Είναι ίσος με
```
Evidence: Repetition/double space.

OLD:
```
γράφεται προσθέτοντας εκατό μηδενικά στον αριθμό $1$.
```
NEW:
```
γράφεται ως $1$ ακολουθούμενο από εκατό μηδενικά.
```
Evidence: 'Adding zeros to 1' is ambiguous; 10^100 = 1 followed by 100 zeros.

OLD:
```
Αυτός ο όρος άρχισε να χρησιμοποιείται το $1938$ από τον Milton Sirotta, ανιψιό
```
NEW:
```
Τον όρο επινόησε το $1920$ ο Milton Sirotta, ανιψιός
```
Evidence: https://en.wikipedia.org/wiki/Googol : "The term was coined in 1920 by nine-year-old Milton Sirotta (1911–1981), nephew of American mathematician Edward Kasner." (age 9 is incompatible with 1938)

OLD:
```
Ο Kasner συζήτησε επίσης αυτή την έννοια στο βιβλίο του «Μαθηματικά και Φαντασία». Ο Kasner πιστεύει ότι αυτός ο αριθμός αντικατοπτρίζει τη διαφορά μεταξύ ενός αφάνταστα μεγάλου αριθμού και της άπειρης πολλαπλότητας.
```
NEW:
```
Ο Kasner έκανε γνωστή αυτή την έννοια με το βιβλίο «Mathematics and the Imagination» («Μαθηματικά και Φαντασία», $1940$), που έγραψε με τον James Newman. Τη χρησιμοποίησε για να δείξει τη διαφορά ανάμεσα σε έναν αφάνταστα μεγάλο αριθμό και στο άπειρο.
```
Evidence: https://en.wikipedia.org/wiki/Googol : "Kasner popularized the concept in his 1940 book Mathematics and the Imagination"; "Kasner used it to illustrate the difference between an unimaginably large number and infinity".

OLD:
```
Αυτός ο αριθμός χρησιμοποιείται συχνά για τον υπολογισμό των παιχνιδιών σκακιού και τη σύγκριση των αριθμών των ατομικών σωματιδίων στο ορατό σύμπαν.
```
NEW:
```
Χρησιμεύει όμως ως μέτρο σύγκρισης με άλλα πολύ μεγάλα πλήθη, όπως των δυνατών παρτίδων σκακιού ή των υποατομικών σωματιδίων στο ορατό σύμπαν.
```
Evidence: https://en.wikipedia.org/wiki/Googol : "it is useful when comparing with other very large quantities, such as the number of subatomic particles in the visible universe or the number of hypothetical possibilities in a chess game".

OLD:
```
«The Story of Google»</span></b> που έγραψε ο David A. Vise, το όνομα της εταιρείας Google προήλθε από την ορθογραφία της λέξης «Googol».
```
NEW:
```
«The Google Story»</span></b> ($2005$) των David A. Vise και Mark Malseed, το όνομα της εταιρείας Google προήλθε από ανορθογραφία της λέξης «googol».
```
Evidence: https://en.wikipedia.org/wiki/The_Google_Story : "2005 book by David A. Vise and Mark Malseed"; Googol: "an intentional misspelling of 'googol' by the company's founders" (accounts differ on whether it was deliberate, so not stated).

OLD:
```
$1,197\times 10^{100}$ και όπως μπορείτε να δείτε, είναι
```
NEW:
```
$1{,}198\times 10^{100}$ και, όπως μπορείτε να δείτε, είναι
```
Evidence: mpmath: 70! = 1.19785716699699e+100, rounds to 1,198.

OLD:
```
Ο άλλος αριθμός μας που είναι συγκρίσιμος και μάλιστα γνωστός ότι είναι μεγαλύτερος από τον αριθμό Googol είναι ο
```
NEW:
```
Ένας άλλος αριθμός, ακόμη μεγαλύτερος από το googol, είναι ο
```
Evidence: Wording; 10^120 > 10^100.

OLD:
```
Αυτός ο αριθμός είναι γνωστός ως ο συνολικός αριθμός των πιθανών κινήσεων σκακιού και είναι περίπου $10^{120}$, που είναι πολλές φορές περισσότερο από $1$ googol.
```
NEW:
```
Είναι μια εκτίμηση του Claude Shannon ($1950$) για το πλήθος των δυνατών παρτίδων σκακιού, περίπου $10^{120}$, δηλαδή $10^{20}$ φορές μεγαλύτερη από $1$ googol.
```
Evidence: https://en.wikipedia.org/wiki/Shannon_number : "a conservative lower bound of the game-tree complexity of chess of 10^120", "about 10^120 possible games", paper of 1950 — games, not moves. 10^120/10^100 = 10^20.

## 11 — Προθέματα μονάδων SI από yotta έως yocto: Πίνακας 
OLD:
```
alt="Septillionth - Septillion"/></a></div>
```
NEW:
```
alt="Πίνακας προθεμάτων SI από yotta (10²⁴) έως yocto (10⁻²⁴)"/></a></div>
<div style="text-align: justify;">Ο πίνακας δείχνει τα προθέματα του Διεθνούς Συστήματος Μονάδων από το $10^{24}$ (yotta, στα αγγλικά septillion) έως το $10^{-24}$ (yocto, septillionth):</div>
<div style="overflow-x:auto;"><table style="border-collapse:collapse;margin:12px auto;text-align:center;"><tbody><tr><td style="border:1px solid #b0bec5;padding:4px 10px;"><b>Πρόθεμα</b></td><td style="border:1px solid #b0bec5;padding:4px 10px;"><b>Σύμβολο</b></td><td style="border:1px solid #b0bec5;padding:4px 10px;"><b>Δύναμη</b></td><td style="border:1px solid #b0bec5;padding:4px 10px;"><b>Αγγλικό όνομα</b></td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">yotta</td><td style="border:1px solid #b0bec5;padding:4px 10px;">Y</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{24}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">septillion</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">zetta</td><td style="border:1px solid #b0bec5;padding:4px 10px;">Z</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{21}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">sextillion</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">exa</td><td style="border:1px solid #b0bec5;padding:4px 10px;">E</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{18}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">quintillion</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">peta</td><td style="border:1px solid #b0bec5;padding:4px 10px;">P</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{15}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">quadrillion</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">tera</td><td style="border:1px solid #b0bec5;padding:4px 10px;">T</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{12}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">trillion</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">giga</td><td style="border:1px solid #b0bec5;padding:4px 10px;">G</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{9}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">billion</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">mega</td><td style="border:1px solid #b0bec5;padding:4px 10px;">M</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{6}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">million</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">kilo</td><td style="border:1px solid #b0bec5;padding:4px 10px;">k</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{3}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">thousand</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">hecto</td><td style="border:1px solid #b0bec5;padding:4px 10px;">h</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{2}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">hundred</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">deca</td><td style="border:1px solid #b0bec5;padding:4px 10px;">da</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{1}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">ten</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">deci</td><td style="border:1px solid #b0bec5;padding:4px 10px;">d</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-1}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">tenth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">centi</td><td style="border:1px solid #b0bec5;padding:4px 10px;">c</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-2}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">hundredth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">milli</td><td style="border:1px solid #b0bec5;padding:4px 10px;">m</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-3}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">thousandth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">micro</td><td style="border:1px solid #b0bec5;padding:4px 10px;">μ</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-6}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">millionth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">nano</td><td style="border:1px solid #b0bec5;padding:4px 10px;">n</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-9}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">billionth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">pico</td><td style="border:1px solid #b0bec5;padding:4px 10px;">p</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-12}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">trillionth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">femto</td><td style="border:1px solid #b0bec5;padding:4px 10px;">f</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-15}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">quadrillionth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">atto</td><td style="border:1px solid #b0bec5;padding:4px 10px;">a</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-18}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">quintillionth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">zepto</td><td style="border:1px solid #b0bec5;padding:4px 10px;">z</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-21}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">sextillionth</td></tr><tr><td style="border:1px solid #b0bec5;padding:4px 10px;">yocto</td><td style="border:1px solid #b0bec5;padding:4px 10px;">y</td><td style="border:1px solid #b0bec5;padding:4px 10px;">$10^{-24}$</td><td style="border:1px solid #b0bec5;padding:4px 10px;">septillionth</td></tr></tbody></table></div>
<div style="text-align: justify;">Στην εικόνα, οι δεκαδικοί για τα femto και zepto έχουν από ένα μηδενικό παραπάνω· σωστές είναι οι δυνάμεις $10^{-15}$ και $10^{-21}$. Το $2022$ προστέθηκαν και τα προθέματα ronna ($10^{27}$), quetta ($10^{30}$), ronto ($10^{-27}$) και quecto ($10^{-30}$).</div>
```
Evidence: Image zoomed x8 (nu7A_zoom.png): femto shows 15 zeros + 1 after the point = 10^-16, zepto 21 zeros + 1 = 10^-22 (pico 11, atto 17, yocto 23 zeros are correct). https://en.wikipedia.org/wiki/Metric_prefix : "ronna, quetta, ronto, and quecto … were adopted in 2022"; prefix table there matches.

## 12 — Άπειρες εμφωλευμένες ρίζες του 2 με τιμές 1 και φ:
OLD:
```
alt="Ένα και φ"/></a></div>
```
NEW:
```
alt="Δύο άπειρες εμφωλευμένες ρίζες με τιμές 1 και φ"/></a></div>
<div>$$\sqrt{2-\sqrt{2-\sqrt{2-\sqrt{2-\cdots}}}}=1$$</div>
<div>$$\sqrt{2+\sqrt{2-\sqrt{2+\sqrt{2-\cdots}}}}=\varphi$$</div>
<div style="text-align: justify;">Στην πρώτη ισότητα τα πρόσημα είναι όλα πλην. Στη δεύτερη εναλλάσσονται, και η τιμή είναι ο χρυσός λόγος $\varphi=\frac{1+\sqrt5}{2}\approx 1{,}618$.</div>
```
Evidence: mpmath, 300 iterations of x=sqrt(2-x) and y=sqrt(2+sqrt(2-y)): 1.0 and 1.6180339887498948482 = phi.

## 13 — Μαθηματικό αμφίγραμμα: Η ισότητα 61 − (8+8+8+8+8) 
OLD:
```
alt="Ωραίοι αριθμοί !"/></div>
```
NEW:
```
alt="Μαθηματικό αμφίγραμμα: 61 − (8+8+8+8+8) = (8+8+8+8+8) − 19"/></div>
<div>$$61-(8+8+8+8+8)=(8+8+8+8+8)-19$$</div>
<div style="text-align: justify;">Και τα δύο μέλη είναι ίσα με $21$. Αν γυρίσουμε την ισότητα ανάποδα (κατά $180^\circ$), το $61$ διαβάζεται $19$, το $19$ διαβάζεται $61$ και προκύπτει η ίδια ισότητα. Τέτοιες εικόνες λέγονται αμφιγράμματα (ambigrams).</div>
```
Evidence: 61-40 = 21, 40-19 = 21; reversing the string with 6<->9, 1<->1, 8<->8 and mirrored brackets gives the same string.

## 14 — Σωστό ή λάθος: Κάθε τετραψήφιος παλινδρομικός αριθ
OLD:
```
είναι πολλαπλάσιο του $11$.
```
NEW:
```
είναι πολλαπλάσιο του $11$. Σωστό ή λάθος;
```
Evidence: The question was only in the old title. nu7A_calc.py: all 90 four-digit palindromes divisible by 11 (abba = 11(91a+10b)); 4884/11 = 444.

## 15 — Αρμονικοί αριθμοί για πραγματικούς: Πώς επεκτείνετ
OLD:
```
width:100%;"></iframe></div></div>
```
NEW:
```
width:100%;"></iframe></div></div>
<div style="text-align: justify;">Το βίντεο του καναλιού «Lines That Connect» (στα αγγλικά) δείχνει πώς οι αρμονικοί αριθμοί $H_n=1+\frac12+\frac13+\cdots+\frac1n$, που ορίζονται για φυσικούς $n$, επεκτείνονται στους πραγματικούς αριθμούς. Η επέκταση αυτή ορίζεται παντού εκτός από τους αρνητικούς ακεραίους και γράφεται $H_x=\psi(x+1)+\gamma$, όπου $\psi$ είναι η συνάρτηση δίγαμμα και $\gamma$ η σταθερά των Euler–Mascheroni.</div>
```
Evidence: YouTube oEmbed for 9p_U_o1pMKo: title "Extending the Harmonic Numbers to the Reals", author "Lines That Connect". https://en.wikipedia.org/wiki/Harmonic_number : interpolating function defined on the plane "other than the negative integers x", H_x = ψ(x+1)+γ.

## 16 — Σημείο Feynman–Hofstadter: Τα έξι εννιάρια στα πρώ
OLD:
```
The&nbsp;<a href="https://en.wikipedia.org/wiki/Six_nines_in_pi">"Feynman-Hofstadter Point"</a>, with "$999999$" is indicated with bigger digits.
```
NEW:
```
Το <a href="https://en.wikipedia.org/wiki/Six_nines_in_pi">«σημείο Feynman»</a> (ή Feynman–Hofstadter) είναι τα έξι συνεχόμενα εννιάρια, $999999$, που αρχίζουν στο $762$ο δεκαδικό ψηφίο του $\pi$. Το αστείο είναι να απαγγείλει κανείς το $\pi$ ως εκεί και να πει «και ούτω καθεξής», σαν να ήταν ρητός. Η παλαιότερη γνωστή αναφορά στην ιδέα είναι του Douglas Hofstadter ($1985$)· δεν είναι βέβαιο ότι την είχε πει ο Richard Feynman. Παρακάτω, στα πρώτα 10.000 δεκαδικά ψηφία του $\pi$, τα έξι εννιάρια σημειώνονται με μεγαλύτερα ψηφία.
```
Evidence: https://en.wikipedia.org/wiki/Six_nines_in_pi : "starting at the 762nd decimal place"; earliest known mention in Hofstadter's 1985 Metamagical Themas; "it is not clear when, or even if, Feynman ever made such a statement". nu7A_calc.py: 10000 decimals in the post, all equal to mpmath pi; '999999' at decimal position 762.

OLD:
```
alt="The Feynman-Hofstadter Point"
```
NEW:
```
alt="Το σημείο Feynman στα ψηφία του π, με φωτογραφία του Richard Feynman"
```
Evidence: English alt text.

## DUP 9 (outside batch: 9173286002279252188)
KEEP https://www.eisatopon.gr/2026/09/leibniz.html (9173286002279252188) / DELETE 9 (8338936245187000324): live post 9 is two sentences on Leibniz 1679 and the digits 0, 1; the keeper covers the same (1679, 1703, Harriot, Pingala) in full. The edits for 9 above are only for the case that it is kept. Checked live (200).

## DUP 4 (outside batch: 971952820878512568)
KEEP https://www.eisatopon.gr/2026/12/360-60-24.html (971952820878512568) / DELETE 4 (2168068260080117164): the keeper contains everything in 4 (12 months of 30 days, base 60, 24 divisors), correctly worded. Checked live (200). The edits for 4 above are only for the case that it is kept. Two more live posts on the same subject: 2617613717238423776 (/2026/02/360-100.html) and 9208200906506662542 (/2026/08/360-360.html).

## DUP 11 (outside batch: 5964744788633921133)
KEEP 11 (9162485780451328392) / DELETE https://www.eisatopon.gr/2024/04/1024-septillion.html (5964744788633921133): the same World of Engineering table (dark version, 460 px, femto row with the same error), its only text is "Names of large numbers". 11 has a larger image.

## TITLE 0: Πρόσθεση κλασμάτων με τον λάθος τρόπο: Επτά παραστάσεις που βγαίνουν σωστές
## TITLE 1: Ο αριθμός 0588235294117647: Κυκλική μετάθεση ψηφίων στα γινόμενα με 1 έως 16
## TITLE 2: Γιατί πολλοί επιλέγουν το 37 όταν τους ζητούν έναν τυχαίο αριθμό από το 1 έως το 100;
## TITLE 3: Πόσα δευτερόλεπτα έχει ένας χρόνος; Η προσέγγιση 10⁷ × 22/7
## TITLE 4: Γιατί διαιρούμε τον κύκλο σε 360 μοίρες; Οι Βαβυλώνιοι και οι διαιρέτες του 360
## TITLE 5: Δυαδική αρίθμηση με ξύλινα πλακίδια: Μέτρημα από το 0 έως το 15 σε κίνηση
## TITLE 6: Τα κλάσματα 3/7, 4/7, 5/7 ως δεκαδικοί: Τα ίδια ψηφία 428571 σε κυκλική σειρά
## TITLE 7: Οι αριθμοί 0 έως 15 σε δύο ομάδες με ίσα αθροίσματα πρώτων, δεύτερων και τρίτων δυνάμεων
## TITLE 8: Πόσα λεπτά έχει μια εβδομάδα; Η σχέση με το 7 παραγοντικό
## TITLE 9: Δυαδικό σύστημα αρίθμησης: Ο Λάιμπνιτς και τα ψηφία 0 και 1
## TITLE 10: Googol και μεγάλοι αριθμοί: Πώς συγκρίνεται το 10¹⁰⁰ με το 70! και τον αριθμό Shannon
## TITLE 11: Προθέματα μονάδων SI από yotta έως yocto: Πίνακας με δυνάμεις του 10 και ονόματα
## TITLE 12: Άπειρες εμφωλευμένες ρίζες του 2 με τιμές 1 και φ: √(2 − √(2 − …)) και √(2 + √(2 − …))
## TITLE 13: Μαθηματικό αμφίγραμμα: Η ισότητα 61 − (8+8+8+8+8) = (8+8+8+8+8) − 19 και ανάποδα
## TITLE 14: Σωστό ή λάθος: Κάθε τετραψήφιος παλινδρομικός αριθμός είναι πολλαπλάσιο του 11;
## TITLE 15: Αρμονικοί αριθμοί για πραγματικούς: Πώς επεκτείνεται το Hₙ πέρα από τους φυσικούς (βίντεο)
## TITLE 16: Σημείο Feynman–Hofstadter: Τα έξι εννιάρια στα πρώτα 10.000 δεκαδικά ψηφία του π

## UNVERIFIED
- 2: percentages 37: 30%, 7: 15%, 17: 10%, 73: 8%, the "up to 30%" claim, the claim on single digits 3, 7, 9 and the claim on 73 in 1–1000: no source found (web searches "survey random number between 1 and 100 37 73 Veritasium", "psychology random number 1 to 100 people pick 37 Kubovy Psotka … percentage"). Removed or replaced by sourced statements.
- 0: link ebooks.edu.gr answers 403 to scripts (bot block); not treated as dead.

## NOTES
- 11: image errors: femto is written 0.0000000000000001 (15 zeros after the point, = 10^-16, should have 14) and zepto has 21 zeros (= 10^-22, should have 20). The powers of 10 and names are right; the added table and note state this.
- 1: same subject as 6963474957264566278 (/2026/08/117.html, period of 1/17, multiples 1–9). Post 1 has all 16 multiples and a different image: keep both, or merge.
- 6: same subject as the 142857 posts, but shows 3/7, 4/7, 5/7 as decimals: keep.
- 10: overlaps with 8423748562280508655 (nu6 #17); 10 adds 70!, the Shannon number and Kasner's purpose: keep both. The outside post 1661305623281023111 (/2019/03/blog-post_2.html) still gives 1938 for the word googol (should be 1920) and "δέκα τριακονταδυάκις εκατομμύρια"; same content as nu6 #17, worth checking.
- 16: other live posts on the Feynman point: 5672877941740163301, 1828263585971373250, 157994061351824010, 4598272783282466071, 7243761557483988786. Post 16 alone has the 10,000 digits (all verified): keep. Error outside this batch: 4598272783282466071 (/2025/06/feynman.html) attributes to Feynman the quotation "I once learned 380 digits … 762" which is Hofstadter's (Metamagical Themas, 1985, quoted in Wikipedia Six_nines_in_pi), and changes its meaning (says he did recite it). 7243761557483988786 says that Feynman named/said it as a fact.
- 7614962587487222864 (outside batch, /2025/10/1-0.html) says Leibniz presented "Explication de l'Arithmétique Binaire" in 1689; it was published in 1703.
- 3: background image is a Sputnik model, irrelevant but harmless. 14: decorative image, no mathematics.
- 5: the GIF counts from 0 to 15 only (last frame 00001111).

## DESC
- 0: Επτά παραστάσεις με κλάσματα όπου οι πράξεις χωριστά σε αριθμητές και παρονομαστές δίνουν, κατά σύμπτωση, το σωστό αποτέλεσμα.
- 1: Τα γινόμενα του 0588235294117647 με τους αριθμούς 1 έως 16 έχουν τα ίδια ψηφία στην ίδια κυκλική σειρά, γιατί είναι η περίοδος του 1/17.
- 2: Ποιους αριθμούς διαλέγουν οι άνθρωποι όταν τους ζητούν έναν τυχαίο από το 1 έως το 100 και γιατί το 37 είναι από τις συχνότερες επιλογές.
- 3: Η παράσταση 10⁷ × 22/7 προσεγγίζει τα 31.536.000 δευτερόλεπτα ενός έτους 365 ημερών με σφάλμα περίπου 0,34%.
- 4: Η βαβυλωνιακή καταγωγή των 360 μοιρών του κύκλου, οι θεωρίες για την επιλογή του αριθμού και οι 24 διαιρέτες του 360.
- 5: Κινούμενη εικόνα με οκτώ ξύλινα πλακίδια που μετρούν στο δυαδικό σύστημα από το 00000000 έως το 00001111.
- 6: Τα κλάσματα 3/7, 4/7 και 5/7 έχουν στη δεκαδική τους περίοδο τα ίδια έξι ψηφία με την ίδια κυκλική σειρά και διαφορετική αρχή.
- 7: Οι αριθμοί από το 0 έως το 15 χωρίζονται σε δύο οκτάδες με ίσα αθροίσματα πρώτων, δεύτερων και τρίτων δυνάμεων.
- 8: Τα λεπτά μιας εβδομάδας, 7 · 24 · 60, γράφονται ακριβώς ως 2 × 7!, δηλαδή με το παραγοντικό του 7.
- 9: Ο Λάιμπνιτς μελέτησε το δυαδικό σύστημα το 1679 και δημοσίευσε την εργασία του το 1703· με τα ψηφία 0 και 1 λειτουργούν οι υπολογιστές.
- 10: Τι είναι το googol, ποιος του έδωσε το όνομα, η σχέση του με την Google και η σύγκρισή του με το 70! και τον αριθμό Shannon.
- 11: Πίνακας με τα προθέματα SI από yotta (10²⁴) έως yocto (10⁻²⁴), τα σύμβολά τους και τα αγγλικά ονόματα των αριθμών.
- 12: Δύο άπειρες εμφωλευμένες ρίζες του 2: με όλα τα πρόσημα πλην η τιμή είναι 1, με εναλλασσόμενα πρόσημα είναι ο χρυσός λόγος φ.
- 13: Η ισότητα 61 − (8+8+8+8+8) = (8+8+8+8+8) − 19 διαβάζεται το ίδιο και όταν τη γυρίσουμε ανάποδα.
- 14: Ερώτηση σωστού ή λάθους για το αν όλοι οι τετραψήφιοι παλινδρομικοί αριθμοί, όπως ο 4884, διαιρούνται με το 11.
- 15: Βίντεο στα αγγλικά για την επέκταση των αρμονικών αριθμών από τους φυσικούς στους πραγματικούς αριθμούς.
- 16: Τα έξι συνεχόμενα εννιάρια που αρχίζουν στο 762ο δεκαδικό ψηφίο του π, μέσα στα πρώτα 10.000 ψηφία του.
