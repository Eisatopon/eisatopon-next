## 34 — Οι αριθμοί του Αχιλλέα
OLD:
```
ένας θετικός ακέραιος αριθμός που είναι ισχυρός (powerful) και ταυτόχρονα δεν είναι δύναμη ενός θετικού ακεραίου (τέλεια δύναμη).
```
NEW:
```
ένας θετικός ακέραιος αριθμός που είναι ισχυρός (powerful) και ταυτόχρονα δεν είναι τέλεια δύναμη, δηλαδή δεν γράφεται ως $m^k$ με ακεραίους $m, k > 1$.
```
Evidence: Without the condition k>1 the sentence is false (every n = n^1). https://en.wikipedia.org/wiki/Achilles_number: "Powerful numbers that can be represented as m^k, where m and k are positive integers greater than 1 are not Achilles numbers."

OLD:
```
alt="Οι αριθμοί του Αχιλλέα"/></a></div>
```
NEW:
```
alt="Οι αριθμοί του Αχιλλέα"/></a></div>
<div style="text-align: justify;">Στο διάγραμμα κάθε γραμμή αντιστοιχεί σε έναν διαιρέτη $n$ (mod) και κάθε στήλη σε ένα υπόλοιπο (rem). Το κόκκινο σημαίνει ότι οι Αχίλλειοι αριθμοί αφήνουν αυτό το υπόλοιπο συχνότερα από $1/n$, το μπλε σπανιότερα. Για παράδειγμα, κανένας δεν αφήνει υπόλοιπο $2$ όταν διαιρείται με το $4$.</div>
```
Evidence: Distribution of the 10553 Achilles numbers up to 10^8 (count agrees with OEIS A052486 comment "0, 1, 13, 60, 252, 916, 3158, 10553"), frequency times n: mod 4 -> [3.01, 0.33, 0.0, 0.66]; mod 5 -> [1.59, 0.37, 1.33, 1.33, 0.37]; mod 11 -> [1.42, 0.73, 1.18, 0.74, 0.74, 0.74, 1.18, 1.18, 1.18, 0.74, 1.17]: the red/blue cells of the image match.

OLD:
```
αν για κάθε πρώτο διαιρέτη του $p$, τότε και ο $p^2$ είναι διαιρέτης του.
```
NEW:
```
αν για κάθε πρώτο διαιρέτη του $p$ και ο $p^2$ είναι διαιρέτης του.
```
Evidence: Grammar («αν … τότε» without a second clause); same definition as Wikipedia.

OLD:
```
Οι αριθμοί αυτοί ονομαστήκαν Αχίλλειοι διότι ενώ είναι ισχυροί είναι ατελείς.
```
NEW:
```
Οι αριθμοί αυτοί ονομάστηκαν Αχίλλειοι από τον Henry Bottomley, επειδή, όπως ο Αχιλλέας, είναι ισχυροί αλλά όχι τέλειοι (δεν είναι τέλειες δυνάμεις).
```
Evidence: Accent error; https://en.wikipedia.org/wiki/Achilles_number: "Achilles numbers were named by Henry Bottomley after Achilles, a hero of the Trojan War, who was also powerful but imperfect."

OLD:
```
alt="Οι αριθμοί του Αχιλλέα - Εικόνα 2"/></a></div>
```
NEW:
```
alt="Οι αριθμοί του Αχιλλέα - Εικόνα 2"/></a></div>
<div style="text-align: center; margin: 14px 0;">$72 = 2^3 \cdot 3^2$ και $108 = 2^2 \cdot 3^3$</div>
```
Evidence: factorint(72)={2: 3, 3: 2}, factorint(108)={2: 2, 3: 3}; these are the first two terms of A052486.

OLD:
```
Δείτε τους Αχίλλειους αριθμούς μέχρι το $5000$ <a href="https://oeis.org/A052486?fbclid=IwAR2UpxYaBmdmXFUVDpSJ7BBxwdijGrfNkhlKzm5pyWFrwhpoReHSY8tlz44">εδώ</a>.
```
NEW:
```
Δείτε περισσότερους Αχίλλειους αριθμούς στην <a href="https://oeis.org/A052486">ακολουθία A052486 της OEIS</a>.
```
Evidence: The OEIS data section no longer stops at 5000 ("…, 4608,5000,5292,5324,5400,5408,5488,6075") and the b-file has 10000 terms; tracking parameter fbclid removed; link returns 200.

