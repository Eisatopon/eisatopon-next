# un10 group C: posts 50–74

## DUP un10#67 3755049949821184934 live 1233416150712448163
KEEP 1233416150712448163, DELETE un10#67 3755049949821184934. #67 is only a picture «10⁷π, approximation of the seconds of a year»; the kept post («Πόσα δευτερόλεπτα έχει ένας χρόνος; Η προσέγγιση 10⁷ × 22/7», 200 by curl) has the text, the exact number and the π version. The half-year remark of the title of #67 goes into #68.

No other duplicates start in this range. Searched by story, formula and title in un_index.txt and all5.json. Kept on purpose: #51 (live 7404633552925103821 and 3459586097760482751 have the same story with 30 and 20 minutes; #51 has 10 minutes and names Martin Gardner), #61 (live 1770388875388681298 treats only the sentence «Ξέρω πώς να ελέγχω το σύμπαν»), #74 (religious greeting; #75 and the live ones of 2024 and 2025 belong to other years).

## DEADLINK 62
2599788608882621885: the only content is the YouTube video uvmJn4h8RAI. oEmbed 403, and the embed page says «This video is private».

## 50 — two walkers
OLD:
```
alt="Δύο πεζοπόροι"
```
NEW:
```
alt="Σκίτσο δύο πεζοπόρων με σακίδια: ο ένας κρατά μπαστούνι και ο άλλος δείχνει προς τα δεξιά"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
ξεκίνησαν να περπατούν το μεσημέρι, ο $1$ος από το $Α$ στο $Β$, ο $2$ος από το $Β$ στο $Α$ στο ίδιο μονοπάτι.
```
NEW:
```
ξεκίνησαν να περπατούν στις $12$ το μεσημέρι στο ίδιο μονοπάτι, ο πρώτος από το $Α$ προς το $Β$ και ο δεύτερος από το $Β$ προς το $Α$.
```
Evidence: Wording: «το μεσημέρι» made exact (12:00), because the answer needs the starting time and the next sentence uses «μεσημέρι» for 3 o’clock.

OLD:
```
Συναντήθηκαν στις $3$ το μεσημέρι. Ο πρώτος ήρθε στο $Β$ $2,5$ ώρες πριν ο $2$ος φτάσει στο $Α$.
```
NEW:
```
Συναντήθηκαν στις $3$ το απόγευμα. Ο πρώτος έφτασε στο $Β$ $2{,}5$ ώρες πριν φτάσει ο δεύτερος στο $Α$.
```
Evidence: Wording and decimal comma.

OLD:
```
ε. $8:00$</div>
```
NEW:
```
ε. $8:00$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Σωστό είναι το δ: ο δεύτερος έφτασε στις $7{:}30$ το απόγευμα.</p>
<p style="text-align: justify;">Έστω ότι ο πρώτος έφτασε $t$ ώρες μετά τη συνάντηση, άρα ο δεύτερος $t+2{,}5$ ώρες μετά. Πριν από τη συνάντηση περπάτησαν και οι δύο $3$ ώρες. Το κομμάτι που ο πρώτος έκανε σε $3$ ώρες ο δεύτερος το έκανε σε $t+2{,}5$ ώρες, και το κομμάτι που ο δεύτερος έκανε σε $3$ ώρες ο πρώτος το έκανε σε $t$ ώρες.</p>
<p style="text-align: justify;">Ο λόγος των ταχυτήτων είναι λοιπόν $$\frac{t+2{,}5}{3}=\frac{3}{t},$$ δηλαδή $t(t+2{,}5)=9$, με θετική λύση $t=2$. Ο δεύτερος έφτασε $4{,}5$ ώρες μετά τις $3$.</p>
</details>

```
Evidence: python (un10C_calc.py): «50 [2.0]», the only positive solution of t(t+2.5)=9; 3+2+2.5 = 7.5.


## 51 — husband walking from the station
OLD:
```
΄Ενας άντρας ϕτάνει κάθε απόγευµα στις $5$ ακριβώς στο σταθµό όπου τον περιµένει η σύζυγός του µε το αυτοκίνητο για να πάνε σπίτι. Μία µέρα όµως πήρε το προηγούµενο τρένο µε αποτέλεσµα να ϕτάσει στις $4$ στο σταθµό.
```
NEW:
```
Ένας άντρας φτάνει κάθε απόγευμα στις $5$ ακριβώς στον σταθμό, όπου τον περιμένει η σύζυγός του με το αυτοκίνητο για να πάνε σπίτι. Μια μέρα όμως πήρε το προηγούμενο τρένο και έφτασε στον σταθμό στις $4$.
```
Evidence: Text defects: detached accent «΄Ενας», the signs µ (micro) and ϕ in place of μ and φ, final ν.

OLD:
```
΄Ετσι αποφάσισε να πάρει τον δρόµο για το σπίτι µε τα πόδια. Κάποια στιγµή στο δρόµο συνάντησε τη γυναίκα του και γύρισαν παρέα µε το αυτοκίνητο στο σπίτι $10$ λεπτά νωρίτερα από ότι συνήθως.
```
NEW:
```
Έτσι αποφάσισε να πάρει τον δρόμο για το σπίτι με τα πόδια. Κάποια στιγμή συνάντησε στον δρόμο τη γυναίκα του και γύρισαν μαζί με το αυτοκίνητο στο σπίτι $10$ λεπτά νωρίτερα από ό,τι συνήθως.
```
Evidence: Text defects: detached accent, µ/ϕ signs, «ό,τι».

OLD:
```
Αν υποθέσουµε ότι η γυναίκα οδηγεί πάντα µε σταθερή ταχύτητα και ότι ϕτάνει πάντα ακριβώς στις $5$ στο σταθµό, µπορεί να υπολογιστεί πόση ώρα περπάτησε ο άντρας µέχρι να συναντήσει τη σύζυγό του;
```
NEW:
```
Αν υποθέσουμε ότι η γυναίκα οδηγεί πάντα με σταθερή ταχύτητα και ότι φτάνει πάντα ακριβώς στις $5$ στον σταθμό, μπορεί να υπολογιστεί πόση ώρα περπάτησε ο άντρας μέχρι να συναντήσει τη σύζυγό του;
```
Evidence: Text defects: µ/ϕ signs, final ν.

OLD:
```
alt="Συνάντηση  με τη σύζυγο"
```
NEW:
```
alt="Σκίτσο: άντρας με χαρτοφύλακα τρέχει σε αποβάθρα, πίσω του ένα τρένο"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Martin Gardner</span></b></div>
```
NEW:
```
Martin Gardner</span></b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ναι: περπάτησε $55$ λεπτά.</p>
<p style="text-align: justify;">Η γυναίκα ξεκίνησε τη συνηθισμένη ώρα και γύρισε $10$ λεπτά νωρίτερα. Τα $10$ λεπτά που γλίτωσε είναι η διαδρομή από το σημείο της συνάντησης ως τον σταθμό και πίσω, δηλαδή $5$ λεπτά για κάθε κατεύθυνση.</p>
<p style="text-align: justify;">Συνήθως φτάνει στον σταθμό στις $5{:}00$, άρα συνάντησε τον άντρα της στις $4{:}55$. Εκείνος είχε ξεκινήσει στις $4{:}00$.</p>
</details>

```
Evidence: python (un10C_calc.py): «51 min walked =60-10/2 = 55.0».


