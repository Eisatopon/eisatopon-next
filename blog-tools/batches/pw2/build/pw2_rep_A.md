## 0 — Κολλητική ταινία 20 m και 80 m: Πόση γίνεται η εξωτερική ακτίνα του ρολού;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Μια κολλητική ταινία είναι τυλιγμένη γύρω από κυλινδρικό πυρήνα ακτίνας \(3\) cm. Ένα ρολό με \(20\) m ταινίας έχει εξωτερική ακτίνα \(4\) cm.</p>
<p><strong>Πόση είναι, με προσέγγιση εκατοστού, η εξωτερική ακτίνα ενός ρολού με \(80\) m ταινίας;</strong></p>
<p><em>Πηγή: Senior Mathematical Challenge, 2000</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Το πάχος της ταινίας είναι σταθερό, άρα το μήκος της είναι ανάλογο του εμβαδού του δακτυλίου που φαίνεται στο πλάι του ρολού.</p>
<p>Για τα \(20\) m το εμβαδόν είναι \(\pi(4^2-3^2)=7\pi\) cm². Για τα \(80\) m είναι τετραπλάσιο, δηλαδή \(28\pi\) cm².</p>
<p>Αν \(R\) είναι η νέα ακτίνα, τότε \(\pi(R^2-9)=28\pi\), οπότε \(R^2=37\) και \(R=\sqrt{37}\approx 6{,}08\).</p>
<p>Με προσέγγιση εκατοστού η ακτίνα είναι <strong>6 cm</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: √37 = 6,083

## 2 — Το 26 διαιρείται με τον N και αφήνει υπόλοιπο 2: Άθροισμα των τιμών του N
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Όταν το \(26\) διαιρείται με τον θετικό ακέραιο \(N\), το υπόλοιπο είναι \(2\).</p>
<p><strong>Ποιο είναι το άθροισμα όλων των δυνατών τιμών του \(N\);</strong></p>
<p><em>Πηγή: Junior Mathematical Challenge, 2002</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Αφού το υπόλοιπο είναι \(2\), ο \(N\) διαιρεί το \(26-2=24\) και είναι μεγαλύτερος από το \(2\).</p>
<p>Οι διαιρέτες του \(24\) που ξεπερνούν το \(2\) είναι οι \(3, 4, 6, 8, 12, 24\).</p>
<p>Το άθροισμά τους είναι \(3+4+6+8+12+24=\) <strong>57</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: απαρίθμηση N = 1–26 δίνει 3, 4, 6, 8, 12, 24, άθροισμα 57

## 4 — Πολύγωνο με διπλάσιες διαγωνίους από πλευρές: Πόσες πλευρές έχει;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Ένα πεντάγωνο έχει \(5\) πλευρές και \(5\) διαγωνίους. Ένα άλλο πολύγωνο έχει διπλάσιες διαγωνίους από όσες είναι οι πλευρές του.</p>
<p><strong>Πόσες πλευρές έχει αυτό το πολύγωνο;</strong></p>
<p><em>Πηγή: Junior Mathematical Challenge, 2002</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Από κάθε κορυφή ενός πολυγώνου με \(n\) πλευρές ξεκινούν \(n-3\) διαγώνιοι και κάθε διαγώνιος μετριέται δύο φορές. Άρα οι διαγώνιοι είναι \(\frac{n(n-3)}{2}\).</p>
<p>Θέλουμε \(\frac{n(n-3)}{2}=2n\). Αφού \(n\neq 0\), προκύπτει \(n-3=4\), δηλαδή \(n=7\).</p>
<p>Το πολύγωνο έχει <strong>7 πλευρές</strong> (και \(14\) διαγωνίους).</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: n(n−3) = 4n για 3 ≤ n < 99 μόνο στο n = 7

## 6 — Γωνία μέσα σε κανονικό εννεάγωνο από μία κορυφή προς την απέναντι πλευρά
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Το σχήμα δείχνει ένα κανονικό πολύγωνο με εννέα πλευρές (εννεάγωνο).</p>
<p><strong>Πόσες μοίρες είναι η γωνία που έχει σημειωθεί;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2000</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Οι κορυφές του κανονικού εννεαγώνου βρίσκονται σε κύκλο και κάθε πλευρά αντιστοιχεί σε τόξο \(\frac{360^\circ}{9}=40^\circ\).</p>
<p>Η σημειωμένη γωνία έχει κορυφή σε κορυφή του πολυγώνου και οι πλευρές της περνούν από τα άκρα της απέναντι πλευράς. Είναι λοιπόν εγγεγραμμένη σε τόξο \(40^\circ\).</p>
<p>Άρα η γωνία είναι \(\frac{40^\circ}{2}=\) <strong>20°</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: γωνία από συντεταγμένες των κορυφών = 20°

## 7 — Κύβος 5 × 5 × 5 με δεκαπέντε τρύπες: Πόσοι μικροί κύβοι απομένουν;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Ένας μεγάλος κύβος \(5\times5\times5\) σχηματίζεται από μικρούς κύβους \(1\times1\times1\) κολλημένους μεταξύ τους.</p>
<p>Ανοίγουμε πέντε τρύπες που διαπερνούν τον μεγάλο κύβο από πάνω ως κάτω, πέντε από μπροστά ως πίσω και πέντε από αριστερά ως δεξιά, όπως στο σχήμα.</p>
<p><strong>Πόσοι μικροί κύβοι απομένουν;</strong></p>
<p><em>Πηγή: Junior Mathematical Challenge, 1998</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Σε κάθε έδρα οι τρύπες βρίσκονται στο κέντρο και στα τέσσερα τετράγωνα που το αγγίζουν διαγώνια. Μετράμε πόσοι κύβοι αφαιρούνται σε κάθε οριζόντια στρώση.</p>
<p>1η και 5η στρώση: μόνο οι κατακόρυφες τρύπες, άρα \(5\) κύβοι στην καθεμία.</p>
<p>2η και 4η στρώση: δύο γραμμές και δύο στήλες αφαιρούν \(4\cdot5-4=16\) κύβους και η κεντρική κατακόρυφη τρύπα έναν ακόμη, άρα \(17\) στην καθεμία.</p>
<p>3η στρώση: η μεσαία γραμμή και η μεσαία στήλη αφαιρούν \(9\) κύβους και οι τέσσερις άλλες κατακόρυφες τρύπες \(4\), άρα \(13\).</p>
<p>Αφαιρούνται \(5+17+13+17+5=57\) κύβοι και απομένουν \(125-57=\) <strong>68</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: καταμέτρηση στα 125 κελιά, στρώσεις 5, 17, 13, 17, 5 → 68

## 8 — Πέντε διαδοχικοί άρτιοι ακέραιοι με άθροισμα 60: Ποιος είναι ο μικρότερος;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Το άθροισμα πέντε διαδοχικών άρτιων ακεραίων είναι \(60\).</p>
<p><strong>Ποιος είναι ο μικρότερος από τους πέντε αριθμούς;</strong></p>
<p><em>Πηγή: Senior Mathematical Challenge, 1998</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Οι πέντε αριθμοί ισαπέχουν, άρα ο μεσαίος είναι ο μέσος όρος τους: \(60:5=12\).</p>
<p>Οι αριθμοί είναι \(8, 10, 12, 14, 16\) και ο μικρότερος είναι το <strong>8</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 8 + 10 + 12 + 14 + 16 = 60, μοναδική λύση