## 35 — 🔢 Με παρονομαστή 7: Παρατηρείστε επαναλαμβανόμενα μοτίβα αριθμών
OLD:
```
Παρατηρείστε επαναλαμβανόμενα μοτίβα αριθμών.
```
NEW:
```
Παρατηρήστε τα επαναλαμβανόμενα μοτίβα ψηφίων.
```
Evidence: Spelling: imperative «παρατηρήστε».

OLD:
```
alt="Με παρονομαστή 7"/></a></div>
```
NEW:
```
alt="Με παρονομαστή 7"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$\begin{aligned}\frac17 &= 0{,}\overline{142857}\\\frac27 &= 0{,}\overline{285714}\\\frac37 &= 0{,}\overline{428571}\\\frac47 &= 0{,}\overline{571428}\\\frac57 &= 0{,}\overline{714285}\\\frac67 &= 0{,}\overline{857142}\end{aligned}$$</div>
<div style="text-align: justify;">Και στα έξι κλάσματα επαναλαμβάνονται τα ίδια ψηφία, $1, 4, 2, 8, 5, 7$, με την ίδια κυκλική σειρά και διαφορετική αρχή. Στην εικόνα οι δεκαδικοί είναι στρογγυλεμένοι στα $16$ δεκαδικά ψηφία.</div>
```
Evidence: nu7C_calc.py: 142857k = [142857, 285714, 428571, 571428, 714285, 857142], 142857*7 = 999999; k/7 rounded to 16 decimals = 0.1428571428571429, 0.2857142857142857, 0.4285714285714286, 0.5714285714285714, 0.7142857142857143, 0.8571428571428571 = the image.

## 36 — Κλάσματα που πολλαπλασιάζονται με παράθεση ψηφίων: 4/1 × 5/8 = 45/18
OLD:
```
alt="Όμορφα κλάσματα [6]"/></a></div>
```
NEW:
```
alt="Κλάσματα που πολλαπλασιάζονται με παράθεση ψηφίων"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$\frac41 \times \frac58 = \frac{45}{18}$$</div>
<div style="text-align: justify;">Η ισότητα είναι σωστή: και τα δύο μέλη είναι ίσα με $\frac52$.</div>
```
Evidence: nu7C_calc.py: F(4,1)*F(5,8) = 5/2, F(45,18) = 5/2.

## 37 — Σήμερα είναι η 247η ημέρα του έτους
OLD:
```
alt="Σήμερα είναι η 247η ημέρα του έτους"/></a></div>
```
NEW:
```
alt="Ο αριθμός 247"/></a></div>
```
Evidence: 4 September 2024 (publication date) is day 248 (leap year): python timetuple().tm_yday = 248; 3 September 2024 = 247.

OLD:
```
Το $247$ είναι ο μικρότερος αριθμός που μπορεί να εκφραστεί ως η διαφορά μεταξύ δύο ακεραίων έτσι ώστε μαζί να περιέχουν όλα τα ψηφία $0-9$:
```
NEW:
```
Το $247$ είναι ο μικρότερος αριθμός που μπορεί να γραφεί ως διαφορά δύο θετικών ακεραίων οι οποίοι μαζί περιέχουν όλα τα ψηφία από το $0$ έως το $9$, το καθένα ακριβώς μία φορά:
```
Evidence: Without "exactly once" false: 1023456789-1023456788 = 1. With it: exhaustive search over 5+5 digit pairs gives minimum 247, only (50123, 49876); for 6+4 or more unequal lengths the difference is at least 102345-9876 = 92469.