## 52 — Carroll, circular railway
OLD:
```
έκαναν αντίθετες διαδρομές γύρω από έναν κυκλικό σιδηρόδρομο. Τα τρένα ξεκινούν με κάθε κατεύθυνση κάθε $15$ λεπτά, τα ανατολικά γυρίζουν σε $3$ ώρες, τα δυτικά σε $2$.
```
NEW:
```
έκαναν τον γύρο μιας κυκλικής σιδηροδρομικής γραμμής προς αντίθετες κατευθύνσεις. Από τον τερματικό σταθμό ξεκινούν τρένα προς κάθε κατεύθυνση κάθε $15$ λεπτά. Όσα πηγαίνουν ανατολικά κάνουν τον γύρο σε $3$ ώρες και όσα πηγαίνουν δυτικά σε $2$ ώρες.
```
Evidence: Source: Lewis Carroll, A Tangled Tale, Answers to Knot III, https://www.gutenberg.org/cache/epub/29042/pg29042.txt : «opposite ways round a circular railway. Trains start each way every 15 minutes, the easterly ones going round in 3 hours, the westerly in 2. How many trains did each meet on the way, not counting trains met at the terminus itself?» «Answers.--(1) 19.»

OLD:
```
Πόσα τρένα συναντήθηκαν καθ' οδόν, χωρίς να υπολογίζονται τα τρένα που συναντήθηκαν στον ίδιο τον τερματικό σταθμό;
```
NEW:
```
Πόσα τρένα συνάντησε ο καθένας στη διαδρομή, χωρίς να μετράμε όσα συνάντησε στον ίδιο τον τερματικό σταθμό;
```
Evidence: The original asks «How many trains did each meet on the way»; the Greek text had lost «each». Source: Lewis Carroll, A Tangled Tale, Answers to Knot III, https://www.gutenberg.org/cache/epub/29042/pg29042.txt : «opposite ways round a circular railway. Trains start each way every 15 minutes, the easterly ones going round in 3 hours, the westerly in 2. How many trains did each meet on the way, not counting trains met at the terminus itself?» «Answers.--(1) 19.»

OLD:
```
alt="Συνάντηση τρένων"
```
NEW:
```
alt="Σκίτσο: γκρίζο τρένο πάνω σε ράγες μέσα σε κυκλικό πλαίσιο"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
<b>Lewis Carroll</b></div>
```
NEW:
```
<b>Lewis Carroll</b>, <i>A Tangled Tale</i>, Knot III</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ο καθένας συνάντησε $19$ τρένα.</p>
<p style="text-align: justify;">Ο ταξιδιώτης που πάει ανατολικά ταξιδεύει $180$ λεπτά. Τα δυτικά τρένα κάνουν τον γύρο σε $120$ λεπτά, άρα συναντά στη διαδρομή όσα ξεκίνησαν από $120$ λεπτά πριν ως $180$ λεπτά μετά την αναχώρησή του, χωρίς τα δύο άκρα, γιατί εκείνα τα συναντά στον σταθμό. Στο διάστημα των $300$ λεπτών υπάρχουν $$\frac{300}{15}-1=19$$ αναχωρήσεις.</p>
<p style="text-align: justify;">Για τον άλλο ταξιδιώτη το διάστημα είναι από $180$ λεπτά πριν ως $120$ λεπτά μετά, πάλι $300$ λεπτά. Στα $19$ μετράμε και το τρένο του άλλου ταξιδιώτη.</p>
</details>

```
Evidence: python (un10C_calc.py): «52 east meets 19 west meets 19». Source: Lewis Carroll, A Tangled Tale, Answers to Knot III, https://www.gutenberg.org/cache/epub/29042/pg29042.txt : «opposite ways round a circular railway. Trains start each way every 15 minutes, the easterly ones going round in 3 hours, the westerly in 2. How many trains did each meet on the way, not counting trains met at the terminus itself?» «Answers.--(1) 19.»


## 53 — twin liar
OLD:
```
Μια μέρα συναντάς έναν από αυτούς και θέλεις να μάθεις αν είναι ο Αριστοτέλης ή ο Μενέλαος. Μπορείτε να κάνετε μόνο μία ερώτηση ναι/όχι και η ερώτηση δεν μπορεί να περιέχει περισσότερες από τρεις λέξεις.
```
NEW:
```
Μια μέρα συναντάς έναν από αυτούς και θέλεις να μάθεις αν είναι ο Αριστοτέλης ή ο Μενέλαος. Μπορείς να κάνεις μόνο μία ερώτηση που απαντιέται με ναι ή όχι, και η ερώτηση δεν μπορεί να έχει περισσότερες από τρεις λέξεις.
```
Evidence: Wording: the text changed from singular to plural address.

OLD:
```
Τι ερώτηση θα κάνετε;</div>
```
NEW:
```
Τι ερώτηση θα κάνεις;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Ρωτάς: «Ο Αριστοτέλης ψεύδεται;» Αν ακούσεις «ναι», μιλάς με τον Μενέλαο. Αν ακούσεις «όχι», μιλάς με τον Αριστοτέλη.</p>
<p style="text-align: justify;">Ο Αριστοτέλης απαντά πάντα «όχι»: αν λέει την αλήθεια, το «όχι» είναι αληθινό, και αν είναι ο ψεύτης, αρνείται ψευδώς.</p>
<p style="text-align: justify;">Ο Μενέλαος απαντά πάντα «ναι»: αν λέει την αλήθεια, ο ψεύτης είναι ο Αριστοτέλης, και αν ο Μενέλαος είναι ο ψεύτης, λέει ψέματα για τον αδελφό του. Δεν μαθαίνεις όμως ποιος από τους δύο είναι ο ψεύτης.</p>
</details>

```
Evidence: python (un10C_calc.py), all four cases: asked A → False, False; asked M → True, True (A = Αριστοτέλης, M = Μενέλαος). The question has three words.

OLD:
```
alt="Δίδυμος μπελάς"
```
NEW:
```
alt="Σκίτσο δύο ίδιων αγοριών με κόκκινα μαλλιά που δείχνουν σε αντίθετες κατευθύνσεις"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.


## 54 — cookie logic puzzle
OLD:
```
alt="Four siblings discussing who took the cookies in a classic logic puzzle about truth and lies."
```
NEW:
```
alt="Τέσσερα παιδιά, τρία αγόρια και ένα κορίτσι, γύρω από ένα τραπέζι με ένα πιάτο μπισκότα, νύχτα"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
  <li>Η Σοφία λέει «Δεν τα πήρα εγώ, και ούτε ο Μόδεστος.» → αλήθεια.</li>
</ul>
```
NEW:
```
  <li>Η Σοφία λέει «Δεν τα πήρα εγώ, και ούτε ο Μόδεστος.» → αλήθεια.</li>
</ul>
<p>Ένας ψεύτης, αυτός που τα πήρε, και τρεις ειλικρινείς: η περίπτωση είναι συνεπής.</p>
<h4>Οι άλλες περιπτώσεις</h4>
<ul>
  <li>Αν τα πήρε ο Μόδεστος, θα έλεγε ψέματα και η Σοφία, που είναι αθώα.</li>
  <li>Αν τα πήρε ο Μαρίνος, η δήλωσή του θα ήταν αληθινή, ενώ έπρεπε να είναι ψέμα.</li>
  <li>Αν τα πήρε η Σοφία, θα έλεγαν ψέματα και ο Πέτρος και ο Μαρίνος, που είναι αθώοι.</li>
</ul>
```
Evidence: The solution said «the only consistent case» but showed only case 1. python (un10C_calc.py): thief Petros → statements F,T,T,T = consistent; Modestos → T,F,T,F; Marinos → T,T,T,T; Sofia → F,T,F,F: not consistent.

OLD:
```
  <li>The other three statements are true.</li>
</ul>
```
NEW:
```
  <li>The other three statements are true.</li>