## 10 — Ο Δούκας της Υόρκης ανεβαίνει τον λόφο: Τι ώρα ξεκίνησε η ανάβαση;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Ο Μεγάλος Γέρος Δούκας της Υόρκης είχε δέκα χιλιάδες άνδρες και τους οδήγησε, με σταθερή ταχύτητα, στην κορυφή του λόφου.</p>
<p>Στις \(2\) μ.μ. είχαν διανύσει το ένα τρίτο της ανάβασης. Στις \(4\) μ.μ. είχαν διανύσει τα τρία τέταρτα.</p>
<p><strong>Τι ώρα ξεκίνησαν;</strong></p>
<p><em>Πηγή: Junior Mathematical Challenge, 1997</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Σε \(2\) ώρες, δηλαδή σε \(120\) λεπτά, διάνυσαν \(\frac34-\frac13=\frac5{12}\) της ανάβασης. Άρα κάθε \(\frac1{12}\) χρειάζεται \(120:5=24\) λεπτά.</p>
<p>Για το πρώτο \(\frac13=\frac4{12}\) χρειάστηκαν \(4\cdot24=96\) λεπτά, δηλαδή \(1\) ώρα και \(36\) λεπτά.</p>
<p>Ξεκίνησαν \(96\) λεπτά πριν από τις \(2\) μ.μ., δηλαδή στις <strong>12:24</strong> το μεσημέρι.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 840 − 96 = 744 λεπτά = 12:24

## 12 — Διαγώνισμα με 120 μαθητές και άριστα το 100: Πόσα ζεύγη έχουν ίδιο βαθμό;
OLD:
```
alt="Problem of the Week: The same mark"/>
</article>
```
NEW:
```
alt="Problem of the Week: The same mark"/></p>
<div style="margin-top: 16px; text-align: left;">
<p>Εκατόν είκοσι μαθητές δίνουν ένα διαγώνισμα που βαθμολογείται με άριστα το \(100\), χωρίς κλασματικούς βαθμούς. Δεν υπάρχουν τρεις μαθητές με τον ίδιο βαθμό.</p>
<p><strong>Ποιος είναι ο μικρότερος δυνατός αριθμός ζευγών μαθητών με τον ίδιο βαθμό;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2000</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Οι δυνατοί βαθμοί είναι οι ακέραιοι από το \(0\) ως το \(100\), δηλαδή \(101\).</p>
<p>Αν \(p\) βαθμοί εμφανίζονται δύο φορές, τότε οι διαφορετικοί βαθμοί που δόθηκαν είναι \(120-p\). Πρέπει \(120-p\le 101\), άρα \(p\ge 19\).</p>
<p>Η τιμή \(19\) επιτυγχάνεται όταν εμφανίζονται όλοι οι βαθμοί και \(19\) από αυτούς δύο φορές: \(82+2\cdot19=120\). Άρα τα ζεύγη είναι τουλάχιστον <strong>19</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 120 − 101 = 19

## 13 — Κολοκύθι, κρεμμύδι και καρότο 9 κιλών: Πόσο ζυγίζουν όλα μαζί;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Η γιαγιά θριάμβευσε στη φετινή έκθεση λαχανικών: κέρδισε τα βραβεία για το μεγαλύτερο κολοκύθι, το μεγαλύτερο κρεμμύδι και το βαρύτερο καρότο.</p>
<p>Το καρότο ζύγιζε \(9\) kg. Το κρεμμύδι ζύγιζε όσο το καρότο και το ένα τρίτο του κολοκυθιού μαζί. Το κολοκύθι ζύγιζε όσο το κρεμμύδι και το καρότο μαζί.</p>
<p><strong>Πόσο ζύγιζαν συνολικά τα τρία βραβευμένα λαχανικά;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2005</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Έστω \(m\) kg το κολοκύθι. Το κρεμμύδι ζυγίζει \(9+\frac m3\) kg.</p>
<p>Το κολοκύθι ζυγίζει όσο τα άλλα δύο μαζί: \(m=\left(9+\frac m3\right)+9\), άρα \(\frac{2m}3=18\) και \(m=27\).</p>
<p>Το κρεμμύδι ζυγίζει \(9+9=18\) kg και το σύνολο είναι \(9+18+27=\) <strong>54 kg</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: κολοκύθι 27, κρεμμύδι 18, σύνολο 54

## 15 — 24 κιβώτια των 5 τόνων σε βαν με όριο 12 τόνων: Πόσα δρομολόγια χρειάζονται;
OLD:
```
United Kingdom Mathematics Trust – Problem of the Week 19</em></p></div>
```
NEW:
```
United Kingdom Mathematics Trust – Problem of the Week 19</em></p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Τρία κιβώτια ζυγίζουν \(15\) τόνους και ξεπερνούν το όριο των \(12\). Άρα κάθε βαν χωρά το πολύ \(2\) κιβώτια, δηλαδή \(10\) τόνους.</p>
<p>Για τα \(24\) κιβώτια χρειάζονται \(24:2=\) <strong>12 δρομολόγια</strong>.</p>
<p>Η διαίρεση του συνολικού βάρους, \(120:12=10\), δίνει λάθος απάντηση, γιατί τα κιβώτια δεν κόβονται για να γεμίσει κάθε βαν ως τους \(12\) τόνους.</p>
</details>
</div>
```
Evidence: pw2_chk.py: 24/⌊12/5⌋ = 12

## 17 — Κύβος με άθροισμα ακμών ίσο με το εμβαδόν της επιφάνειάς του: Βρείτε τον όγκο
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Το συνολικό μήκος των ακμών ενός κύβου, σε εκατοστά, είναι ίσο με το συνολικό εμβαδόν της επιφάνειάς του, σε τετραγωνικά εκατοστά.</p>
<p><strong>Πόσα κυβικά εκατοστά είναι ο όγκος του κύβου;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 1998</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Αν η ακμή είναι \(a\) cm, οι \(12\) ακμές έχουν συνολικό μήκος \(12a\) cm και οι \(6\) έδρες συνολικό εμβαδόν \(6a^2\) cm².</p>
<p>Από τη σχέση \(12a=6a^2\) με \(a\neq0\) προκύπτει \(a=2\).</p>
<p>Ο όγκος είναι \(2^3=\) <strong>8 cm³</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 12a = 6a² δίνει a = 2, όγκος 8

## 18 — Το νησί Erewhon γράφει τους αριθμούς ανάποδα: Πόσο κάνει εκεί 729 − 45;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Στο νησί Erewhon όλοι οι ακέραιοι γράφονται με ανάποδη σειρά ψηφίων. Για παράδειγμα, το δώδεκα γράφεται \(21\).</p>
<p>Στη Su Erasmus, κάτοικο του Erewhon, έδειξαν την αφαίρεση \(729-45\) και εκείνη την έκανε σωστά.</p>
<p><strong>Ποια απάντηση έγραψε η Su;</strong></p>
<p><em>Πηγή: Junior Mathematical Challenge, 2002</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Για τους κατοίκους του νησιού το \(729\) σημαίνει \(927\) και το \(45\) σημαίνει \(54\).</p>
<p>Η διαφορά είναι \(927-54=873\).</p>
<p>Στο Erewhon ο αριθμός αυτός γράφεται ανάποδα, οπότε η Su έγραψε <strong>378</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 927 − 54 = 873 → 378

## 19 — Υπόλοιπο της διαίρεσης του 123456789 × 987654321 με το 6
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p><strong>Ποιο είναι το υπόλοιπο της διαίρεσης του αριθμού \(123456789\times987654321\) με το \(6\);</strong></p>
<p><em>Πηγή: Senior Mathematical Challenge, 2002</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Και οι δύο παράγοντες είναι περιττοί, άρα το γινόμενο είναι περιττό.</p>
<p>Το άθροισμα των ψηφίων κάθε παράγοντα είναι \(1+2+\cdots+9=45\), άρα και οι δύο διαιρούνται με το \(3\), όπως και το γινόμενο.</p>
<p>Ένα περιττό πολλαπλάσιο του \(3\) αφήνει πάντα υπόλοιπο <strong>3</strong> όταν διαιρείται με το \(6\).</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: άμεσος υπολογισμός mod 6 = 3

## 22 — Λαγός και χελώνα τερματίζουν μαζί σε αγώνα 12 μιλίων: Πότε ξεκινά ο λαγός;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Η Χάριετ η λαγουδίνα και ο Τούρμπο η χελώνα θέλουν να περάσουν την ίδια στιγμή τη γραμμή του τερματισμού, στο τέλος του αγώνα τους \(12\) μιλίων στο δάσος.</p>
<p>Ο Τούρμπο ξεκινά στις \(8{:}15\) π.μ. και πηγαίνει με σταθερή ταχύτητα \(4\) μίλια την ώρα. Η Χάριετ τρέχει με σταθερή ταχύτητα \(8\) μίλια την ώρα.</p>
<p><strong>Τι ώρα πρέπει να ξεκινήσει η Χάριετ;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2006</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Ο Τούρμπο χρειάζεται \(12:4=3\) ώρες, άρα τερματίζει στις \(11{:}15\) π.μ.</p>
<p>Η Χάριετ χρειάζεται \(12:8=1{,}5\) ώρα.</p>
<p>Πρέπει λοιπόν να ξεκινήσει μιάμιση ώρα πριν από τις \(11{:}15\), δηλαδή στις <strong>9:45 π.μ.</strong></p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 8,25 + 3 − 1,5 = 9,75 ώρες

## 23 — Φλιτζάνια χωρίς πιατάκια: Πόσα έμειναν όταν έπεσε ο δίσκος της γιαγιάς;
OLD:
```
</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Η γιαγιά κάνει ζημιές! Χθες είχε \(12\) φλιτζάνια και \(10\) πιατάκια. Σήμερα το πρωί τής έπεσε ένας δίσκος με το ένα τρίτο των φλιτζανιών και τα μισά πιατάκια, και έσπασαν όλα όσα ήταν πάνω του.</p>
<p><strong>Πόσα από τα φλιτζάνια της δεν έχουν τώρα πιατάκι;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2000</em></p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Έσπασαν \(12:3=4\) φλιτζάνια, άρα έμειναν \(8\). Έσπασαν \(10:2=5\) πιατάκια, άρα έμειναν \(5\).</p>
<p>Χωρίς πιατάκι μένουν \(8-5=\) <strong>3 φλιτζάνια</strong>.</p>
</details>
</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 8 − 5 = 3