## 38 — Διαφορά μοναδιαίων κλασμάτων: 1/8970 = 1/13 − 1/23 − 1/30 με 8970 = 13 × 23 × 30
OLD:
```
alt="Όμορφα κλάσματα [4]"/></a></div>
```
NEW:
```
alt="Διαφορά μοναδιαίων κλασμάτων με αποτέλεσμα 1/8970"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$\frac1{8970} = \frac1{13} - \frac1{23} - \frac1{30}, \qquad 8970 = 13 \times 23 \times 30$$</div>
<div style="text-align: justify;">Ο παρονομαστής του αποτελέσματος είναι το γινόμενο των τριών παρονομαστών.</div>
```
Evidence: nu7C_calc.py: 1/13-1/23-1/30 = 1/8970; 13*23*30 = 8970.

## 39 — Κλάσμα που «διώχνει» τα παραγοντικά: 20!·7!/(6!·21!) = 207/621
OLD:
```
alt="Όμορφα κλάσματα [3]"/></a></div>
```
NEW:
```
alt="Κλάσμα με παραγοντικά ίσο με 207/621"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$\frac{20!\,7!}{6!\,21!} = \frac{207}{621}$$</div>
<div style="text-align: justify;">Αν σβήσουμε τα θαυμαστικά και ενώσουμε τα ψηφία, η τιμή δεν αλλάζει: και τα δύο κλάσματα είναι ίσα με $\frac13$.</div>
```
Evidence: nu7C_calc.py: 20!*7!/(6!*21!) = 1/3, 207/621 = 1/3.