</ul>
<h4>The other cases</h4>
<ul>
  <li>If Modestos took them, Sofia, who is innocent, would also be lying.</li>
  <li>If Marinos took them, his statement would be true, but it had to be a lie.</li>
  <li>If Sofia took them, Petros and Marinos, who are innocent, would also be lying.</li>
</ul>
```
Evidence: The solution said «the only consistent case» but showed only case 1. python (un10C_calc.py): thief Petros → statements F,T,T,T = consistent; Modestos → T,F,T,F; Marinos → T,T,T,T; Sofia → F,T,F,F: not consistent.


## 55 — backspace
OLD:
```
Η <strong data-end="71" data-is-only-node="" data-start="63">Σοφία </strong><span data-end="71" data-is-only-node="" data-start="63">έ</span>γραψε ένα μήνυμα στη φίλη της. Η φίλη βλέπει ότι η Σάρι πληκτρολογούσε 
```
NEW:
```
Η <strong>Σοφία</strong> έγραψε ένα μήνυμα στη φίλη της. Η φίλη βλέπει ότι η Σοφία πληκτρολογούσε 
```
Evidence: The name «Σάρι» was left over from the original; the girl is Σοφία in the title and in the rest of the text. Broken markup inside «έγραψε».

OLD:
```
>Backspace</strong>;
```
NEW:
```
>Backspace</strong>;</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το πάτησε $22$ φορές.</p>
<p style="text-align: justify;">Σε ένα λεπτό πάτησε $60\cdot 2=120$ πλήκτρα. Έστω ότι τα $x$ ήταν χαρακτήρες και τα $y$ ήταν Backspace. Τότε $x+y=120$ και, αφού κάθε Backspace σβήνει έναν χαρακτήρα, $x-y=76$.</p>
<p style="text-align: justify;">Με αφαίρεση $2y=44$, άρα $y=22$ και $x=98$.</p>
</details>

```
Evidence: python (un10C_calc.py): «55 b 22 chars 98». The last paragraph was not closed (</p> missing).

OLD:
```
alt="Πόσα backspace πάτησε η Σοφία;"
```
NEW:
```
alt="Πληκτρολόγιο: μολύβι με γόμα ακουμπά το πλήκτρο Backspace"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.


## 56 — chocolate box game
OLD:
```
alt="Κουτί με σοκολάτες"
```
NEW:
```
alt="Ανοιχτό κουτί με σοκολάτες σε σειρές και στήλες, με το καπάκι δίπλα"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
σε πλέγμα $2m × 2n$. Ο Νίκος μπορεί να πάρει δύο σοκολάτες δίπλα-δίπλα, αλλά η Σοφία μπορεί να πάρει μόνο μία κάθε φορά.
```
NEW:
```
σε πλέγμα $2m\times 2n$, όπου $m,n$ θετικοί ακέραιοι. Ο Νίκος παίρνει κάθε φορά δύο γειτονικές σοκολάτες, δίπλα-δίπλα στην ίδια γραμμή ή στήλη, ενώ η Σοφία παίρνει κάθε φορά μόνο μία.
```
Evidence: Statement made precise (adjacent = same row or column).

OLD:
```
Εάν δεν υπάρχουν άλλες σοκολάτες δίπλα-δίπλα, όλες οι υπόλοιπες σοκολάτες πηγαίνουν στην Σοφία. Ο πεινασμένος πάει πρώτος.
```
NEW:
```
Όταν δεν μένουν πια γειτονικές σοκολάτες, όλες οι υπόλοιπες πηγαίνουν στη Σοφία. Παίζει πρώτος ο Νίκος, που πεινάει περισσότερο.
```
Evidence: «Ο πεινασμένος πάει πρώτος» did not say who begins; the hungry one is the player who takes two.

OLD:
```
Ποιος είναι ο μέγιστος αριθμός σοκολατών που μπορεί να πάρει η Σοφία, ανεξάρτητα από το πόσες ο Νίκος θα διαλέξει για αυτόν;</div>
```
NEW:
```
Ποιος είναι ο μέγιστος αριθμός σοκολατών που μπορεί να εξασφαλίσει η Σοφία, όπως κι αν παίξει ο Νίκος;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η Σοφία εξασφαλίζει $2mn$ σοκολάτες, δηλαδή τις μισές.</p>
<p style="text-align: justify;">Χρωματίζουμε το πλέγμα σαν σκακιέρα, με $2mn$ μαύρες και $2mn$ λευκές θέσεις. Κάθε ζευγάρι του Νίκου έχει μία μαύρη. Η Σοφία παίρνει κάθε φορά μία μαύρη, οπότε σε κάθε γύρο φεύγουν δύο μαύρες. Μετά από το πολύ $mn$ γύρους δεν μένει μαύρη, άρα ούτε γειτονικό ζευγάρι. Ο Νίκος παίρνει το πολύ $2mn$.</p>
<p style="text-align: justify;">Περισσότερες δεν μπορεί να πάρει η Σοφία. Ο Νίκος χωρίζει από την αρχή το κουτί σε $2mn$ ζευγάρια γειτονικών θέσεων και παίρνει κάθε φορά ένα άθικτο ζευγάρι. Σε κάθε γύρο χάνονται το πολύ δύο ζευγάρια, άρα παίζει τουλάχιστον $mn$ φορές και παίρνει τουλάχιστον $2mn$ σοκολάτες.</p>
</details>

```
Evidence: python (un10C_calc.py), full game search: boxes 2×2, 2×4, 2×6, 4×4 → Sofia 2, 4, 6, 8 = half of the box.


## 57 — cyclist Giannitsa–Pentalofos
OLD:
```
alt="Γιαννιτσά - Πεντάλοφος στο μοναστήρι"
```
NEW:
```
alt="Κινούμενο σκίτσο: ποδηλάτης με κράνος και γυαλιά πάνω σε ποδήλατο δρόμου"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
τι μέσο όρο ταχύητας θα πρέπει να έχει, αν υποθέσουμε ότι φεύγει πάντα την ίδια ώρα;</div>
```
NEW:
```
τι μέσο όρο ταχύτητας θα πρέπει να έχει, αν υποθέσουμε ότι φεύγει πάντα την ίδια ώρα;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Πρέπει να πάει με μέση ταχύτητα $24$ χλμ./ώρα.</p>
<p style="text-align: justify;">Έστω $d$ χιλιόμετρα η απόσταση. Οι δύο χρόνοι διαφέρουν κατά $2$ ώρες, άρα $$\frac{d}{20}-\frac{d}{30}=2,$$ δηλαδή $d=120$. Με $30$ χλμ./ώρα χρειάζεται $4$ ώρες, οπότε φεύγει στις $12$ το μεσημέρι.</p>
<p style="text-align: justify;">Για να φτάσει στις $5$ έχει στη διάθεσή του $5$ ώρες: $120:5=24$. Η απάντηση δεν είναι $25$, ο μέσος όρος των $20$ και $30$, γιατί ο χρόνος δεν είναι ανάλογος της ταχύτητας.</p>
</details>

```
Evidence: python (un10C_calc.py): «57 D 120 t30 4 speed 24». Typo «ταχύητας».


## 58 — elevator +8/−11
OLD:
```
alt="Ανσασέρ ιδιόρρυθμο"
```
NEW:
```
alt="Κουμπιά ασανσέρ με τους αριθμούς 16, 17, 18, 21, 22, 23, 26, 27, 28"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
σε ένα ουρανοξύστη $65$ ορόφων. Υπάρχει μόνο ένας ανελκυστήρας, ο οποίος άλλοτε λειτουργεί και άλλοτε δεν λειτουργεί καθόλου.
```
NEW:
```
σε έναν ουρανοξύστη $65$ ορόφων. Υπάρχει μόνο ένας ανελκυστήρας, ο οποίος άλλοτε κινείται και άλλοτε μένει ακίνητος.
```
Evidence: Grammar; the lift works by a rule (see the next edit).