## 24 — Γρίφος με γράμματα: N + I + N + E = 9 και T + E + N = 10 – Βρείτε το T
OLD:
```
<h3 style="color: #991b1b; margin-top: 0px;"><br /></h3>
```
NEW:
```
<h3 style="color: #991b1b; margin-top: 0px;">Ο γρίφος</h3>
```
Evidence: κενή επικεφαλίδα στο HTML

OLD:
```
<p>Μπορείτε να τον λύσετε;</p>
```
NEW:
```
<p>Μπορείτε να τον λύσετε;</p><details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Από τη σχέση \(2N+E=8\) και επειδή \(E\ge1\), ο \(N\) είναι το πολύ \(3\). Επίσης \(N\neq1\), αφού \(I=1\).</p>
<p>Αν \(N=2\), τότε \(E=4\) και \(T=10-4-2=4\), που απορρίπτεται γιατί \(T=E\).</p>
<p>Αν \(N=3\), τότε \(E=2\) και \(T=10-2-3=5\). Οι τιμές \(1, 2, 3, 5\) είναι διαφορετικές.</p>
<p>Άρα \(T=\) <strong>5</strong>.</p>
</details>

```
Evidence: pw2_chk.py: μοναδική λύση E = 2, N = 3, T = 5

## 26 — Τεστ με Fermat, Γαλιλαίο, Newton και Pascal: Βρείτε τον βαθμό του Γαλιλαίου
OLD:
```
<p>Μπορείτε να χρησιμοποιήσετε τις πληροφορίες για να βρείτε τον βαθμό του Γαλιλαίου;</p>
```
NEW:
```
<p>Μπορείτε να χρησιμοποιήσετε τις πληροφορίες για να βρείτε τον βαθμό του Γαλιλαίου;</p><details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Μετατρέπουμε τους μέσους όρους σε αθροίσματα: \[\begin{aligned}F+G+N+P&=4\cdot16=64\\ N+P&=2\cdot16=32\\ F+P&=2\cdot13=26\\ F+N&=2\cdot18=36\end{aligned}\]</p>
<p>Προσθέτουμε τις τρεις τελευταίες: \(2(F+N+P)=94\), άρα \(F+N+P=47\).</p>
<p>Ο Γαλιλαίος πήρε \(G=64-47=\) <strong>17</strong>. Οι υπόλοιποι πήραν \(F=15\), \(N=21\) και \(P=11\).</p>
</details>

```
Evidence: pw2_chk.py: μοναδική λύση F = 15, G = 17, N = 21, P = 11