## 40 — Το 100 ως μεικτός αριθμός με όλα τα ψηφία 1 έως 9: 91 και 5742/638
OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Το μεικτό κλάσμα ισούται με $100$. Χρησιμοποιούμε όλα τα ψηφία από το $1$ ώς το $9$, από μία φορά.</div>
```
NEW:
```
<div style="text-align: justify;">Ο μεικτός αριθμός ισούται με $100$. Χρησιμοποιούμε όλα τα ψηφία από το $1$ έως το $9$, από μία φορά.</div>
```
Evidence: Text inside a "separator" div (layout rule); term «μεικτός αριθμός»; the digits 9,1,5,7,4,2,6,3,8 are 1–9 once each.

OLD:
```
alt="Όμορφα κλάσματα [2]"/></a></div>
```
NEW:
```
alt="Το 100 ως μεικτός αριθμός με όλα τα ψηφία 1 έως 9"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$91\,\frac{5742}{638} = 91 + 9 = 100$$</div>
```
Evidence: nu7C_calc.py: 91+F(5742,638) = 100.

## 41 — Ριζικές περιπτώσεις
OLD:
```
alt="Ριζικές περιπτώσεις"/></a></div>
```
NEW:
```
alt="Ριζικές περιπτώσεις"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$\begin{aligned}\sqrt{4} &= 4 - 2\\\sqrt{25} &= 2 + 5 - 2\\\sqrt{64} &= 6 + 4 - 2\\\sqrt{121} &= 12 + 1 - 2\\\sqrt{196} &= 1 + 9 + 6 - 2\\\sqrt{289} &= 2 + 8 + 9 - 2\end{aligned}$$</div>
<div style="text-align: justify;">Χωρίζουμε τα ψηφία του τετραγώνου σε έναν ή περισσότερους αριθμούς, τους προσθέτουμε και αφαιρούμε $2$: το αποτέλεσμα είναι η τετραγωνική ρίζα.</div>
```
Evidence: nu7C_calc.py: all six satisfied: roots 2, 5, 8, 11, 14, 17.

## 42 — Ωραίος αριθμός 2592
OLD:
```
alt="Ωραίος αριθμός 2592"/></a></div>
```
NEW:
```
alt="Ωραίος αριθμός 2592"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$2592 = 2^5 \cdot 9^2$$</div>
<div style="text-align: justify;">Τα ψηφία του αριθμού εμφανίζονται με την ίδια σειρά ως βάσεις και εκθέτες.</div>
```
Evidence: nu7C_calc.py: 2**5*9**2 = 2592.

## 43 — Million, Billion, Trillion, ...
OLD:
```
alt="Million, Billion, Trillion, ..."/></a></div>
```
NEW:
```
alt="Million, Billion, Trillion, ..."/></a></div>
<div style="text-align: justify;">Τα αγγλικά ονόματα των μεγάλων αριθμών στη «βραχεία κλίμακα», όπου κάθε όνομα είναι χίλιες φορές μεγαλύτερο από το προηγούμενο:</div>
<table style="border-collapse: collapse; margin: 14px auto;"><tbody><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Million</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{6}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Billion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{9}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Trillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{12}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Quadrillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{15}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Quintillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{18}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Sextillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{21}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Septillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{24}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Octillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{27}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Nonillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{30}$</td></tr><tr><td style="border: 1px solid #b0bec5; padding: 4px 14px;">Decillion</td><td style="border: 1px solid #b0bec5; padding: 4px 14px;">$10^{33}$</td></tr></tbody></table>
<div style="text-align: justify;">Προσοχή: στη «μακρά κλίμακα», που χρησιμοποιείται σε πολλές ευρωπαϊκές γλώσσες, το αντίστοιχο του billion σημαίνει $10^{12}$ και όχι $10^9$.</div>
```
Evidence: https://en.wikipedia.org/wiki/Names_of_large_numbers: "Most English variants use the short scale today, but the long scale remains dominant in many non-English-speaking areas, including continental Europe"; column headers "SS (10^(3x+3))", "LS (10^(6x) …)", so billion (x=2) = 10^9 and 10^12. Exponents 6…33 of the image agree with 3x+3.

OLD:
```
large-numbers-1765137">Million, Billion, Trillion, ...</a>
```
NEW:
```
large-numbers-1765137">Περισσότερα ονόματα μεγάλων αριθμών στη Britannica (στα αγγλικά)</a>
```
Evidence: Greek link text instead of a repeated English title; the site answers 403 to curl (bot block, not evidence of a dead link).

## 44 — Κλάσματα ίσα με 7/9 που δεν αλλάζουν όταν κόψουμε και προσθέσουμε: 4228/5436 = (42+28)/(54+36)
OLD:
```
alt="Όμορφα κλάσματα"/></a></div>
```
NEW:
```
alt="Κλάσματα ίσα με 7/9"/></a></div>
<div style="overflow-x: auto; margin: 14px 0;">$$\begin{aligned}\frac{1286521611496576}{1654099214781312} &= \frac{12865216 + 11496576}{16540992 + 14781312}\\&= \frac{24361792}{31322304} = \frac{2436 + 1792}{3132 + 2304}\\&= \frac{4228}{5436} = \frac{42 + 28}{54 + 36}\\&= \frac{70}{90} = \frac{7 + 0}{9 + 0}\\&= \frac79\end{aligned}$$</div>
<div style="text-align: justify;">Σε κάθε βήμα κόβουμε τον αριθμητή και τον παρονομαστή στη μέση και προσθέτουμε τα δύο κομμάτια· η τιμή του κλάσματος μένει ίδια.</div>
```
Evidence: nu7C_calc.py: 1286521611496576/1654099214781312 = 7/9; 12865216+11496576 = 24361792, 16540992+14781312 = 31322304; 2436+1792 = 4228, 3132+2304 = 5436; 42+28 = 70, 54+36 = 90.

## 45 — Triangular numbers - Square numbers
OLD:
```
alt="Triangular numbers - Square numbers"/></a></div>
```
NEW:
```
alt="Τρίγωνοι αριθμοί με τετραγωνάκια και τετράγωνοι αριθμοί με τριγωνάκια"/></a></div>
<div style="text-align: justify;">Στην κίνηση οι τρίγωνοι αριθμοί (triangular numbers) σχηματίζονται με τετραγωνάκια και οι τετράγωνοι αριθμοί (square numbers) με τριγωνάκια. Οι σειρές στα αριστερά έχουν $1, 2, 3, 4, 5$ τετραγωνάκια, ενώ στα δεξιά έχουν $1, 3, 5, 7, 9$ τριγωνάκια:</div>
<div style="text-align: center; margin: 14px 0;">Τρίγωνοι αριθμοί: $1, 3, 6, 10, 15$<br/>Τετράγωνοι αριθμοί: $1, 4, 9, 16, 25$</div>
```
Evidence: All 5 frames of the GIF viewed: (1,1), (3,4), (6,9), (10,16), (15,25) = partial sums of 1..5 and of 1,3,5,7,9.

## 46 — Άθροισμα τετραγώνων άρτιων αριθμών 2² + 4² + 6² + … + 22² = 2024
OLD:
```
alt="$2^2+4^2+6^2+...+18^2+20^2+22^2=?$"/></a></div>
```
NEW:
```
alt="Άθροισμα τετραγώνων των άρτιων αριθμών από το 2 έως το 22"/></a></div>
<div style="overflow-x: auto; margin: 14px 0;">$$\begin{aligned}&2^2 + 4^2 + 6^2 + 8^2 + 10^2 + 12^2\\ &\quad + 14^2 + 16^2 + 18^2 + 20^2 + 22^2\\ &= 4 + 16 + 36 + 64 + 100 + 144\\ &\quad + 196 + 256 + 324 + 400 + 484\\ &= 2024\end{aligned}$$</div>
<div style="text-align: justify;">Το άθροισμα των τετραγώνων των έντεκα πρώτων θετικών άρτιων αριθμών είναι $2024$.</div>
```
Evidence: nu7C_calc.py: sum = 2024; squares [4, 16, 36, 64, 100, 144, 196, 256, 324, 400, 484]. Raw LaTeX removed from the alt.

## 47 — Υπάρχει δύναμη του 2 που να αρχίζει από 9;
OLD:
```
alt="Υπάρχει δύναμη του $2$ που να αρχίζει από $9$;"/></a></div>
```
NEW:
```
alt="Υπάρχει δύναμη του 2 που να αρχίζει από 9;"/></a></div>
<div style="text-align: center; margin: 14px 0;">$$\begin{aligned}2^{1} &= 2\\2^{2} &= 4\\2^{3} &= 8\\2^{4} &= 16\\2^{5} &= 32\\2^{6} &= 64\\2^{7} &= 128\\2^{8} &= 256\\2^{9} &= 512\\2^{10} &= 1024\end{aligned}$$</div>
<div style="text-align: justify;">Καμία από τις δέκα πρώτες δυνάμεις του $2$ δεν αρχίζει από $9$. Υπάρχει κάποια μεγαλύτερη που να αρχίζει;</div>
```
Evidence: Computed 2**k for k = 1..10; first digits 2,4,8,1,3,6,1,2,5,1. Raw LaTeX removed from the alt.

## 48 — Προς τα πού γυρίζει;
OLD:
```
alt="Προς τα πού γυρίζει;"/></a></div>
```
NEW:
```
alt="Κόλουρο εικοσάεδρο που περιστρέφεται"/></a></div>
<div style="text-align: justify;">Το στερεό της κίνησης είναι κόλουρο εικοσάεδρο: έχει $60$ κορυφές, αριθμημένες από το $0$ έως το $59$, και έδρες $12$ πεντάγωνα και $20$ εξάγωνα, όπως η κλασική μπάλα ποδοσφαίρου. Προς ποια κατεύθυνση περιστρέφεται;</div>
```
Evidence: GIF frames viewed: labels 0–59, pentagons surrounded by hexagons. https://en.wikipedia.org/wiki/Truncated_icosahedron: "It has 32 faces in total (12 pentagons and 20 hexagons), 90 edges, and 60 vertices."

## 49 — Palindromic Prime Pyramid
OLD:
```
alt="Palindromic Prime Pyramid"/></a></div>
```
NEW:
```
alt="Πυραμίδα παλινδρομικών πρώτων αριθμών"/></a></div>
<div style="text-align: justify;">Μια πυραμίδα από παλινδρομικούς πρώτους αριθμούς: κάθε γραμμή προκύπτει από την προηγούμενη με τρία νέα ψηφία στην αρχή και τα ίδια, αντίστροφα, στο τέλος.</div>
<div style="overflow-x: auto; margin: 14px 0;"><div style="min-width: max-content; text-align: center; font-family: monospace; font-size: 12px; line-height: 1.7;">2<br/>1022201<br/>1051022201501<br/>1241051022201501421<br/>1071241051022201501421701<br/>1051071241051022201501421701501<br/>1091051071241051022201501421701501901<br/>1351091051071241051022201501421701501901531<br/>1711351091051071241051022201501421701501901531171<br/>1051711351091051071241051022201501421701501901531171501<br/>1291051711351091051071241051022201501421701501901531171501921<br/>1021291051711351091051071241051022201501421701501901531171501921201</div></div>
```
Evidence: nu7C_calc.py: sympy isprime = True for all 12 rows, all palindromes; lengths 1, 7, 13, …, 67; rows compared with the enlarged image.

## DUP 6 35
KEEP 35 (3541808009882591622) / DELETE 6 (2429082616176227861). #6 shows only the lines 3/7, 4/7, 5/7 with the same decimals as #35, which has all six fractions 1/7–6/7. Index 6 belongs to agent A: the coordinator should compare with that report.

## DUP 40 2604622199024474659
KEEP 2604622199024474659 (https://www.eisatopon.gr/2022/01/blog-post_24.html, live) / DELETE 40 (1352782131257834390). The 2022 post asks for 100 as a mixed number with the nine digits and shows exactly this example, 91 5742/638, plus the statement that there are eleven ways. #40 contains only the example.

## DUP 42 7101476873839337011
KEEP 7101476873839337011 (https://www.eisatopon.gr/2023/12/2592.html, live) / DELETE 42 (2330511957777730601). The 2023 post «2592 ο μοναδικός !» presents the same property (ABCD = A^B·C^D) and also says it is the only such four-digit number and gives the second known example. #42 is only the picture of the formula.

## TITLE 34: Αριθμοί του Αχιλλέα: Ισχυροί αριθμοί που δεν είναι τέλειες δυνάμεις
## TITLE 35: Κλάσματα με παρονομαστή 7: Το μοτίβο των ψηφίων από το 1/7 έως το 6/7
## TITLE 36: Κλάσματα που πολλαπλασιάζονται με παράθεση ψηφίων: 4/1 × 5/8 = 45/18
## TITLE 37: Το 247 ως διαφορά δύο αριθμών με όλα τα ψηφία 0 έως 9 από μία φορά
## TITLE 38: Διαφορά μοναδιαίων κλασμάτων: 1/8970 = 1/13 − 1/23 − 1/30 με 8970 = 13 × 23 × 30
## TITLE 39: Κλάσμα που «διώχνει» τα παραγοντικά: 20!·7!/(6!·21!) = 207/621
## TITLE 40: Το 100 ως μεικτός αριθμός με όλα τα ψηφία 1 έως 9: 91 και 5742/638
## TITLE 41: Ρίζες από τα ψηφία τους: √25 = 2 + 5 − 2 και √64 = 6 + 4 − 2. Υπάρχουν κι άλλες;
## TITLE 42: Ο αριθμός 2592 = 2⁵ · 9²: Τα ψηφία του γίνονται βάσεις και εκθέτες
## TITLE 43: Ονόματα μεγάλων αριθμών στα αγγλικά: Από το million (10⁶) έως το decillion (10³³)
## TITLE 44: Κλάσματα ίσα με 7/9 που δεν αλλάζουν αν κοπούν στη μέση: 4228/5436 = (42+28)/(54+36)
## TITLE 45: Τρίγωνοι αριθμοί με τετραγωνάκια και τετράγωνοι αριθμοί με τριγωνάκια
## TITLE 46: Άθροισμα τετραγώνων άρτιων αριθμών 2² + 4² + 6² + … + 22² = 2024
## TITLE 47: Υπάρχει δύναμη του 2 που να αρχίζει από 9; Οι δυνάμεις από 2¹ έως 2¹⁰
## TITLE 48: Κόλουρο εικοσάεδρο με 60 αριθμημένες κορυφές: Προς τα πού γυρίζει;
## TITLE 49: Πυραμίδα με 12 παλινδρομικούς πρώτους αριθμούς: Από το 2 έως έναν 67ψήφιο

## UNVERIFIED
None affecting an edit. The Britannica link in #43 answers 403 to curl (bot block), so its content was not read.

## NOTES
- #40 and #42 also have edits, in case the coordinator prefers to keep them.
- #37: the old title «Σήμερα είναι η 247η ημέρα του έτους» was wrong for its publication date: 4 September 2024 was day 248 (leap year).
- #35: the image rounds the last digit (0.1428571428571429, 0.4285714285714286, 0.7142857142857143). It is correct rounding, not a pattern error; the added text says so.
- #41, answer not added to the post: yes, there are more. Computed: √1024 = 10+24−2 = 32, √1225 = 12+25−2 = 35, √1936 = 1+9+36−2 = 44.
- #47, answer not added to the post: the first power of 2 starting with 9 is 2^53 = 9007199254740992 (computed).
- #48, direction not added: the labels that move left to right are drawn larger (nearer the viewer), which suggests counter-clockwise rotation seen from above. This is a visual reading, not proven.
- #34 first image: probably from the site Numbers Aplenty, which was behind a browser check, so the caption rests on my own computation, not on the original legend.
- #49 is a different pyramid from «Πυραμίδα παλινδρομικών πρώτων αριθμών» (7689323020205498543, step of 2 digits, live): keep both.
- #43 overlaps partly with 1029249040322954875 (billion, short/long scale) and 7140162772523711778 (decillion): different content, keep. #35 shares its subject with the 142857 posts: different content, keep. For #35 against #6 see DUP 6 35.
- #36, #38, #39, #44, #45, #46: no duplicate found in the searched files.

## DESC
- 34: Τι είναι οι Αχίλλειοι αριθμοί, δηλαδή οι ισχυροί αριθμοί που δεν είναι τέλειες δυνάμεις, με παραδείγματα το 72 και το 108.
- 35: Τα κλάσματα 1/7 έως 6/7 σε δεκαδική μορφή έχουν τα ίδια επαναλαμβανόμενα ψηφία με την ίδια κυκλική σειρά.
- 36: Το γινόμενο 4/1 × 5/8 ισούται με το 45/18, το κλάσμα που προκύπτει αν γράψουμε τα ψηφία δίπλα δίπλα.
- 37: Το 247 είναι η μικρότερη διαφορά δύο θετικών ακεραίων που μαζί περιέχουν τα ψηφία 0 έως 9 από μία φορά.
- 38: Το 1/8970 γράφεται ως 1/13 − 1/23 − 1/30, ενώ το 8970 είναι το γινόμενο των αριθμών 13, 23 και 30.
- 39: Το κλάσμα 20!·7!/(6!·21!) έχει την ίδια τιμή με το 207/621, που προκύπτει αν σβήσουμε τα παραγοντικά.
- 40: Το 100 γράφεται ως μεικτός αριθμός με ακέραιο μέρος 91 και κλάσμα 5742/638, με όλα τα ψηφία 1 έως 9 από μία φορά.
- 41: Έξι τετραγωνικές ρίζες που βρίσκονται αν προσθέσουμε τα ψηφία του αριθμού και αφαιρέσουμε 2. Υπάρχουν άλλες;
- 42: Ο αριθμός 2592 είναι ίσος με 2⁵ · 9²: τα ψηφία του, με την ίδια σειρά, γίνονται βάσεις και εκθέτες.
- 43: Πίνακας με τα αγγλικά ονόματα των μεγάλων αριθμών, από το million (10⁶) έως το decillion (10³³), στη βραχεία κλίμακα.
- 44: Αλυσίδα κλασμάτων ίσων με 7/9: κόβουμε αριθμητή και παρονομαστή στη μέση, προσθέτουμε και η τιμή μένει ίδια.
- 45: Κίνηση που σχηματίζει τους τρίγωνους αριθμούς 1 έως 15 με τετραγωνάκια και τους τετράγωνους 1 έως 25 με τριγωνάκια.
- 46: Αναλυτικά το άθροισμα των τετραγώνων των άρτιων αριθμών από το 2 έως το 22, που ισούται με 2024.
- 47: Οι δυνάμεις του 2 από 2¹ έως 2¹⁰ σε πίνακα και η ερώτηση αν υπάρχει δύναμη του 2 που αρχίζει από 9.
- 48: Ένα κόλουρο εικοσάεδρο με 60 αριθμημένες κορυφές περιστρέφεται. Μπορείτε να πείτε προς ποια κατεύθυνση γυρίζει;
- 49: Πυραμίδα από 12 παλινδρομικούς πρώτους αριθμούς, όπου κάθε γραμμή περιέχει στη μέση την προηγούμενη.