OLD:
```
το ασανσέρ άλλες φορές ανεβαίνει $8$ ορόφους και άλλες δεν κινείται. Έτσι, αν πήρατε το ασανσέρ στον $63$ο όροφο, θα παραμείνετε στον $63$ο όροφο.
```
NEW:
```
το ασανσέρ ανεβαίνει ακριβώς $8$ ορόφους, αν υπάρχουν τόσοι, αλλιώς δεν κινείται. Έτσι, αν μπεις στο ασανσέρ στον $63$ο όροφο, θα μείνεις στον $63$ο όροφο.
```
Evidence: Statement made precise: the example of the text (from 63 it does not move, 63+8 = 71 > 65) shows that the lift moves whenever there is room.

OLD:
```
Όταν κάποιος θέλει να κατέβει, το ασανσέρ άλλες φορές κατεβαίνει $11$ ορόφους και άλλες μένει στον ίδιο όροφο χωρίς να κινείται.
```
NEW:
```
Όταν κάποιος θέλει να κατέβει, το ασανσέρ κατεβαίνει ακριβώς $11$ ορόφους, αν υπάρχουν τόσοι, αλλιώς μένει στον ίδιο όροφο.
```
Evidence: The same rule for the way down.

OLD:
```
i) Είναι δυνατόν να πάτε σε κάθε όροφο με ένα ασανσέρ που κινείται έτσι;
```
NEW:
```
i) Είναι δυνατόν να πάτε σε κάθε όροφο μόνο με αυτό το ασανσέρ;
```
Evidence: Wording.

OLD:
```
ii) 'Οταν παίρνετε το ασανσέρ από τον $1$ο όροφο, ποιους ορόφους πρέπει να επισκεφτείτε για να φτάσετε στον $60$ο όροφο;</div>
```
NEW:
```
ii) Από ποιους ορόφους μπορείτε να περάσετε για να φτάσετε από τον $1$ο στον $60$ο όροφο με τις λιγότερες διαδρομές;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">i) Ναι. Από τον $1$ο ανεβαίνουμε ανά $8$ ως τον $65$ο. Από εκεί, όταν είμαστε στους ορόφους $58$ ως $65$ κατεβαίνουμε $11$, αλλιώς ανεβαίνουμε $8$. Έτσι περνάμε από όλους τους ορόφους $47$ ως $65$. Κάθε χαμηλότερος όροφος βρίσκεται από κάποιον από αυτούς με διαδοχικές καθόδους των $11$ ορόφων.</p>
<p style="text-align: justify;">ii) Αν γίνουν $a$ άνοδοι και $b$ κάθοδοι, πρέπει $8a-11b=59$. Οι μικρότεροι μη αρνητικοί ακέραιοι είναι $a=17$ και $b=7$, άρα χρειάζονται τουλάχιστον $24$ διαδρομές. Μία τέτοια πορεία είναι: $1$, $9$, $17$, $25$, $33$, $41$, $49$, $57$, $65$, $54$, $62$, $51$, $59$, $48$, $56$, $64$, $53$, $61$, $50$, $58$, $47$, $55$, $63$, $52$, $60$.</p>
<p style="text-align: justify;">Δεν είναι η μοναδική· υπάρχουν και άλλες πορείες με $24$ διαδρομές.</p>
</details>

```
Evidence: python (un10C_calc.py), breadth-first search on floors 1–65: «58 reach 65 max 24 d60 24», 45308 shortest routes to floor 60, the first is the one given. 8·17 − 11·7 = 59. un10C_gen.py checks that the rule of (i) visits 47–65. The question «ποιους πρέπει» supposed one single route, so it now asks for a shortest one. Accent «'Οταν».


## 59 — cookie toll
OLD:
```
Πρέπει να διασχίσεις $7$ πόλεις ενδιάμεσα για να φτάσεις.
```
NEW:
```
Πρέπει να διασχίσετε $7$ πόλεις ενδιάμεσα για να φτάσετε.
```
Evidence: Singular/plural address in one paragraph.

OLD:
```
alt="Φορομπισκότα"
```
NEW:
```
alt="Σκίτσο: κόκκινο αυτοκίνητο με αποσκευές, τρία μπισκότα και φυλάκιο διοδίων, με την αγγλική επιγραφή «Can you solve this? Cookie toll puzzle»"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
<div class="n p" style="--tw-border-spacing-x: 0; --tw-border-spacing-y: 0; --tw-ring-color: rgb(59 130 246 / .5); --tw-ring-offset-color: #fff; --tw-ring-offset-shadow: 0 0 #0000; --tw-ring-offset-width: 0px; --tw-ring-shadow: 0 0 #0000; --tw-rotate: 0; --tw-scale-x: 1; --tw-scale-y: 1; --tw-scroll-snap-strictness: proximity; --tw-shadow-colored: 0 0 #0000; --tw-shadow: 0 0 #0000; --tw-skew-x: 0; --tw-skew-y: 0; --tw-translate-x: 0; --tw-translate-y: 0; background-color: white; box-sizing: inherit; color: rgba(0, 0, 0, 0.8); display: flex; font-family: medium-content-sans-serif-font, -apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Roboto, Oxygen, Ubuntu, Cantarell, &quot;Open Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif; justify-content: center;"><div class="df m dg dh di dj" style="--tw-border-spacing-x: 0; --tw-border-spacing-y: 0; --tw-ring-color: rgb(59 130 246 / .5); --tw-ring-offset-color: #fff; --tw-ring-offset-shadow: 0 0 #0000; --tw-ring-offset-width: 0px; --tw-ring-shadow: 0 0 #0000; --tw-rotate: 0; --tw-scale-x: 1; --tw-scale-y: 1; --tw-scroll-snap-strictness: proximity; --tw-shadow-colored: 0 0 #0000; --tw-shadow: 0 0 #0000; --tw-skew-x: 0; --tw-skew-y: 0; --tw-translate-x: 0; --tw-translate-y: 0; box-sizing: inherit; margin: 0px 24px; max-width: 680px; min-width: 0px; width: 680px;"></div></div>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αρκούν $2$ μπισκότα.</p>
<p style="text-align: justify;">Αν πριν από έναν έλεγχο έχουμε $x$ μπισκότα, μετά έχουμε $\dfrac{x}{2}+1$. Πηγαίνουμε από το τέλος προς την αρχή: για να μείνουν $2$ πρέπει $\dfrac{x}{2}+1=2$, δηλαδή $x=2$. Το ίδιο ισχύει σε καθέναν από τους $7$ ελέγχους.</p>
<p style="text-align: justify;">Κάθε φορά δίνουμε το ένα από τα δύο μπισκότα και μας το επιστρέφουν. Ο αριθμός $2$ είναι ο μόνος που οδηγεί σε $2$ στο τέλος, όσες πόλεις κι αν υπάρχουν στη διαδρομή.</p>
</details>

```
Evidence: python (un10C_calc.py): seven steps back from 2 with x → 2(x−1) give 2; search over the starts 1–1999 finds only 2. The replaced block is an empty box with copied Medium styles (min. width 680 px).