## 27 — Προβλήματα μαθηματικών της εβδομάδας 2008–2024 από το Saint Ann’s School
OLD:
```
<div style="text-align: center;"><span style="background-color: #cc0000; color: white; font-size: x-large;">&nbsp; &nbsp;Problems of the Week&nbsp; &nbsp;</span></div>
```
NEW:
```
<p>Το Saint Ann’s School του Μπρούκλιν δημοσίευε για χρόνια ένα «Πρόβλημα της εβδομάδας» για τους μαθητές του. Ο κατάλογος οδηγεί στις σελίδες των προβλημάτων από τον Νοέμβριο του 2008 έως τον Μάιο του 2024, χωρισμένες ανά σχολικό έτος, με τις νεότερες πρώτες.</p>
<p>Τα προβλήματα είναι στα αγγλικά. Άλλα γράφονται μέσα στη σελίδα και άλλα δίνονται ως αρχείο PDF. Μερικά δείγματα:</p>
<ul>
<li>21 Απριλίου 2020: Ρίχνουμε τρία ζάρια. Ποια είναι η πιθανότητα να είναι πρώτος αριθμός το γινόμενο των τριών ενδείξεων;</li>
<li>5 Οκτωβρίου 2010: Μπορούν έξι φωτάκια μιας ψηφιακής οθόνης να δώσουν 60 διαφορετικά σύμβολα;</li>
<li>19 Ιανουαρίου 2009: Σε ποιο ύψος θα χτυπήσει στη δεξιά πλευρά μια μπάλα του μπιλιάρδου, αφού ανακλαστεί στην επάνω;</li>
</ul>
<h2 style="text-align: center;">Προβλήματα 2023-2024</h2>
```
Evidence: άνοιξα τις σελίδες 20/5/2024, 21/4/2020, 5/10/2010, 19/1/2009 και saintannsny.org (Brooklyn)· όλοι οι σύνδεσμοι 200

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024)"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (1/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 2"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (2/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 3"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (3/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 4"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (4/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 5"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (5/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 6"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (6/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 7"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (7/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 8"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (8/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 9"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (9/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 10"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (10/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 11"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (11/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 12"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (12/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 13"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (13/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 14"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (14/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 15"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (15/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 16"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (16/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
<div style="text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s2400/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="756" data-original-width="2400" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEif-ezKGlNobxvj54mYNE9b75NjDJVCS6M9YiNKYX7sEnRUUCb2kpqhj59U0-LGWeJ8o_9H_JI0YYxpnALtjhq9jII_o5ZJR8Idkdz16fCgqAuc7oNh4ev2yuI3QxVp3K9y_LWOlhLYXfbNK9gxo1aOSMT_MfUu8N3o4CdQrpgeTcRN3QpVlZnEiiwJ-WPd/s1600/St%20Ann%20Logo%20Refresh-01%20(3)_1598471559.webp" alt="Saint Ann’s School - Problem of the Week (2008 - 2024) - Εικόνα 17"/></a></div>
```
NEW:
```
<br />
```
Evidence: λάθος λογότυπο (17/17): γράφει «St. Ann School» με σταυρό, ενώ το saintannsny.org έχει «Saint Ann’s School»

OLD:
```
>J<a href="https://sites.google.com/a/saintannsny.org/problem-of-the-week/archive/january-29-2019?authuser=0">anuary
```
NEW:
```
><a href="https://sites.google.com/a/saintannsny.org/problem-of-the-week/archive/january-29-2019?authuser=0">January
```
Evidence: το γράμμα J ήταν έξω από τον σύνδεσμο

OLD:
```
>J<a href="https://sites.google.com/a/saintannsny.org/problem-of-the-week/archive/january-30-2018?authuser=0">anuary
```
NEW:
```
><a href="https://sites.google.com/a/saintannsny.org/problem-of-the-week/archive/january-30-2018?authuser=0">January
```
Evidence: το γράμμα J ήταν έξω από τον σύνδεσμο

OLD:
```
>April <a href="https://sites.google.com/a/saintannsny.org/problem-of-the-week/archive/april-28-2014?authuser=0">28, 2014
```
NEW:
```
><a href="https://sites.google.com/a/saintannsny.org/problem-of-the-week/archive/april-28-2014?authuser=0">April 28, 2014
```
Evidence: η λέξη April ήταν έξω από τον σύνδεσμο

OLD:
```
<a href="#"></a>
```
NEW:
```

```
Evidence: κενός σύνδεσμος

OLD:
```
<div class="Xpil1b xgQ6eb" style="-webkit-box-flex: 1; box-sizing: border-box; flex: 1 0 auto; font-family: sans-serif; font-size: 16px;"></div><footer aria-hidden="false" jsname="yePe5c" style="-webkit-box-flex: 0; box-sizing: border-box; flex: 0 0 auto; font-family: sans-serif; font-size: 16px; outline: none;"><section class="yaqOZd" id="h.692879440f1ccd8d_7" style="background-size: cover; box-sizing: border-box; display: table; padding-bottom: 1.5rem; padding-top: 1.5rem; position: relative; table-layout: fixed; width: 1351px;"></section></footer>
```
NEW:
```

```
Evidence: κενό κατάλοιπο αντιγραφής πλάτους 1351px

## 28 — Ποιος είναι ο μικρότερος θετικός ακέραιος που δεν διαιρεί το 50!;
OLD:
```
Πηγή: Senior Mathematical Challenge, 1999.
</p>
```
NEW:
```
Πηγή: Senior Mathematical Challenge, 1999.
</p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Κάθε ακέραιος από το \(1\) ως το \(50\) είναι παράγοντας του \(50!\), γιατί εμφανίζεται στο γινόμενο.</p>
<p>Το \(51=3\cdot17\) και το \(52=4\cdot13\) είναι επίσης παράγοντες, αφού και οι δύο όροι του καθενός εμφανίζονται στο γινόμενο.</p>
<p>Το \(53\) είναι πρώτος και δεν διαιρεί κανέναν από τους αριθμούς \(1,2,\ldots,50\), άρα δεν διαιρεί ούτε το γινόμενό τους. Η απάντηση είναι <strong>53</strong>.</p>
</details>

```
Evidence: pw2_chk.py: ο πρώτος n με 50! mod n ≠ 0 είναι το 53

## 29 — Πανεπιστήμιο Wisconsin–Platteville: 160 μαθηματικά προβλήματα σε PDF, 2016–2024
OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2024 problems</span></h1>
```
NEW:
```
<p>Το Τμήμα Μαθηματικών του Πανεπιστημίου Wisconsin–Platteville διοργανώνει για τους φοιτητές του διαγωνισμό επίλυσης προβλημάτων. Κάθε Τετάρτη αναρτάται ένα πρόβλημα, οι λύσεις κατατίθενται ως την επόμενη Τετάρτη και η καλύτερη κερδίζει δωροεπιταγή 10 δολαρίων.</p>
<p>Παρακάτω θα βρείτε 160 προβλήματα σε PDF, στα αγγλικά, από το φθινόπωρο του 2016 ως το φθινόπωρο του 2024. Στην παρένθεση (due) αναγράφεται η προθεσμία, με τη σειρά μήνας/ημέρα/έτος. Για παράδειγμα, το πρώτο πρόβλημα του 2016 ζητά το μήκος της ακμής ενός κανονικού τετραέδρου εγγεγραμμένου στη μοναδιαία σφαίρα. Στον <a href="http://uwpmath.weebly.com/">ιστότοπο του διαγωνισμού</a> υπάρχει και αρχείο λύσεων.</p>
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2024</span></h2>
```
Evidence: uwpmath.weebly.com (αρχική, f24pw01, f16pw01) ανοίχτηκαν· 160 PDF απαντούν 200

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2024 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2024</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2023 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2023</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2023 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2023</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2022 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2022</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2022 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2022</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2021 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2021</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2021 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2021</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2020 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2020</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2020 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2020</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2019 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2019</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2019 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2019</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2018 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2018</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2018 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2018</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2017 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2017</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Spring 2017 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Άνοιξη 2017</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

OLD:
```
<h1 style="text-align: justify;"><span style="font-size: large;">Fall 2016 problems</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="font-size: large;">Φθινόπωρο 2016</span></h2>
```
Evidence: μετάφραση επικεφαλίδας

## 31 — Μετρητής ρεύματος 098657: Πότε θα έχει ξανά έξι διαφορετικά ψηφία;
OLD:
```
Γράψτε την πρόβλεψή σας στα σχόλια!</p>
```
NEW:
```
Γράψτε την πρόβλεψή σας στα σχόλια!</p>
<p><em>Πηγή: Junior Mathematical Challenge, 2003</em></p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Κρατάμε πρώτα σταθερά τα τέσσερα πρώτα ψηφία, \(0986\). Τα δύο τελευταία επιλέγονται, διαφορετικά μεταξύ τους, από τα \(1,2,3,4,5,7\).</p>
<p>Μετά το \(57\) δεν υπάρχει άλλη επιλογή με δεκάδες \(5\), γιατί τα ψηφία \(8\) και \(9\) έχουν χρησιμοποιηθεί. Οι δεκάδες δεν μπορούν να είναι \(6\), άρα γίνονται \(7\).</p>
<p>Το μικρότερο διαθέσιμο ψηφίο μονάδων είναι το \(1\), οπότε η επόμενη ένδειξη είναι \(098671\).</p>
<p>Χρειάζονται \(98671-98657=\) <strong>14 μονάδες</strong>.</p>
</details>

```
Evidence: pw2_chk.py: επόμενη ένδειξη 098671, διαφορά 14· η πηγή από την εικόνα

## 32 — Κρυπτάριθμος πρόσθεσης 2BA + C6D = 8AD: Βρείτε τα ψηφία A, B, C, D
OLD:
```
</div>

</article>
```
NEW:
```
<div style="margin-top: 16px; text-align: left;">
<p>Να βρεθούν τα ψηφία \(A\), \(B\), \(C\) και \(D\) στην πρόσθεση:</p>
<p>\[\begin{array}{r}2BA\\ +\;C6D\\ \hline 8AD\end{array}\]</p>
</div>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Μονάδες: το \(A+D\) τελειώνει σε \(D\), άρα \(A=0\) και δεν υπάρχει κρατούμενο.</p>
<p>Δεκάδες: το \(B+6\) τελειώνει σε \(A=0\), άρα \(B=4\) και κρατάμε \(1\).</p>
<p>Εκατοντάδες: \(1+2+C=8\), άρα \(C=5\).</p>
<p>Η πρόσθεση γίνεται \(240+56D=80D\) και ισχύει για κάθε ψηφίο \(D\). Άρα <strong>\(A=0\), \(B=4\), \(C=5\)</strong>, ενώ το \(D\) δεν προσδιορίζεται μοναδικά.</p>
<p>Αν διαφορετικά γράμματα σημαίνουν διαφορετικά ψηφία, το \(D\) είναι ένα από τα \(1,2,3,6,7,8,9\). Για παράδειγμα, \(240+561=801\).</p>
</details>
</div>

</article>
```
Evidence: εκφώνηση από την εικόνα · pw2_chk.py: 10 λύσεις, όλες με A = 0, B = 4, C = 5

## 33 — Μικροί κύκλοι στις γωνίες ισόπλευρου τριγώνου: Λόγος εμβαδών με τον εγγεγραμμένο
OLD:
```
προς το εμβαδόν του μεγάλου κύκλου;</strong></p>
```
NEW:
```
προς το εμβαδόν του μεγάλου κύκλου;</strong></p>
<p><em>Πηγή: Senior Mathematical Challenge, 1997</em></p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Έστω \(R\) και \(r\) οι ακτίνες του μεγάλου και ενός μικρού κύκλου. Τα κέντρα τους βρίσκονται στη διχοτόμο της γωνίας \(60^\circ\) της κορυφής.</p>
<p>Σε γωνία \(30^\circ\) η υποτείνουσα είναι διπλάσια της απέναντι κάθετης. Άρα τα κέντρα απέχουν από την κορυφή \(2R\) και \(2r\).</p>
<p>Οι κύκλοι εφάπτονται, οπότε \(2R-2r=R+r\), δηλαδή \(R=3r\).</p>
<p>Ο λόγος των εμβαδών είναι \(\frac{\pi r^2}{\pi R^2}=\) <strong>1 : 9</strong>.</p>
</details>

```
Evidence: 2R − 2r = R + r ⇒ r = R/3, λόγος 1/9· η πηγή από την εικόνα

## 34 — Τρεις δρομείς σε διαδρομές από ημικύκλια: Ποιος φτάνει πρώτος στον τερματισμό;
OLD:
```
Με ποια σειρά φτάνουν οι δρομείς στον τερματισμό;</strong></p>
```
NEW:
```
Με ποια σειρά φτάνουν οι δρομείς στον τερματισμό;</strong></p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2003</em></p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Έστω \(d\) η απόσταση από το Start ως το Finish. Ο P διανύει ένα ημικύκλιο διαμέτρου \(d\), μήκους \(\frac{\pi d}{2}\).</p>
<p>Οι διαδρομές των Q και R αποτελούνται από δύο ημικύκλια με διαμέτρους \(a\) και \(b\), όπου \(a+b=d\). Το μήκος τους είναι \[\frac{\pi a}{2}+\frac{\pi b}{2}=\frac{\pi(a+b)}{2}=\frac{\pi d}{2}.\]</p>
<p>Οι τρεις διαδρομές έχουν ίσο μήκος και οι δρομείς ίδια ταχύτητα, άρα φτάνουν <strong>και οι τρεις μαζί</strong>.</p>
</details>

```
Evidence: πa/2 + πb/2 = πd/2 με a + b = d· η πηγή από την εικόνα

## 35 — Το τετράγωνο ενός μη μηδενικού αριθμού είναι το 70% του: Ποιος είναι ο αριθμός;
OLD:
```
Intermediate Mathematical Challenge, 2008.</em>
  </p>
```
NEW:
```
Intermediate Mathematical Challenge, 2008.</em>
  </p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Αν \(x\) είναι ο αριθμός, τότε \(x^2=0{,}7x\).</p>
<p>Αφού \(x\neq0\), διαιρούμε και τα δύο μέλη με \(x\) και βρίσκουμε \(x=\) <strong>0,7</strong>.</p>
<p>Επαλήθευση: \(0{,}7^2=0{,}49\) και το \(70\%\) του \(0{,}7\) είναι \(0{,}49\).</p>
</details>

```
Evidence: 0,7² = 0,49 = 0,7 · 0,7

## 36 — Ρολόι που δείχνει 05:55: Σε πόσα λεπτά θα έχει τέσσερα ίδια ψηφία;
OLD:
```
και λάτρεις των έξυπνων μαθηματικών προκλήσεων.</p>
```
NEW:
```
και λάτρεις των έξυπνων μαθηματικών προκλήσεων.</p>
<p><em>Πηγή: Intermediate Mathematical Challenge, 2003</em></p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Για να είναι ίδια και τα τέσσερα ψηφία, πρέπει πρώτα να είναι ίδια τα δύο ψηφία της ώρας.</p>
<p>Μετά τις \(05{:}55\) οι ώρες \(06\), \(07\), \(08\), \(09\) και \(10\) έχουν διαφορετικά ψηφία. Η πρώτη κατάλληλη ώρα είναι η \(11\), άρα η ένδειξη είναι \(11{:}11\).</p>
<p>Από τις \(05{:}55\) ως τις \(11{:}11\) περνούν \(5\) ώρες και \(16\) λεπτά, δηλαδή \(5\cdot60+16=\) <strong>316 λεπτά</strong>.</p>
</details>

```
Evidence: pw2_chk.py: 11:11 μετά από 316 λεπτά· η πηγή από την εικόνα

## 37 — 10 τούβλα για 6 λίρες ή 12 για 7 λίρες: Πόσα πούλησε ο καθένας;
OLD:
```
<b>Junior Mathematical Challenge, 2003</b></p>
```
NEW:
```
<b>Junior Mathematical Challenge, 2003</b></p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Ο Μπομπ εισπράττει \(\frac{6}{10}\) της λίρας για κάθε τούβλο και η Γκέρι \(\frac{7}{12}\).</p>
<p>Η διαφορά ανά τούβλο είναι \(\frac{6}{10}-\frac{7}{12}=\frac{36-35}{60}=\frac1{60}\) της λίρας. Η τιμή αγοράς είναι ίδια, άρα δεν επηρεάζει τη διαφορά των κερδών.</p>
<p>Για διαφορά \(4\) λιρών χρειάζονται \(4\cdot60=\) <strong>240 τούβλα</strong> ο καθένας.</p>
<p>Επαλήθευση: \(24\cdot6=144\) λίρες και \(20\cdot7=140\) λίρες.</p>
</details>

```
Evidence: pw2_chk.py: 4/(6/10 − 7/12) = 240

## 38 — Ανάβαση 2 km με 15 km/h: Με τι ταχύτητα κατεβαίνουμε για μέση ταχύτητα 24 km/h;
OLD:
```
Προσοχή: Η μέση ταχύτητα κρύβει παγίδες!</p>
```
NEW:
```
Προσοχή: Η μέση ταχύτητα κρύβει παγίδες!</p><details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Όλη η διαδρομή είναι \(2+1=3\) km. Για μέση ταχύτητα \(24\) km/h πρέπει να διαρκέσει \(\frac{3}{24}\) της ώρας, δηλαδή \(7{,}5\) λεπτά.</p>
<p>Η ανάβαση όμως διήρκεσε \(\frac{2}{15}\) της ώρας, δηλαδή \(8\) λεπτά.</p>
<p>Ο διαθέσιμος χρόνος έχει ήδη τελειώσει πριν αρχίσει η κάθοδος. Άρα αυτό είναι <strong>αδύνατο</strong>, με όποια ταχύτητα και αν κατεβεί.</p>
</details>

```
Evidence: pw2_chk.py: άνοδος 8 λεπτά, απαιτούμενο σύνολο 7,5 λεπτά

## 40 — Ποιος έκλεψε τις τάρτες της Βασίλισσας; Πέντε προτάσεις και μόνο μία αληθής
OLD:
```
Η <strong>Βασίλισσα των Κοπ;vν</strong> είχε
```
NEW:
```
Η <strong>Βασίλισσα Κούπα</strong> είχε
```
Evidence: λάθος πληκτρολόγησης· εικόνα: Queen of Hearts

OLD:
```
<li>Ο Βαλές Μπαστουνιών έκλεψε μερικές τάρτες.</li>
```
NEW:
```
<li>Ο Βαλές Σπαθιών έκλεψε μερικές τάρτες.</li>
```
Evidence: η εικόνα γράφει Knave of Clubs = Βαλές Σπαθιών

OLD:
```
<li>Τουλάχιστον ένας από τους Βαλέδες Καρό και Σπαθιών δεν έκλεψε τάρτες.</li>
```
NEW:
```
<li>Τουλάχιστον ένας από τους Βαλέδες Καρό και Μπαστουνιών δεν έκλεψε τάρτες.</li>
```
Evidence: η εικόνα γράφει Knave of Diamonds και Knave of Spades = Καρό και Μπαστούνια

OLD:
```
<em>📌 Senior Mathematical Challenge, 2001</em>
  </p>
```
NEW:
```
<em>📌 Senior Mathematical Challenge, 2001</em>
  </p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Οι κλέφτες είναι κανένας, ακριβώς ένας ή περισσότεροι από ένας. Άρα ακριβώς μία από τις προτάσεις 1, 3 και 5 είναι πάντα αληθής.</p>
<p>Η μοναδική αληθής πρόταση είναι λοιπόν μία από αυτές τις τρεις, οπότε οι 2 και 4 είναι ψευδείς.</p>
<p>Αφού η 4 είναι ψευδής, και ο Βαλές Καρό και ο Βαλές Μπαστουνιών έκλεψαν τάρτες. Άρα οι κλέφτες είναι περισσότεροι από ένας και αληθής είναι η <strong>πρόταση 5</strong>.</p>
<p>Αφού και η 2 είναι ψευδής, ο Βαλές Σπαθιών δεν έκλεψε.</p>
</details>

```
Evidence: pw2_chk.py: από τις 8 περιπτώσεις μόνο μία έχει ακριβώς μία αληθή πρόταση, την 5

## 41 — Αρίθμηση βιβλίου με 852 ψηφία: Ποια είναι η τελευταία σελίδα;
OLD:
```
<em>📌 Junior Mathematical Challenge, 2007</em>
  </p>
```
NEW:
```
<em>📌 Junior Mathematical Challenge, 2007</em>
  </p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Οι σελίδες \(1\) ως \(9\) χρειάζονται \(9\) ψηφία και οι σελίδες \(10\) ως \(99\) χρειάζονται \(90\cdot2=180\). Μαζί είναι \(189\) ψηφία.</p>
<p>Απομένουν \(852-189=663\) ψηφία για τριψήφιους αριθμούς, δηλαδή \(663:3=221\) σελίδες.</p>
<p>Η τελευταία σελίδα είναι η \(99+221=\) <strong>320</strong>.</p>
</details>

```
Evidence: pw2_chk.py: οι σελίδες 1–320 έχουν 852 ψηφία

## 42 — Πέντε γράμματα σε πέντε σπίτια: Με πόσους τρόπους φτάνουν σωστά ακριβώς δύο;
OLD:
```
<p>Μπορείτε να βρείτε τον αριθμό των τρόπων;</p>
```
NEW:
```
<p>Μπορείτε να βρείτε τον αριθμό των τρόπων;</p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Τα δύο σπίτια με το σωστό γράμμα επιλέγονται με \(\binom52=10\) τρόπους.</p>
<p>Τα άλλα τρία γράμματα \(a,b,c\) πρέπει να πάνε όλα σε λάθος σπίτι. Αυτό γίνεται με \(2\) τρόπους, τις δύο κυκλικές μετατοπίσεις \(b,c,a\) και \(c,a,b\).</p>
<p>Συνολικά υπάρχουν \(10\cdot2=\) <strong>20 τρόποι</strong>.</p>
</details>

```
Evidence: pw2_chk.py: 20 από τις 120 μεταθέσεις έχουν ακριβώς δύο σταθερά σημεία

## 43 — Στραμμένα μικρά τετράγωνα μέσα σε τετράγωνο: Ποιο κλάσμα είναι σκιασμένο;
OLD:
```
<li>Μετρήσετε πόσα μικρά τετράγωνα απαρτίζουν το <strong>μεγάλο</strong> τετράγωνο.</li>
```
NEW:
```
<li>Παρατηρήσετε ότι τα μικρά τετράγωνα είναι στραμμένα και ότι κατά μήκος των πλευρών του <strong>μεγάλου</strong> τετραγώνου υπάρχουν κομμένα κομμάτια.</li>
```
Evidence: εικόνα: στραμμένα τετράγωνα, στην περίμετρο μισά και τέταρτα

OLD:
```
<li>Μετρήσετε πόσα από αυτά είναι <strong>σκιασμένα</strong>.</li>
```
NEW:
```
<li>Μετρήσετε πόσα μικρά τετράγωνα είναι <strong>σκιασμένα</strong> και με πόσα ακέραια ισοδυναμούν τα λευκά μέρη.</li>
```
Evidence: το «από αυτά» δεν ταίριαζε μετά τη διόρθωση του προηγούμενου βήματος

OLD:
```
<p>Μπορείτε να βρείτε την απάντηση;</p>
```
NEW:
```
<p>Μπορείτε να βρείτε την απάντηση;</p>
<details style="margin-top: 16px;"><summary>Απάντηση</summary>
<p>Τα σκιασμένα τετράγωνα είναι \(9\), όλα ακέραια.</p>
<p>Τα λευκά μέρη είναι \(4\) ακέραια τετράγωνα, \(8\) μισά στις πλευρές και \(4\) τέταρτα στις γωνίες. Ισοδυναμούν με \(4+8\cdot\frac12+4\cdot\frac14=9\) τετράγωνα.</p>
<p>Σκιασμένα και λευκά έχουν ίσο εμβαδόν, άρα σκιασμένο είναι το <strong>1/2</strong> του μεγάλου τετραγώνου.</p>
</details>

```
Evidence: pw2_chk.py: δειγματοληψία 600×600 ≈ 0,497, ακριβής καταμέτρηση 9/18

## TITLE 0: Κολλητική ταινία 20 m και 80 m: Πόση γίνεται η εξωτερική ακτίνα του ρολού;
## TITLE 1: Ποσοστιαία μεταβολή στις υποθέσεις του επιθεωρητή Remorse: 80% και 60%
## TITLE 2: Το 26 διαιρείται με τον N και αφήνει υπόλοιπο 2: Άθροισμα των τιμών του N
## TITLE 3: Εγγεγραμμένος κύκλος σε τρίγωνο Reuleaux: Βρείτε την ακτίνα (SMC 1997)
## TITLE 4: Πολύγωνο με διπλάσιες διαγωνίους από πλευρές: Πόσες πλευρές έχει;
## TITLE 5: Γωνία ανάμεσα σε κανονικό πεντάγωνο και κανονικό εξάγωνο με κοινό τμήμα PR
## TITLE 6: Γωνία μέσα σε κανονικό εννεάγωνο από μία κορυφή προς την απέναντι πλευρά
## TITLE 7: Κύβος 5 × 5 × 5 με δεκαπέντε τρύπες: Πόσοι μικροί κύβοι απομένουν;
## TITLE 8: Πέντε διαδοχικοί άρτιοι ακέραιοι με άθροισμα 60: Ποιος είναι ο μικρότερος;
## TITLE 9: Τρεις δρομείς σε διαδρομές από ημικύκλια: Η σειρά τερματισμού (IMC 2003)
## TITLE 10: Ο Δούκας της Υόρκης ανεβαίνει τον λόφο: Τι ώρα ξεκίνησε η ανάβαση;
## TITLE 11: Ψηφιακό ρολόι στις 05:55: Σε πόσα λεπτά θα δείξει τέσσερα ίδια ψηφία;
## TITLE 12: Διαγώνισμα με 120 μαθητές και άριστα το 100: Πόσα ζεύγη έχουν ίδιο βαθμό;
## TITLE 13: Κολοκύθι, κρεμμύδι και καρότο 9 κιλών: Πόσο ζυγίζουν όλα μαζί;
## TITLE 14: Τα τρία λαχανικά της γιαγιάς στην έκθεση: Βρείτε το συνολικό τους βάρος
## TITLE 15: 24 κιβώτια των 5 τόνων σε βαν με όριο 12 τόνων: Πόσα δρομολόγια χρειάζονται;
## TITLE 16: Κορίτσια 48% και αγόρια 52%: Τι ποσοστό έρχεται στο σχολείο με λεωφορείο;
## TITLE 17: Κύβος με άθροισμα ακμών ίσο με το εμβαδόν της επιφάνειάς του: Βρείτε τον όγκο
## TITLE 18: Το νησί Erewhon γράφει τους αριθμούς ανάποδα: Πόσο κάνει εκεί 729 − 45;
## TITLE 19: Υπόλοιπο της διαίρεσης του 123456789 × 987654321 με το 6
## TITLE 20: Ποσοστό μαθητών που πηγαίνουν με λεωφορείο: 25% κορίτσια και 50% αγόρια
## TITLE 21: Η Οδύσσεια από 40 πένες σε 5 λίρες: Πόση είναι η ποσοστιαία αύξηση;
## TITLE 22: Λαγός και χελώνα τερματίζουν μαζί σε αγώνα 12 μιλίων: Πότε ξεκινά ο λαγός;
## TITLE 23: Φλιτζάνια χωρίς πιατάκια: Πόσα έμειναν όταν έπεσε ο δίσκος της γιαγιάς;
## TITLE 24: Γρίφος με γράμματα: N + I + N + E = 9 και T + E + N = 10 – Βρείτε το T
## TITLE 25: Τέσσερις ορθογώνιες πλάκες και παράθυρο 60 × 80 cm: Πόσες περνούν;
## TITLE 26: Τεστ με Fermat, Γαλιλαίο, Newton και Pascal: Βρείτε τον βαθμό του Γαλιλαίου
## TITLE 27: Προβλήματα μαθηματικών της εβδομάδας 2008–2024 από το Saint Ann’s School
## TITLE 28: Ποιος είναι ο μικρότερος θετικός ακέραιος που δεν διαιρεί το 50!;
## TITLE 29: Πανεπιστήμιο Wisconsin–Platteville: 160 μαθηματικά προβλήματα σε PDF, 2016–2024
## TITLE 30: Για κάθε x στο (0, π/4) αποδείξτε ότι (συνx)^(συν²x) > (ημx)^(ημ²x)
## TITLE 31: Μετρητής ρεύματος 098657: Πότε θα έχει ξανά έξι διαφορετικά ψηφία;
## TITLE 32: Κρυπτάριθμος πρόσθεσης 2BA + C6D = 8AD: Βρείτε τα ψηφία A, B, C, D
## TITLE 33: Μικροί κύκλοι στις γωνίες ισόπλευρου τριγώνου: Λόγος εμβαδών με τον εγγεγραμμένο
## TITLE 34: Τρεις δρομείς σε διαδρομές από ημικύκλια: Ποιος φτάνει πρώτος στον τερματισμό;
## TITLE 35: Το τετράγωνο ενός μη μηδενικού αριθμού είναι το 70% του: Ποιος είναι ο αριθμός;
## TITLE 36: Ρολόι που δείχνει 05:55: Σε πόσα λεπτά θα έχει τέσσερα ίδια ψηφία;
## TITLE 37: 10 τούβλα για 6 λίρες ή 12 για 7 λίρες: Πόσα πούλησε ο καθένας;
## TITLE 38: Ανάβαση 2 km με 15 km/h: Με τι ταχύτητα κατεβαίνουμε για μέση ταχύτητα 24 km/h;
## TITLE 39: Ορθογώνιο κομμάτι 2 × 3 × 6 σε κύβους ακέραιας ακμής: Πόσοι χρειάζονται;
## TITLE 40: Ποιος έκλεψε τις τάρτες της Βασίλισσας; Πέντε προτάσεις και μόνο μία αληθής
## TITLE 41: Αρίθμηση βιβλίου με 852 ψηφία: Ποια είναι η τελευταία σελίδα;
## TITLE 42: Πέντε γράμματα σε πέντε σπίτια: Με πόσους τρόπους φτάνουν σωστά ακριβώς δύο;
## TITLE 43: Στραμμένα μικρά τετράγωνα μέσα σε τετράγωνο: Ποιο κλάσμα είναι σκιασμένο;

## DESC
- 0: Ένα ρολό με 20 m ταινίας έχει εξωτερική ακτίνα 4 cm και πυρήνα 3 cm· πόση είναι η ακτίνα με 80 m ταινίας; Με λύση.
- 1: Οι υποθέσεις αυξάνονται κατά 20% και το ποσοστό επιτυχίας πέφτει από 80% σε 60%· πώς άλλαξε το πλήθος όσων εξιχνιάστηκαν;
- 2: Πρόβλημα διαιρετότητας του JMC 2002: ζητείται το άθροισμα όλων των θετικών ακεραίων N για τους οποίους το 26 αφήνει υπόλοιπο 2.
- 3: Τρίγωνο Reuleaux από τρία τόξα ακτίνας 6 cm και ο εγγεγραμμένος κύκλος του· ζητείται η ακτίνα του κύκλου.
- 4: Ένα πεντάγωνο έχει 5 πλευρές και 5 διαγωνίους· ποιο πολύγωνο έχει διπλάσιες διαγωνίους από πλευρές; Λύση με τον τύπο των διαγωνίων.
- 5: Κανονικό πεντάγωνο και κανονικό εξάγωνο έχουν κοινό τμήμα PR· ζητείται το μέτρο της γωνίας SRU (JMC 2004).
- 6: Σε κανονικό εννεάγωνο ενώνουμε μία κορυφή με τα άκρα της απέναντι πλευράς· πόσες μοίρες είναι η γωνία; Λύση με εγγεγραμμένη γωνία.
- 7: Ένας κύβος 5 × 5 × 5 τρυπιέται πέντε φορές σε κάθε κατεύθυνση· πόσοι μικροί κύβοι μένουν; Λύση με καταμέτρηση ανά στρώση.
- 8: Το άθροισμα πέντε διαδοχικών άρτιων ακεραίων είναι 60· βρείτε τον μικρότερο με τη βοήθεια του μέσου όρου (SMC 1998).
- 9: Τρεις δρομείς ξεκινούν μαζί και τρέχουν με ίδια ταχύτητα σε διαδρομές από ημικύκλια· με ποια σειρά τερματίζουν;
- 10: Στις 2 μ.μ. είχαν ανεβεί το 1/3 και στις 4 μ.μ. τα 3/4 του λόφου· πότε ξεκίνησαν; Πρόβλημα κλασμάτων του JMC 1997 με λύση.
- 11: Ένα ψηφιακό ρολόι δείχνει 05:55· πόσα λεπτά περνούν ώσπου να γίνουν ίδια και τα τέσσερα ψηφία της ένδειξης;
- 12: Κανένας βαθμός δεν δόθηκε σε τρεις από τους 120 μαθητές· πόσα ζεύγη με ίδιο βαθμό υπάρχουν τουλάχιστον; Με λύση.
- 13: Το βάρος του κρεμμυδιού και του κολοκυθιού δίνεται σε σχέση με καρότο 9 kg· βρείτε το συνολικό βάρος με μία εξίσωση (IMC 2005).
- 14: Κολοκύθι, κρεμμύδι και καρότο 9 kg συνδέονται με δύο σχέσεις βάρους· ζητείται το συνολικό βάρος τους (IMC 2005).
- 15: Κάθε βαν μεταφέρει έως 12 τόνους και τα 24 κιβώτια ζυγίζουν 5 τόνους το καθένα· πόσα δρομολόγια απαιτούνται; Με λύση.
- 16: Από τα κορίτσια το 25% και από τα αγόρια το 50% παίρνουν λεωφορείο· ποιο είναι το ποσοστό σε όλο το σχολείο;
- 17: Το συνολικό μήκος των ακμών ενός κύβου σε cm ισούται αριθμητικά με το εμβαδόν του σε cm²· ζητείται ο όγκος (IMC 1998).
- 18: Στο Erewhon το δώδεκα γράφεται 21· τι απάντηση έγραψε μια κάτοικος στην αφαίρεση 729 − 45; Γρίφος του JMC 2002 με λύση.
- 19: Πώς βρίσκουμε το υπόλοιπο του 123456789 × 987654321 με το 6 χωρίς να κάνουμε τον πολλαπλασιασμό (SMC 2002).
- 20: Σχολείο με 48% κορίτσια και 52% αγόρια· από κάθε ομάδα άλλο ποσοστό παίρνει λεωφορείο και ζητείται το συνολικό.
- 21: Ένα αντίτυπο της Οδύσσειας κόστιζε 40 πένες το 1974 και σήμερα 5 λίρες· ζητείται η ποσοστιαία αύξηση της τιμής.
- 22: Η χελώνα ξεκινά στις 8:15 με 4 μίλια την ώρα και ο λαγός τρέχει με 8· τι ώρα πρέπει να ξεκινήσει για να τερματίσουν μαζί;
- 23: Από 12 φλιτζάνια και 10 πιατάκια σπάνε το ένα τρίτο και τα μισά αντίστοιχα· πόσα φλιτζάνια μένουν χωρίς πιατάκι;
- 24: Τα γράμματα E, I, N, T είναι διαφορετικοί θετικοί ακέραιοι με I = 1· από δύο αθροίσματα βρίσκουμε το T (IMC 2003).
- 25: Τέσσερις λεπτές ορθογώνιες πλάκες και ένα παράθυρο 60 × 80 cm· πόσες μπορούν να περάσουν χωρίς να λυγίσουν;
- 26: Από τον μέσο όρο των τεσσάρων και τους μέσους όρους τριών ζευγών βρίσκουμε τον βαθμό του Γαλιλαίου (SMC 1998).
- 27: Κατάλογος συνδέσμων για τα εβδομαδιαία μαθηματικά προβλήματα του Saint Ann’s School του Μπρούκλιν, από το 2008 ως το 2024.
- 28: Το 50! είναι το γινόμενο των ακεραίων από το 1 ως το 50· ποιος είναι ο μικρότερος που δεν το διαιρεί; Σύντομη λύση με πρώτους.
- 29: Σύνδεσμοι προς 160 προβλήματα σε PDF από τον εβδομαδιαίο διαγωνισμό του Πανεπιστημίου Wisconsin–Platteville, 2016–2024.
- 30: Άσκηση απόδειξης: για κάθε x στο (0, π/4) ισχύει η εκθετική ανισότητα με βάσεις το συνx και το ημx.
- 31: Ο μετρητής δείχνει 098657 με έξι διαφορετικά ψηφία· πόσες μονάδες απομένουν ως την επόμενη τέτοια ένδειξη; Με λύση.
- 32: Στην πρόσθεση 2BA + C6D = 8AD αναζητούμε τα ψηφία εξετάζοντας διαδοχικά μονάδες, δεκάδες και εκατοντάδες.
- 33: Τρεις μικροί κύκλοι εφάπτονται στον εγγεγραμμένο κύκλο και στις πλευρές ισόπλευρου τριγώνου· ζητείται ο λόγος των εμβαδών.
- 34: Τρεις διαδρομές από ένα ή δύο ημικύκλια με κοινή αρχή και τέλος· ποιος δρομέας τερματίζει πρώτος με ίδια ταχύτητα; Με λύση.
- 35: Ένας μη μηδενικός αριθμός έχει τετράγωνο ίσο με το 70% του ίδιου· ποιος είναι; Σύντομη λύση με εξίσωση (IMC 2008).
- 36: Πόσα λεπτά μετά τις 05:55 ένα ψηφιακό ρολόι δείχνει για πρώτη φορά τέσσερα ίδια ψηφία; Πρόβλημα του IMC 2003 με λύση.
- 37: Ο Μπομπ και η Γκέρι πούλησαν ίσο αριθμό τούβλων σε άλλη τιμή και διαφέρουν κατά 4 λίρες· πόσα τούβλα πούλησε ο καθένας;
- 38: Μετά από άνοδο 2 km με 15 km/h, ποια ταχύτητα στην κάθοδο 1 km δίνει μέση ταχύτητα 24 km/h; Μια γνωστή παγίδα, με λύση.
- 39: Κόβουμε ολόκληρο ένα ορθογώνιο κομμάτι 2 × 3 × 6 ιντσών σε κύβους ακέραιας ακμής· ποιο είναι το ελάχιστο πλήθος; Με λύση.
- 40: Πέντε προτάσεις για τρεις Βαλέδες και κλεμμένες τάρτες· ακριβώς μία είναι αληθής. Γρίφος λογικής του SMC 2001 με λύση.
- 41: Για την αρίθμηση των σελίδων ενός βιβλίου χρειάζονται 852 ψηφία· βρείτε τον αριθμό της τελευταίας σελίδας (JMC 2007).
- 42: Ένας ταχυδρόμος μοιράζει πέντε γράμματα στην τύχη· με πόσους τρόπους παραδίδονται σωστά ακριβώς δύο; Λύση με διαταράξεις.
- 43: Εννέα σκιασμένα στραμμένα τετράγωνα μέσα σε ένα μεγάλο· ποιο κλάσμα του καλύπτουν; Λύση με καταμέτρηση (JMC 2007).

## DUP 1 — σβήνεται 2262236002078670017, μένει 1320571851360627712, λόγος: ίδια εικόνα, η άλλη είναι 1080 px
## DUP 3 — σβήνεται 5388070640826417629, μένει 4425241128060888810, λόγος: ίδιο πρόβλημα, η άλλη έχει ελληνική εκφώνηση
## DUP 5 — σβήνεται 5182702955374570270, μένει 303833817508147349, λόγος: ίδιο πρόβλημα, η άλλη έχει ελληνική εκφώνηση
## DUP 9 — σβήνεται 3872888494028970038, μένει 366989092255659207, λόγος: ίδιο με το 34, που έχει ελληνική εκφώνηση και τώρα λύση
## DUP 11 — σβήνεται 3743657694199017188, μένει 8976424985286449813, λόγος: ίδιο με το 36, που έχει ελληνική εκφώνηση και τώρα λύση
## DUP 14 — σβήνεται 3184255330122683358, μένει 4733819694096910565, λόγος: ίδια εικόνα με το 13, εδώ παραμορφωμένη
## DUP 16 — σβήνεται 9023286387501417523, μένει 7513722100155608555, λόγος: ίδιο πρόβλημα, η άλλη έχει ελληνική εκφώνηση
## DUP 20 — σβήνεται 90885160838417892, μένει 7513722100155608555, λόγος: ίδιο πρόβλημα, η άλλη έχει ελληνική εκφώνηση
## DUP 21 — σβήνεται 4239539361365371227, μένει 530359987479930162, λόγος: ίδια εικόνα, εδώ πιο παραμορφωμένη
## DUP 25 — σβήνεται 562232034372857380, μένει 3691650249921555574, λόγος: ίδιο πρόβλημα, η άλλη έχει υπόδειξη και έλεγχο απάντησης
## DUP 30 — σβήνεται 9168561816652368088, μένει 5286003078843585977, λόγος: ίδια ανισότητα, η άλλη έχει εκφώνηση σε LaTeX

## IMG 27 — το λογότυπο (17 φορές) ανήκει σε άλλο σχολείο («St. Ann School», με σταυρό) και όχι στο Saint Ann’s School του Μπρούκλιν· αφαιρείται με τα edits, δεν μένει εικόνα

## NOTES
- 39: η υπάρχουσα λύση ελέγχθηκε και είναι σωστή (15), χωρίς edit.
- Στο pw_dup.txt μπήκαν και διπλότυπα της παρτίδας pw1 που σβήνονται υπέρ του pw2: 7438583723769018120 (→34), 1701836414076741109 (→10), 838941824507279305 (→23), 7801449605554394197 (→8), 4749442377407915606 (→26), 3323151912380938581 (→31).
- Αναρτήσεις εκτός παρτίδας που μένουν αλλά δεν έχουν λύση. Ελεγμένες λύσεις για μελλοντική προσθήκη:
  - 4425241128060888810 (Reuleaux): το κέντρο απέχει 6/√3 = 2√3 από κάθε κορυφή, άρα η ακτίνα είναι 6 − 2√3 ≈ 2,54 cm.
  - 303833817508147349 (γωνία SRU): γωνία PRS = 108° − 36° = 72°, γωνία PRU = 120°, άρα SRU = 48°.
  - 7513722100155608555 (λεωφορείο): 0,25·48 + 0,5·52 = 38%.
  - 5286003078843585977 (ανισότητα): με a = ημ²x < 1/2 αρκεί g(a) = (1−a)ln(1−a) − a ln a > 0 στο (0, 1/2)· g(0⁺) = g(1/2) = 0 και g″ = 1/(1−a) − 1/a < 0, άρα g κοίλη και θετική.
- 32: η εικόνα ζητά και το D, αλλά το D δεν προσδιορίζεται μοναδικά· το λέει η λύση.
- 27: οι ημερομηνίες των συνδέσμων έμειναν στα αγγλικά, όπως οι τίτλοι των σελίδων.