## 60 — collage with blackboard
OLD:
```
alt="Σωστά τα έκανα;"
```
NEW:
```
alt="Κολάζ: άντρας με σακάκι, καθισμένος με την πλάτη, κοιτάζει πίνακα γεμάτο μήτρες και ορίζουσες· γύρω άλλοι τύποι και παλιά σχέδια"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Ένας άντρας κάθεται μπροστά σε έναν γεμάτο πίνακα και αναρωτιέται: «Σωστά τα έκανα;»</div>
<div style="text-align: justify;">Στον πίνακα διακρίνονται μήτρες χωρισμένες σε μπλοκ, με μηδενικά μπλοκ $O$, και ορίζουσες της μορφής $|\lambda I-T|$, δηλαδή χαρακτηριστικά πολυώνυμα. Τα μηδενικά μπλοκ διευκολύνουν τον υπολογισμό: αν $A$ και $D$ είναι τετραγωνικές μήτρες, τότε $$T=\begin{pmatrix}A&amp;O\\ C&amp;D\end{pmatrix}$$ έχει χαρακτηριστικό πολυώνυμο $$|\lambda I-T|=|\lambda I-A|\cdot|\lambda I-D|.$$ Για παράδειγμα, η μήτρα $\begin{pmatrix}2&amp;0\\ 5&amp;3\end{pmatrix}$ δίνει $(\lambda-2)(\lambda-3)$.</div>
</article>
```
Evidence: The post was a bare picture. The blackboard was read in an enlarged crop: «R = (O O / M …)», «|λI−T|», «(right mult. in a²)». sympy (un10C_gen.py): charpoly of [[2,0],[5,3]] = λ²−5λ+6 = (λ−2)(λ−3); the block rule holds for a symbolic 2+2 block matrix.


## 61 — Perelman interview
OLD:
```
Ο Γκριγκόρι Πέρελμαν έφθασε στην απόδειξη της εικασίας του Πουανκαρέ, προσπαθώντας να κατανοήσει πώς ο Χριστός περπατούσε επάνω στο νερό.</div>
```
NEW:
```
Τον Απρίλιο του 2011 δημοσιεύτηκε στη Ρωσία μια συνέντευξη που αποδόθηκε στον Γκριγκόρι Πέρελμαν. Εκεί λέει ότι ως μαθητής προσπάθησε να υπολογίσει πώς ο Χριστός περπατούσε επάνω στο νερό. Η γνησιότητα της συνέντευξης αμφισβητείται: την επόμενη μέρα η <a href="https://snob.ru/news/37858/">Μάσα Γκέσεν</a>, που έχει γράψει βιογραφία του Πέρελμαν, δημοσίευσε κατάλογο με έξι λάθη της, και αρκετοί δημοσιογράφοι τη θεωρούν πλαστή. Ακολουθεί το κείμενο της Καθημερινής εκείνης της ημέρας.</div>
```
Evidence: https://snob.ru/news/37858/ : «Маша Гессен 29 апреля 2011 г. … 6 странных ошибок в «интервью Перельмана» … Кажется, это не совсем так»; en.wikipedia «Grigori Perelman»: «A number of journalists believe that Zabrovsky's interview is most likely a fake». Biography by Gessen: «Perfect Rigor», 2009 (same article). The old sentence gave the claim of the contested interview as a fact; the interview itself speaks of a school-time exercise.

OLD:
```
alt="Η εικασία του Πουανκαρέ αποδείχτηκε χάρη στο θαύμα του Χριστού"
```
NEW:
```
alt="Ο Γκριγκόρι Πέρελμαν μπροστά σε μαυροπίνακα με τύπους"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
δημοσιεύει σήμερα η εφημερίδα Komsomolskaia Pravda
```
NEW:
```
δημοσίευσε στις 28 Απριλίου 2011 η εφημερίδα Komsomolskaya Pravda
```
Evidence: Date: en.wikipedia, reference «Veligzhanina, Anna, 28 April 2011 … Komsomolskaya Pravda»; «σήμερα» is out of date.

OLD:
```
ο οποίος μέχρι σήμερα αρνείτο
```
NEW:
```
ο οποίος μέχρι τότε αρνείτο
```
Evidence: Time reference of 2011.

OLD:
```
δεν δέχθηκε πέρυσι το χρηματικό βραβείο
```
NEW:
```
δεν δέχθηκε το 2010 το χρηματικό βραβείο
```
Evidence: en.wikipedia: «On 1 July 2010, he rejected the prize of $1 million».

OLD:
```
για τη ανάρτηση
```
NEW:
```
για την ανάρτηση
```
Evidence: Typo.

OLD:
```
Έπειτα από εβδομάδες αναμονής, ανακοίνωσε
```
NEW:
```
Την 1η Ιουλίου 2010 ανακοίνωσε
```
Evidence: en.wikipedia: award announced «On 18 March 2010», «On 1 July 2010, he rejected the prize»: three and a half months, not weeks.


## 63 — call against the loan agreement 2012
OLD:
```
alt="▪ ΤΟ ΓΝΩΡΙΖΕΤE;"
```
NEW:
```
alt="Ο Μίκης Θεοδωράκης με σηκωμένο το χέρι την ώρα που μιλά"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
Μήνυμα ξεσηκωμού για να μην ψηφιστεί η δανειακή σύμβαση , την οποία χαρακτηρίζουν «θανατική καταδίκη της πατρίδας μας», στέλνουν οι επικεφαλής του μετώπου Ε.ΛΑ.ΔΑ.<br />
```
NEW:
```
(Είδηση της 9ης Φεβρουαρίου 2012.) Μήνυμα ξεσηκωμού για να μην ψηφιστεί η δανειακή σύμβαση, την οποία χαρακτηρίζουν «θανατική καταδίκη της πατρίδας μας», στέλνουν οι επικεφαλής του μετώπου ΕΛ.ΛΑ.Δ.Α. (Ελληνική Λαϊκή Δημοκρατική Αντίσταση).<br />
```
Evidence: Date = date of the post. Name: letter of M. Theodorakis, https://www.in.gr/2015/01/08/greece/analytiki-topothetisi-toy-miki-theodwraki-gia-ton-syriza/ : «στις αρχές του 2012 … το Μέτωπο ΕΛ.ΛΑ.Δ.Α. (Ελληνική Λαϊκή Δημοκρατική Αντίσταση)».

OLD:
```
Ο μουσικοσυνθέτης Μίκης Θεοδωράκης , το
```
NEW:
```
Ο μουσικοσυνθέτης Μίκης Θεοδωράκης, το
```
Evidence: Space before a comma.

OLD:
```
προς τους βουλευτές , ζητώντας
```
NEW:
```
προς τους βουλευτές, ζητώντας
```
Evidence: Space before a comma.

OLD:
```
ΤΟ ΓΝΩΡΙΖΕΤΕ;</span>"</div>
```
NEW:
```
ΤΟ ΓΝΩΡΙΖΕΤΕ</span>».</div>
<div style="text-align: justify;">Η Βουλή ενέκρινε τη δανειακή σύμβαση στη συνεδρίαση της 12ης Φεβρουαρίου 2012 με 199 ψήφους υπέρ και 74 κατά.</div>
```
Evidence: The quotation opened with « and closed with "; the sentence is not a question. Outcome: https://www.tovima.gr/2012/02/12/politics/nai-sto-mnimonio-apo-199-boyleytes-kai-oxi-apo-74/ : «υπερψηφίστηκε με 199 ψήφους η νέα δανειακή σύμβαση», title «… και «όχι» από 74».


## 64 — Easter chants
OLD:
```
<div style="text-align: center;">Χριστός Ανέστη !</div>
```
NEW:
```
<div style="text-align: center;">Χριστός Ανέστη!</div>
<div style="text-align: justify;">Το βίντεο έχει ψαλμωδίες του Πάσχα από την Ιερά Μονή Βατοπαιδίου του Αγίου Όρους. Ο τίτλος του στο YouTube είναι γραμμένος σε τέσσερις γλώσσες, αγγλικά, ρουμανικά, ελληνικά και ρωσικά, και το κανάλι λέγεται The World of Byzantium (Bizantine Music). Η ανάρτηση έγινε το Μεγάλο Σάββατο, 23 Απριλίου 2022. Το Πάσχα των Ορθοδόξων εκείνη τη χρονιά ήταν στις 24 Απριλίου.</div>
```
Evidence: un10_links.txt (oEmbed 200): title «Easter Sunday ☦ Duminica Sfintei Învieri(Sfintele Paști) ☦ Άγιον Πάσχα ☦ Пасхальное воскресенье», channel «The World of Byzantium (Bizantine Music)». python (un10C_calc.py): Orthodox Easter 2022 = 2022-04-24. The monastery is named by the old title of the post.


## 65 — letter of Metropolitan Ioel
OLD:
```
<a href="http://www.blogger.com/post-create.g?blogID=7136655045781905113" name="more"></a>
```
NEW:
```

```
Evidence: Empty link to a private Blogger editing page.

OLD:
```
alt="Επιστολή του Μητροπολίτου Εδέσσης Πέλλης και Αλμωπίας κ. Ιωήλ στην Πρόεδρο του Αρείου Πάγου για τον Γέροντα Εφραίμ"
```
NEW:
```
alt="Ο Μητροπολίτης Εδέσσης, Πέλλης και Αλμωπίας Ιωήλ με επανωκαλύμμαυχο, εγκόλπιο και ράβδο"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
majoris(τὸ
```
NEW:
```
majoris (τὸ
```
Evidence: Missing space.

OLD:
```
Ὁ Ἐδέσσης, Πέλλης καὶ Ἀλμωπίας ΙΩΗΛ</span></b></div>
```
NEW:
```
Ὁ Ἐδέσσης, Πέλλης καὶ Ἀλμωπίας ΙΩΗΛ</span></b></div><div style="text-align: justify;">Σημείωση: στις 21 Μαρτίου 2017 αθωώθηκαν όλοι οι κατηγορούμενοι στην υπόθεση της Μονής Βατοπαιδίου, ανάμεσά τους και ο π. Εφραίμ.</div>
```
Evidence: https://www.tovima.gr/2017/03/21/society/athwoi-oloi-oi-katigoroymenoi-stin-ypothesi-tis-monis-batopaidioy/ : «Αθώοι όλοι οι κατηγορούμενοι», «η σημερινή απόφαση του Δικαστηρίου που αθώωσε τον Γέροντα Εφραίμ». The post speaks of a detention and names a living person, so the outcome belongs to it. The letter itself is unchanged.


## 66 — chapel photograph
OLD:
```
alt="Καλή και ευλογημένη Κυριακή !"
```
NEW:
```
alt="Κάτασπρο εκκλησάκι με τρούλο, μαρμάρινο καμπαναριό και γαλάζιες πόρτες, στολισμένο με σημαίες"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
<div style="text-align: center;">Εκκλησάκι της Αγίας Θέκλας, στον Πύργο της Τήνου.</div>
```
NEW:
```
<div style="text-align: center;">Καλή και ευλογημένη Κυριακή!</div>
<div style="text-align: center;">Εκκλησάκι της Αγίας Θέκλας, στον Πύργο της Τήνου.</div>
```
Evidence: The greeting of the old title is kept in the text.


## 68 — percentage of the year
OLD:
```
Το 2024 κατά 48.63% έχει παρέλθει [188 ημέρες υπολείπονται].</div>
```
NEW:
```
Καλή και ευλογημένη ημέρα! Σήμερα, 26 Ιουνίου 2024, έχει περάσει το 48,63% του έτους και μένουν 188 ημέρες.</div>
```
Evidence: Decimal comma, date and the greeting of the old title. python (un10C_calc.py): «68 178 48.63387978142077 188».

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Το 2024 είναι δίσεκτο, άρα έχει $366$ ημέρες, και η 26η Ιουνίου είναι η $178$η: $$\frac{178}{366}\approx 0{,}4863,\qquad 366-178=188.$$ Το $50\%$ συμπληρώνεται μετά από $183$ ημέρες, δηλαδή με το τέλος της 1ης Ιουλίου.</div>
</article>
```
Evidence: python (un10C_calc.py): 26 June = day 178, 178/366 = 48.6338 %, 188 days left; 1 July 2024 = day 183. The half-year fact comes from the deleted post un10#67.

OLD:
```
alt="Καλή και ευλογημένη ημέρα!"
```
NEW:
```
alt="Μπάρα προόδου με την επιγραφή «2024 Progress Bar», γεμάτη σχεδόν ως τη μέση"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.


## 69 — wishes 2014
OLD:
```
2014 να είναι μία χρονιά ήρεμη, δημιουργική και χαρούμενη.<br />
```
NEW:
```
2014 να είναι μία χρονιά ήρεμη, δημιουργική και χαρούμενη. Καλή χρονιά!<br />
```
Evidence: The greeting of the old title is kept in the text.

OLD:
```
alt="Καλή Χρονιά"
```
NEW:
```
alt="Ο αριθμός 2014 με μεγάλα πολύχρωμα ψηφία"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
</a></div>
</div>
</div>
```
NEW:
```
</a></div>
</div>
<div style="text-align: justify;">Το 2014 βρίσκεται στη μέση μιας τριάδας διαδοχικών αριθμών που είναι όλοι γινόμενα τριών διαφορετικών πρώτων: $$\begin{aligned}2013&amp;=3\cdot 11\cdot 61\\ 2014&amp;=2\cdot 19\cdot 53\\ 2015&amp;=5\cdot 13\cdot 31\end{aligned}$$</div>
</div>
```
Evidence: sympy factorint (un10C_calc.py): {2,19,53}, {3,11,61}, {5,13,31}. The post was only a greeting; one line of mathematics about the number in the picture.


## 70 — countdown 2024
OLD:
```
<div style="text-align: center;"><span style="font-size: large;">$(10+(9+8 \times 7) \times 6) \times 5+4 \times 3 \times 2 \times 1 =2024$</span></div>
```
NEW:
```
<div style="text-align: center;">Καλή χρονιά! Το 2024 με τους αριθμούς από το 10 ως το 1, στη σειρά:</div>
<div>$$\begin{aligned}2024=\;&amp;\bigl(10+(9+8\times 7)\times 6\bigr)\times 5\\ &amp;+4\times 3\times 2\times 1\end{aligned}$$</div>
<div style="text-align: center;">Πράγματι, $9+56=65$, $10+390=400$, $400\times 5=2000$ και $2000+24=2024$.</div>
```
Evidence: python (un10C_calc.py): «70 2024». Layout: the formula in large type is wider than a 390 px screen.

OLD:
```
alt="Μια ειδική αντίστροφη μέτρηση για το 2024. Καλή χρονιά !"
```
NEW:
```
alt="Κινούμενη εικόνα: το 2024 με χρυσά ψηφία και μια κόκκινη χριστουγεννιάτικη μπάλα στη θέση του μηδενός"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.


## 71 — 2023 from its digits
OLD:
```
Χρόνια πολλά και ευλογημένα σε όλους τους αγαπητούς φίλους ! Υγεία, χαρά και ειρήνη στις καρδιές όλων !
```
NEW:
```
<div style="text-align: justify;">Αίσιον και ευτυχές το 2023! Χρόνια πολλά και ευλογημένα σε όλους τους αγαπητούς φίλους! Υγεία, χαρά και ειρήνη στις καρδιές όλων!</div>
```
Evidence: Spaces before the exclamation marks; the greeting of the old title is kept in the text.

OLD:
```
<div style="text-align: center;">$$2023=(2+0+2+3)(2^2+0^2+2^2+3^2)^2$$</div>
```
NEW:
```
<div>$$\begin{aligned}2023&amp;=(2+0+2+3)\\ &amp;\quad\times(2^2+0^2+2^2+3^2)^2\\ &amp;=7\cdot 17^2\end{aligned}$$</div>
<div style="text-align: justify;">Το 2023 είναι το άθροισμα των ψηφίων του επί το τετράγωνο του αθροίσματος των τετραγώνων τους.</div>
```
Evidence: python (un10C_calc.py): «71 2023»; factorint(2023) = 7·17². Layout for 390 px.

OLD:
```
alt="Αίσιον και Ευτυχές το 2023 !"
```
NEW:
```
alt="Ο αριθμός 2023 με μεγάλα πολύχρωμα ψηφία"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.


## 72 — countdown 2025
OLD:
```
alt="Εύχομαι αγάπη, υγεία, χαρά, και δημιουργικότητα για το 2025, σε όλους του αγαπητούς φίλους του eisatopon !"
```
NEW:
```
alt="Χιονάνθρωπος με σκούφο και κασκόλ κρατά κόκκινη καρδιά με τον αριθμό 2025"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
alt="Εύχομαι αγάπη, υγεία, χαρά, και δημιουργικότητα για το 2025, σε όλους του αγαπητούς φίλους του eisatopon ! - Εικόνα 2"
```
NEW:
```
alt="Κινούμενη εικόνα που γράφει την παράσταση με τους αριθμούς από το 10 ως το 1 και το αποτέλεσμα 2025"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Εύχομαι αγάπη, υγεία, χαρά και δημιουργικότητα για το 2025 σε όλους τους αγαπητούς φίλους του eisatopon!</div>
<div style="text-align: justify;">Η κινούμενη εικόνα φτιάχνει το 2025 με τους αριθμούς από το 10 ως το 1, στη σειρά: $$\begin{aligned}2025=\;&amp;(10\times 9\times 8\times 7:6:5\times 4+3)\\ &amp;\times(2+1)\end{aligned}$$ Οι πολλαπλασιασμοί και οι διαιρέσεις γίνονται από αριστερά προς τα δεξιά: $5040:6=840$, $840:5=168$, $168\times 4=672$. Έπειτα $672+3=675$ και $675\times 3=2025$.</div>
</article>
```
Evidence: All 45 frames of the GIF were read: «(10 × 9 × 8 × 7 ÷ 6 ÷ 5 × 4 + 3) × (2 + 1) = 2025». python (un10C_calc.py): «72 2025.0». The wish was only in the title.


## 73 — New Year carols
OLD:
```
ζαχαροκάρνο, ζυμωτή
```
NEW:
```
ζαχαροκάντιο ζυμωτή
```
Evidence: https://www.in.gr/2024/12/27/greece/protoxronia-giati-leme-ta-kalanta-oi-parallages-ton-stixon-kai-ethimo/ : «Βαστά εικόνα και χαρτί, Ζαχαροκάντιο ζυμωτή».

OLD:
```
alt="▪ Άγιος Βασίλης έρχεται.."
```
NEW:
```
alt="Σκίτσο του Άγιου Βασίλη με αγκαλιά γεμάτη δώρα και παιχνίδια, νύχτα στο χιόνι"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
border="0" src="http://t2.gstatic.com/images?q=tbn:ANd9GcRxU-hcQXqPMXeUcVGLyeVXzPpUKMzkm6ZTAF8KB2fWi2Uznf0I
```
NEW:
```
border="0" src="https://t2.gstatic.com/images?q=tbn:ANd9GcRxU-hcQXqPMXeUcVGLyeVXzPpUKMzkm6ZTAF8KB2fWi2Uznf0I
```
Evidence: The page is https; the picture came over http (curl of the https address below).


## 74 — Easter 2017
OLD:
```
Εύχοµαι ολόψυχα σε όλους σας χρόνια πολλά, ευλογηµένα και αναστάσιµα.</div>
```
NEW:
```
Χριστός Ανέστη! Εύχομαι ολόψυχα σε όλους σας χρόνια πολλά, ευλογημένα και αναστάσιμα.</div>
<div style="text-align: justify;">Το 2017 Ορθόδοξοι και Καθολικοί γιόρτασαν το Πάσχα την ίδια ημέρα, στις 16 Απριλίου. Η επόμενη κοινή ημερομηνία ήταν η 20ή Απριλίου 2025.</div>
```
Evidence: The sign µ (micro) in place of μ; the greeting of the old title is kept. python (un10C_calc.py), Orthodox and Gregorian computus 2017–2039: equal in 2017 (16 April), next in 2025 (20 April).

OLD:
```
alt="Αποτέλεσμα εικόνας για άγιο φως λαμπάδα"
```
NEW:
```
alt="Άνθρωποι με αναμμένες λαμπάδες τη νύχτα της Ανάστασης"
```
Evidence: The picture was viewed; the old alt text only repeated the old title.

OLD:
```
src="http://www.thetoc.gr/
```
NEW:
```
src="https://www.thetoc.gr/
```
Evidence: curl: the http address redirects to https, 200 image/jpeg.


## TITLE 50: Δύο πεζοπόροι συναντιούνται στις 3 μ.μ.: Πότε φτάνει ο δεύτερος στο Α;
## TITLE 51: Ο άντρας που ξεκίνησε με τα πόδια από τον σταθμό: Πόση ώρα περπάτησε; (Martin Gardner)
## TITLE 52: Τρένα σε κυκλική γραμμή: Πόσα συναντά κάθε ταξιδιώτης; (Lewis Carroll)
## TITLE 53: Δίδυμοι, ένας ψεύτης και ένας ειλικρινής: Ποια ερώτηση τριών λέξεων δείχνει ποιος είναι;
## TITLE 54: Τέσσερα αδέλφια και τα χαμένα μπισκότα: Ποιος τα πήρε, αν μόνο αυτός λέει ψέματα;
## TITLE 55: Μήνυμα 76 χαρακτήρων σε ένα λεπτό: Πόσες φορές πατήθηκε το Backspace;
## TITLE 56: Σοκολάτες σε πλέγμα 2m × 2n: Πόσες εξασφαλίζει όποιος παίρνει μία κάθε φορά;
## TITLE 57: Ποδηλάτης από τα Γιαννιτσά στον Πεντάλοφο: Με ποια ταχύτητα φτάνει ακριβώς στις 5;
## TITLE 58: Ασανσέρ που ανεβαίνει 8 και κατεβαίνει 11 ορόφους: Πώς πάμε από τον 1ο στον 60ό;
## TITLE 59: Διόδια με μπισκότα σε 7 πόλεις: Με πόσα ξεκινάμε για να φτάσουν 2 στη γιαγιά;
## TITLE 60: «Σωστά τα έκανα;»: Κολάζ με έναν πίνακα γεμάτο μήτρες και ορίζουσες
## TITLE 61: Πέρελμαν: Η αμφισβητούμενη συνέντευξη για τον Χριστό που περπατά στο νερό
## TITLE 63: Φεβρουάριος 2012: Θεοδωράκης, Γλέζος και Κασιμάτης κατά της δανειακής σύμβασης
## TITLE 64: Ψαλμωδίες του Πάσχα από την Ιερά Μονή Βατοπαιδίου (βίντεο)
## TITLE 65: Επιστολή του Μητροπολίτη Εδέσσης Ιωήλ στον Άρειο Πάγο για τον Γέροντα Εφραίμ (2011)
## TITLE 66: Εκκλησάκι της Αγίας Θέκλας στον Πύργο της Τήνου: Φωτογραφία και ευχή για την Κυριακή
## TITLE 68: Πόσο τοις εκατό του 2024 είχε περάσει στις 26 Ιουνίου;
## TITLE 69: Ευχές για το 2014, έναν αριθμό με τρεις διαφορετικούς πρώτους παράγοντες
## TITLE 70: Το 2024 ως αντίστροφη μέτρηση: Μία παράσταση με τους αριθμούς από το 10 ως το 1
## TITLE 71: Το 2023 από τα ψηφία του: (2+0+2+3)(2²+0²+2²+3²)²
## TITLE 72: Ευχές για το 2025 με μία αντίστροφη μέτρηση από το 10 ως το 1
## TITLE 73: Κάλαντα Πρωτοχρονιάς: Οι στίχοι του «Αρχιμηνιά κι αρχιχρονιά»
## TITLE 74: Χριστός Ανέστη! Ευχές για το κοινό Πάσχα της 16ης Απριλίου 2017

## UNVERIFIED
- 66: that the photograph shows the chapel of Agia Thekla in Pyrgos of Tinos. Three web searches found only a church of this name in Megas Gialos of Syros and an archaeological site on Tinos. The caption is the author's and was left as it is.
- 64: that the chants are by the monks of Vatopedi. This is stated only by the old title of the post; YouTube does not serve the description to scripts.
- 65: the text of the letter was not found elsewhere; it was left unchanged.
- 63: the quotations «θανατική καταδίκη της πατρίδας μας» and the text of the Σπίθα letter were not found elsewhere; the defencenet.gr credit stays.

## NOTES
- 61: the link to portal.kathimerini.gr answers 403 to scripts (bot block or closed); it is the source credit and was left.
- 60: the man in the photograph is not named in the post and was not identified here.
- 58: the text said that the lift «sometimes» moves; the answer needs the rule «moves whenever there is room», which the example of the 63rd floor shows.

## LABELS
- 50: Γρίφοι | Εξισώσεις
- 51: Γρίφοι
- 52: Γρίφοι
- 53: Γρίφοι | Λογική
- 54: Γρίφοι | Λογική
- 55: Γρίφοι | Συστήματα
- 56: Γρίφοι | Συνδυαστική | Θεωρία Παιγνίων
- 57: Γρίφοι | Εξισώσεις
- 58: Γρίφοι | Αριθμητική
- 59: Γρίφοι | Αριθμητική
- 60: Γραμμική Άλγεβρα | Χιούμορ
- 61: Άρθρα | Θεός
- 63: Διάφορα
- 64: Θεός | Video
- 65: Θεός
- 66: Θεός
- 68: Αριθμητική
- 69: Αριθμοί | Πρώτοι αριθμοί
- 70: Αριθμοί | Αριθμητική
- 71: Αριθμοί | Αριθμητική
- 72: Αριθμοί | Αριθμητική
- 73: Διάφορα
- 74: Θεός

## DESC
- 50: Δύο πεζοπόροι ξεκινούν στις 12 από τα δύο άκρα ενός μονοπατιού και συναντιούνται στις 3. Από τη διαφορά των αφίξεων βρίσκουμε πότε φτάνει ο δεύτερος.
- 51: Ένας άντρας φτάνει μία ώρα νωρίτερα στον σταθμό και ξεκινά με τα πόδια. Γυρίζουν σπίτι 10 λεπτά νωρίτερα· πόση ώρα περπάτησε;
- 52: Τρένα ξεκινούν κάθε 15 λεπτά προς τις δύο κατευθύνσεις μιας κυκλικής γραμμής. Πόσα συναντά καθένας από δύο ταξιδιώτες; Πρόβλημα του Lewis Carroll.
- 53: Ο ένας δίδυμος λέει πάντα ψέματα και ο άλλος πάντα αλήθεια. Με μία ερώτηση το πολύ τριών λέξεων πρέπει να μάθεις με ποιον μιλάς.
- 54: Τέσσερα αδέλφια κάνουν από μία δήλωση για τα μπισκότα που χάθηκαν. Μόνο αυτός που τα πήρε λέει ψέματα. Λύση με όλες τις περιπτώσεις, σε δύο γλώσσες.
- 55: Η Σοφία πληκτρολογεί επί ένα λεπτό, 2 πλήκτρα το δευτερόλεπτο, και στέλνει 76 χαρακτήρες. Πόσες φορές πάτησε το Backspace;
- 56: Ο Νίκος παίρνει δύο γειτονικές σοκολάτες και η Σοφία μία κάθε φορά, από κουτί 2m × 2n. Λύση με χρωματισμό σκακιέρας και χωρισμό σε ζευγάρια.
- 57: Με 30 χλμ./ώρα ο ποδηλάτης φτάνει στις 4 και με 20 χλμ./ώρα στις 6. Ποια μέση ταχύτητα χρειάζεται για να φτάσει ακριβώς στις 5;
- 58: Σε ουρανοξύστη 65 ορόφων το ασανσέρ ανεβαίνει μόνο 8 ή κατεβαίνει μόνο 11 ορόφους. Φτάνει παντού; Ποια πορεία οδηγεί από τον 1ο στον 60ό;
- 59: Σε κάθε μία από 7 πόλεις δίνουμε τα μισά μπισκότα και μας επιστρέφουν ένα. Με πόσα πρέπει να ξεκινήσουμε για να φτάσουμε με ακριβώς 2;
- 60: Κολάζ με έναν άντρα μπροστά σε γεμάτο πίνακα, και πώς τα μηδενικά μπλοκ μιας μήτρας απλοποιούν το χαρακτηριστικό πολυώνυμο.
- 61: Κείμενο της Καθημερινής του 2011 για μια συνέντευξη που αποδόθηκε στον Γκριγκόρι Πέρελμαν και της οποίας η γνησιότητα αμφισβητείται.
- 63: Είδηση της 9ης Φεβρουαρίου 2012: το κάλεσμα των Θεοδωράκη, Γλέζου και Κασιμάτη και η επιστολή της Σπίθας προς τους βουλευτές.
- 64: Βίντεο με ψαλμωδίες του Πάσχα από την Ιερά Μονή Βατοπαιδίου του Αγίου Όρους, από το κανάλι The World of Byzantium.
- 65: Επιστολή της 28ης Δεκεμβρίου 2011 του Μητροπολίτη Εδέσσης Ιωήλ προς την Πρόεδρο του Αρείου Πάγου για την προφυλάκιση του π. Εφραίμ.
- 66: Φωτογραφία από το εκκλησάκι της Αγίας Θέκλας στον Πύργο της Τήνου, με την ευχή για μια καλή και ευλογημένη Κυριακή.
- 68: Η 26η Ιουνίου είναι η 178η ημέρα του δίσεκτου 2024. Υπολογίζουμε το ποσοστό του έτους που πέρασε και πότε συμπληρώνεται το 50%.
- 69: Ευχές του eisatopon για το 2014 και μια ιδιότητα της τριάδας 2013, 2014, 2015: καθένας είναι γινόμενο τριών διαφορετικών πρώτων.
- 70: Ευχές για το 2024 με μία παράσταση που χρησιμοποιεί τους αριθμούς 10, 9, 8, …, 1 στη σειρά, και ο έλεγχός της βήμα βήμα.
- 71: Ευχές για το 2023, που ισούται με το άθροισμα των ψηφίων του επί το τετράγωνο του αθροίσματος των τετραγώνων τους.
- 72: Ευχές για το 2025 και μία παράσταση με τους αριθμούς από το 10 ως το 1 που δίνει 2025, με τις πράξεις βήμα βήμα.
- 73: Οι στίχοι από τα κάλαντα της Πρωτοχρονιάς «Αρχιμηνιά κι αρχιχρονιά», με τον Άγιο Βασίλη από την Καισαρεία.
- 74: Πασχαλινές ευχές του 2017, χρονιάς με κοινό Πάσχα Ορθοδόξων και Καθολικών στις 16 Απριλίου.
