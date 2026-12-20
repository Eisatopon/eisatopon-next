# mo8 group CD (indices 25–49) — fact-check report

Επαληθεύτηκαν: τα shortlist 1995–1998 (#43, #41, #34, #32) με τις πρωτότυπες σελίδες του Kalva (prase.cz/kalva/short/sh95–sh98.html, curl 200) και όλους τους συνδέσμους λύσεων (sh98* όλοι 200· sh97: 4 × 404 και στην πηγή· sh96a1…n4 όλοι 404, sh95: 5 × 404)· οι #41/#43 βρέθηκαν κατασκευασμένα «ψευδο-shortlist» και ελέγχθηκαν με αντιπαραδείγματα (mo8CD/false41_43.py)· οι συντομευμένες εκφωνήσεις των #32/#34 αποκαταστάθηκαν αυτολεξεί από το Kalva. IMO 2017 (#44): imo-official results/team/year/2017 (111 ομάδες, Greece 12η με 127, όλοι οι ατομικοί βαθμοί/κατατάξεις/μετάλλια του πίνακα ίδιοι) και ιστορικό HEL (12η = καλύτερη θέση)· νέα URL /results/team/year/2017/country/HEL/ και /results/contestant/<id>/ (200). #38: όλα τα imo-official /editions/<έτος>/ 1959–2018 (χωρίς 1980) → 200 με σωστό <title>, τα PDF shortlist 2006–2016 → 200 application/pdf. #30 vs #10: όλοι οι 46 σύνδεσμοι PDF του #30 (200) υπάρχουν στο #10. #46: εσωτερική συνέπεια του πίνακα JBMO 2017 (αθροίσματα, σειρά, μετάλλια, 5 ελληνικά χάλκινα). Υπολογιστικά (mo8CD_riddles.py): #35 M = 1996, P(x)=x²+x· #29 Π3 μικρών (117, 156, 195), Π1 μεγάλων (κλειστός τύπος και v2). latexrender: #39 22/22 διακριτές εικόνες VERIFIED (md5)· #36 44/45 VERIFIED + 1 READ (ο πίνακας-τρίγωνο)· #42 58/65 VERIFIED + 7 READ (μαθηματικά ελέγχθηκαν, mo8CD_42math.py). Κάθε OLD ελέγχθηκε με content.count(OLD)==1 και οι διορθώσεις ενός post δεν επικαλύπτονται (εφαρμόζονται με οποιαδήποτε σειρά). Δεν προτείνονται διορθώσεις κειμένου για #28, #41, #43 (DUP/DRAFT). Στο #42 τα σημεία είναι σε \rm{…} (όρθια), όπως στο πρωτότυπο.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 2"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 3"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 4"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 5"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 6"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 8"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 9"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 10"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 11"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 12"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 13"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 14"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 15"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 16"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 17"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 18"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 19"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 20"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 21"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 22"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 23"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 24"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 25"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 26"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 27"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 25 — Σπασμένη εικόνα-βέλος (http, display:block)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="http://recreatiimatematice.ro/clipart/arrow.jpg" alt="Training problems for mathematical contests - Εικόνα 28"/>
```
NEW:
```
&rarr;
```
Evidence: curl https://recreatiimatematice.ro/ → 000 (ο server δεν δέχεται HTTPS), οπότε η http εικόνα σε https σελίδα μπλοκάρεται ως mixed content· επιπλέον με display:block σπάει τη γραμμή «Issue … → Statements». Αντικατάσταση με το σύμβολο βέλους.

## 29 — Σημείο Ε εκτός math (ελληνικό Ε)
OLD:
```
στο μέσον Ε της
```
NEW:
```
στο μέσον $E$ της
```
Evidence: Το «Ε» είναι ελληνικό κεφαλαίο έψιλον εκτός math, ενώ παρακάτω γράφεται $\Gamma EZ$, $E\Theta$ (λατινικό E σε math).

## 29 — Σημείο H εκτός math
OLD:
```
στο σημείο H και
```
NEW:
```
στο σημείο $H$ και
```
Evidence: Ασυνέπεια/σπασμένη σήμανση: τα υπόλοιπα σύμβολα του κειμένου είναι σε $…$.

## 29 — Σημείο K εκτός math
OLD:
```
στο σημείο K και
```
NEW:
```
στο σημείο $K$ και
```
Evidence: Ασυνέπεια/σπασμένη σήμανση: τα υπόλοιπα σύμβολα του κειμένου είναι σε $…$.

## 29 — Μεγάλοι Π1: 3^{n-1} → 3^{\nu-1}
OLD:
```
3^{n-1},\, \nu \geq 2
```
NEW:
```
3^{\nu-1},\, \nu \geq 2
```
Evidence: Ο δείκτης της ακολουθίας είναι ν· το n δεν ορίζεται. mo8CD_riddles.py: με α_ν=5α_{ν-1}+3^{ν-1}, α_1=1 ισχύει α_ν=(5^ν-3^ν)/2 («closed form (5^v-3^v)/2 ok: True») και v2(α_{2^j})=j+2 («[3, 4, 5, …, 10]»), άρα το πρόβλημα είναι καλά ορισμένο μόνο με ν.

## 29 — Μεγάλοι Π2: raw LaTeX AB\Gamma
OLD:
```
τρίγωνο AB\Gamma εγγεγραμμένο
```
NEW:
```
τρίγωνο $AB\Gamma$ εγγεγραμμένο
```
Evidence: Ακατέργαστο LaTeX χωρίς delimiters (εμφανίζεται «AB\Gamma»).

## 29 — Μεγάλοι Π2: σημείο Z εκτός math
OLD:
```
σημείο Z. Αν
```
NEW:
```
σημείο $Z$. Αν
```
Evidence: Ασυνέπεια/σπασμένη σήμανση: τα υπόλοιπα σύμβολα του κειμένου είναι σε $…$.

## 29 — Μεγάλοι Π4: raw LaTeX \nu \mu
OLD:
```
σε \nu \mu μοναδιαία
```
NEW:
```
σε $\nu \mu$ μοναδιαία
```
Evidence: Ακατέργαστο LaTeX χωρίς delimiters (εμφανίζεται «\nu \mu»).

## 29 — Μεγάλοι Π4: N εκτός math
OLD:
```
πιόνι σε N μοναδιαία
```
NEW:
```
πιόνι σε $N$ μοναδιαία
```
Evidence: Ασυνέπεια/σπασμένη σήμανση: τα υπόλοιπα σύμβολα του κειμένου είναι σε $…$.

## 29 — Μεγάλοι Π4: N εκτός math (2)
OLD:
```
του αριθμού N των
```
NEW:
```
του αριθμού $N$ των
```
Evidence: Ασυνέπεια/σπασμένη σήμανση: τα υπόλοιπα σύμβολα του κειμένου είναι σε $…$.

## 31 — Ορθογραφία: εταιρίες → εταιρείες
OLD:
```
τις εταιρίες
```
NEW:
```
τις εταιρείες
```
Evidence: Ομοιομορφία με το «μεταφορικές εταιρείες» της προηγούμενης πρότασης (ΛΚΝ: «εταιρεία»).

## 31 — Γραμματική: οποιονδήποτε πλανήτη
OLD:
```
οποιοδήποτε πλανήτη
```
NEW:
```
οποιονδήποτε πλανήτη
```
Evidence: Αιτιατική αρσενικού: «από οποιονδήποτε πλανήτη».

## 32 — C2: «certain recursive conditions» → πλήρης εκφώνηση
OLD:
```
An odd \(n\)-admissible sequence satisfies certain recursive conditions; an even one satisfies others. Show that for \(n&gt;8\) infinitely many positive integers are not \(n\)-attainable, and all but 7 are 3-attainable.
```
NEW:
```
\(n\) is a fixed positive integer. An odd \(n\)-admissible sequence \(a_1,a_2,a_3,\dots\) satisfies: (1) \(a_1=1\); (2) \(a_{2k}=a_{2k-1}+2\) or \(a_{2k-1}+n\); (3) \(a_{2k+1}=2a_{2k}\) or \(n\,a_{2k}\). An even \(n\)-admissible sequence satisfies: (1) \(a_1=1\); (2) \(a_{2k}=2a_{2k-1}\) or \(n\,a_{2k-1}\); (3) \(a_{2k+1}=a_{2k}+2\) or \(a_{2k}+n\). An integer \(m&gt;1\) is \(n\)-attainable if it belongs to an odd or an even \(n\)-admissible sequence. Show that for \(n&gt;8\) there are infinitely many positive integers which are not \(n\)-attainable. Show that all positive integers except 7 are 3-attainable.
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «C2. n is a fixed positive integer. An odd n-admissible sequence a 1 , a 2 , a 3 , ... satisfies the following conditions: (1) a 1 = 1; (2) a 2k = a 2k-1 + 2 or a 2k-1 + n; (3) a 2k+1 = 2a 2k or n a 2k . An even n-admissible sequence satisfies (1) a 1 = 1; (2) a 2k = 2a 2k-1 or n a 2k-1 ; (3) a 2k+1 = a 2k + 2 or a 2k + n. An integer m > 1 is n-attainable if …»

## 32 — C4: ορισμός του «splits» και markdown αστερίσκοι
OLD:
```
If \(A\) is a permutation of \(\{1,\dots,n\}\) and \(B\subset\{1,\dots,n\}\), prove there’s a permutation that *splits* all of a family of \(n-2\) such subsets.
```
NEW:
```
If \(A\) is a permutation of \(1,2,\dots,n\) and \(B\) is a subset of \(\{1,2,\dots,n\}\), then we say that \(A\) <em>splits</em> \(B\) if we can find three elements of \(A\) such that the middle element does not belong to \(B\), but the outer two do. Show that if we take any \(n-2\) subsets of \(\{1,2,\dots,n\}\), each with at least 2 and at most \(n-1\) elements, then there is a permutation of \(1,2,\dots,n\) which splits all of them.
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «C4. If A is a permutation of 1, 2, 3, ... , n and B is a subset of {1, 2, ... , n}, then we say that A splits B if we can find three elements of A such that the middle element does not belong to B, but the outer two do. … Show that if we take any n-2 subsets of {1, 2, ... , n}, each with at least 2 and at most n-1 elements, then there is a permutation of 1, 2, ... , n which splits all of them.»

## 32 — C6: «certain properties» → πλήρης εκφώνηση
OLD:
```
In the complete graph on 10 points, show 5-edge-coloring exists with certain properties, but 4-edge-coloring with analogous properties does not.
```
NEW:
```
\(G\) is the complete graph on 10 points. Show that we can color each edge with one of 5 colors so that for any 5 points we can find 5 differently colored edges all of whose endpoints are amongst the 5 points. Show that we cannot color each edge with one of 4 colors so that for any 4 points we can find 4 differently colored edges with all endpoints amongst the 4 points.
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «C6. G is the complete graph on 10 points … Show that we can color each edge with one of 5 colors so that for any 5 points we can find 5 differently colored edges all of whose endpoints are amongst the 5 points. Show that we cannot color each edge with one of 4 colors so that for any 4 points we can find 4 differently colored edges with all endpoints amongst the 4 points.»

## 32 — C7: λείπει ο κανόνας της κίνησης
OLD:
```
Some cards are black/white on opposite sides on an \(m\times n\) board. Determine for which \(m,n\) all cards can be removed by successive moves.
```
NEW:
```
Some cards have one side white and the other side black. A card is placed on each square of an \(m\times n\) board. All cards are white side up, except for the card in the top left corner. A move is to remove any black card and to turn over any cards on squares which share an edge with the square from which the card was taken. For which \(m,n\) can one remove all the cards from the board by a sequence of moves?
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «C7. Some cards have one side white and the other side black. A card is placed on each square of an m x n board. All cards are white side up, except for the card in the top left corner. A move is to remove any black card and to turn over any cards on squares which share an edge with the square from which the card was taken. For which m, n can one remove all the cards from the board by a sequence of moves.»

## 32 — G4: «satisfy angle equalities» → οι ισότητες
OLD:
```
Points \(M,N\) inside triangle \(ABC\) satisfy angle equalities; show
```
NEW:
```
Points \(M,N\) inside triangle \(ABC\) satisfy \(\angle MAB=\angle NAC\) and \(\angle MBA=\angle NBC\). Show that
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «G4. M and N are points inside the triangle ABC such that ∠MAB = ∠NAC and ∠MBA = ∠NBC. Show that AM·AN/(AB·AC) + BM·BN/(BA·BC) + CM·CN/(CA·CB) = 1.»

## 32 — G5: ορισμός O, H, R
OLD:
```
In triangle \(ABC\), let \(D,E,F\) be reflections
```
NEW:
```
In triangle \(ABC\) with circumcenter \(O\), orthocenter \(H\) and circumradius \(R\), let \(D,E,F\) be reflections
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «G5. ABC is a triangle with circumcenter O, orthocenter H and circumradius R. The points D, E, F are the reflections of A, B, C respectively, in the opposite sides. Show that they are collinear iff OH = 2R.»

## 32 — G8: «defined as usual» → ορισμοί E, X, Y, Z
OLD:
```
With \(E\), \(X\), \(Y\), \(Z\) defined as usual, show
```
NEW:
```
\(E\) is the reflection of \(A\) in \(BC\), \(X\) is the foot of the perpendicular from \(A\) to \(BE\), \(Y\) is the midpoint of \(AX\), and the line \(BY\) meets the circumcircle again at \(Z\). Show
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «G8. … The tangent at A to the circumcircle meets the line BC at D. E is the reflection of A in BC. X is the foot of the perpendicular from A to BE. Y is the midpoint of AX. The line BY meets the circumcircle again at Z. Show that BD is tangent to the circumcircle of ADZ.»

## 32 — N3: «4 different integers»
OLD:
```
there are \(a,b,c,d\) with
```
NEW:
```
there are 4 different integers \(a,b,c,d\) with
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «N3. Find the smallest n such that given any n distinct integers one can always find 4 different integers a, b, c, d such that a + b = c + d mod 20.»

## 32 — N4: «certain recurrence conditions» → ορισμός
OLD:
```
A sequence \((a_n)\) is defined by certain recurrence conditions. Find \(a_{1998}\).
```
NEW:
```
The sequence \(a_1,a_2,a_3,\dots\) is defined as follows: \(a_1=1\), and \(a_n\) is the smallest integer greater than \(a_{n-1}\) such that we cannot find \(1\le i,j,k\le n\) (not necessarily distinct) with \(a_i+a_j=3a_k\). Find \(a_{1998}\).
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «N4. The sequence a 1 , a 2 , a 3 , ... is defined as follows. a 1 = 1. a n is the smallest integer greater than a n-1 such that we cannot find 1 ≤ i, j, k ≤ n (not necessarily distinct) such that a i + a j = 3a k . Find a 1998 .»

## 32 — N8: λείπει «0 ≤ a_0 < a_1 < …»
OLD:
```
A sequence \((a_k)\) has every non-neg integer uniquely expressible as
```
NEW:
```
The sequence \(0\le a_0\lt a_1\lt a_2\lt\cdots\) is such that every non-negative integer can be uniquely expressed as
```
Evidence: prase.cz/kalva/short/sh98.html (curl 200): «N8. The sequence 0 ≤ a 0 < a 1 < a 2 < ... is such that every non-negative integer can be uniquely expressed as a i + 2a j + 4a k (where i, j, k are not necessarily distinct). Find a 1998 .»

## 33 — Λατινικό K στο «Κάντε»
OLD:
```
Kάντε κλικ
```
NEW:
```
Κάντε κλικ
```
Evidence: Το πρώτο γράμμα είναι λατινικό K (U+004B).

## 34 — AI artifact στο σχόλιο HTML
OLD:
```
<!--IMO 1997 Shortlisted Problems | Source: https://prase.cz/kalva/short/sh97.html :contentReference[oaicite:1]{index=1}-->
```
NEW:
```
<!--IMO 1997 Shortlisted Problems | Source: https://prase.cz/kalva/short/sh97.html-->
```
Evidence: Υπόλειμμα ChatGPT «:contentReference[oaicite:1]{index=1}».

## 34 — Λάθος επικεφαλίδα (όλα τα προβλήματα κάτω από «Combinatorics & Algebra»)
OLD:
```
<h2>Combinatorics &amp; Algebra</h2>
```
NEW:
```
<h2>Problems</h2>
```
Evidence: Η σελίδα-πηγή δεν έχει κατηγορίες· κάτω από την επικεφαλίδα υπάρχουν και γεωμετρικά (5, 7, 9, 16, 18, 20, 23, 25). prase.cz/kalva/short/sh97.html: «38th IMO 1997 shortlisted problems 2. The sequences R n …» (αριθμημένα χωρίς κατηγορίες).

## 34 — Πρόβλημα 25: ακατανόητη σύνοψη (P, Q αόριστα)
OLD:
```
In triangle \(ABC\), bisectors meet the circumcircle again at \(K,L,M\). Let \(X\) on \(AB\). Lines through \(X\) parallel to \(AK,BL\) intersect perpendiculars from \(B,A\). Show that \(KP,LQ,MX\) concur.
```
NEW:
```
\(ABC\) is a triangle. The bisectors of \(A,B,C\) meet the circumcircle again at \(K,L,M\) respectively. \(X\) is a point on the side \(AB\) (not one of the vertices). \(P\) is the intersection of the line through \(X\) parallel to \(AK\) and the line through \(B\) perpendicular to \(BL\). \(Q\) is the intersection of the line through \(X\) parallel to \(BL\) and the line through \(A\) perpendicular to \(AK\). Show that \(KP,LQ,MX\) are concurrent.
```
Evidence: prase.cz/kalva/short/sh97.html: «25. ABC is a triangle. The bisectors of A, B, C meet the circumcircle again at K, L, M respectively. X is a point on the side AB (not one of the vertices). P is the intersection of the line through X parallel to AK and the line through B perpendicular to BL. Q is the intersection of the line through X parallel to BL and the line through A perpendicular to AK. Show that KP, LQ and MX are concurrent.»

## 34 — Πρόβλημα 20: «D on BC» χωρίς «not at either vertex»
OLD:
```
\(D\) is a point on \(BC\). The line
```
NEW:
```
\(D\) is a point on the side \(BC\) (not at either vertex). The line
```
Evidence: prase.cz/kalva/short/sh97.html: «20. ABC is a triangle. D is a point on the side BC (not at either vertex).»

## 34 — Νεκρός σύνδεσμος λύσης sh979 (404 και στην πηγή)
OLD:
```

<a class="solutionS" href="https://prase.cz/kalva/short/soln/sh979.html" target="_blank">S</a>
```
NEW:
```

```
Evidence: curl https://prase.cz/kalva/short/soln/sh979.html → 404· η ίδια η σελίδα sh97.html παραπέμπει εκεί, άρα η λύση δεν υπάρχει πλέον στο kalva (άλλη επαληθευμένη θέση δεν βρέθηκε). Αφαιρείται το κουμπί «S».

## 34 — Νεκρός σύνδεσμος λύσης sh9716 (404 και στην πηγή)
OLD:
```

<a class="solutionS" href="https://prase.cz/kalva/short/soln/sh9716.html" target="_blank">S</a>
```
NEW:
```

```
Evidence: curl https://prase.cz/kalva/short/soln/sh9716.html → 404· η ίδια η σελίδα sh97.html παραπέμπει εκεί, άρα η λύση δεν υπάρχει πλέον στο kalva (άλλη επαληθευμένη θέση δεν βρέθηκε). Αφαιρείται το κουμπί «S».

## 34 — Νεκρός σύνδεσμος λύσης sh9720 (404 και στην πηγή)
OLD:
```

<a class="solutionS" href="https://prase.cz/kalva/short/soln/sh9720.html" target="_blank">S</a>
```
NEW:
```

```
Evidence: curl https://prase.cz/kalva/short/soln/sh9720.html → 404· η ίδια η σελίδα sh97.html παραπέμπει εκεί, άρα η λύση δεν υπάρχει πλέον στο kalva (άλλη επαληθευμένη θέση δεν βρέθηκε). Αφαιρείται το κουμπί «S».

## 34 — Νεκρός σύνδεσμος λύσης sh9725 (404 και στην πηγή)
OLD:
```

<a class="solutionS" href="https://prase.cz/kalva/short/soln/sh9725.html" target="_blank">S</a>
```
NEW:
```

```
Evidence: curl https://prase.cz/kalva/short/soln/sh9725.html → 404· η ίδια η σελίδα sh97.html παραπέμπει εκεί, άρα η λύση δεν υπάρχει πλέον στο kalva (άλλη επαληθευμένη θέση δεν βρέθηκε). Αφαιρείται το κουμπί «S».

## 35 — Ελληνικό Μ μέσα σε math (1)
OLD:
```
αριθμός $Μ$ έχει
```
NEW:
```
αριθμός $M$ έχει
```
Evidence: Το $Μ$ είναι ελληνικό κεφαλαίο μι (U+039C) μέσα σε math.

## 35 — Ελληνικό Μ μέσα σε math (2)
OLD:
```
ο αριθμός $Μ$.
```
NEW:
```
ο αριθμός $M$.
```
Evidence: Όπως παραπάνω (U+039C μέσα σε math).

## 35 — Μοίρες 90^0
OLD:
```
90^0$ και
```
NEW:
```
90^\circ$ και
```
Evidence: «^0» σημαίνει εκθέτη 0· σωστό σύμβολο μοίρας ^\circ.

## 35 — Μοίρες 180^0
OLD:
```
180^0$
```
NEW:
```
180^\circ$
```
Evidence: Όπως παραπάνω.

## 36 — Τονισμός: πώς
OLD:
```
το πως τοποθετεί
```
NEW:
```
το πώς τοποθετεί
```
Evidence: Ερωτηματικό «πώς» (πλάγια ερώτηση) τονίζεται.

## 36 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="1η ΗΜΕΡΑ"/>
```
NEW:
```
\(ABC\)
```
Evidence: md5(«ABC») = 902fbdd2b1df0c4f70b4a5d23525e932 (VERIFIED)

## 36 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/07710b5c43702a8bb7b9104eacc6ba71.png" alt="1η ΗΜΕΡΑ - Εικόνα 2"/>
```
NEW:
```
\(\Gamma\)
```
Evidence: md5(«\Gamma») = 07710b5c43702a8bb7b9104eacc6ba71 (VERIFIED)

## 36 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="1η ΗΜΕΡΑ - Εικόνα 3"/>
```
NEW:
```
\(D\)
```
Evidence: md5(«D») = f623e75af30e62bbd73d6df5b50bb7b5 (VERIFIED)

## 36 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="1η ΗΜΕΡΑ - Εικόνα 4"/>
```
NEW:
```
\(E\)
```
Evidence: md5(«E») = 3a3ea00cfc35332cedf6e5e9a32e94da (VERIFIED)

## 36 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="1η ΗΜΕΡΑ - Εικόνα 5"/>
```
NEW:
```
\(AB\)
```
Evidence: md5(«AB») = b86fc6b051f63d73de262d4c34e3a0a9 (VERIFIED)

## 36 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="1η ΗΜΕΡΑ - Εικόνα 6"/>
```
NEW:
```
\(AC\)
```
Evidence: md5(«AC») = 4144e097d2fa7a491cec2a7a4322f2bc (VERIFIED)

## 36 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9d4cb850d8bfc6f9fa1b3aa94c2f42b.png" alt="1η ΗΜΕΡΑ - Εικόνα 7"/>
```
NEW:
```
\(AD = AE\)
```
Evidence: md5(«AD = AE») = b9d4cb850d8bfc6f9fa1b3aa94c2f42b (VERIFIED)

## 36 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/87a47565be4714701a8bc2354cbaea36.png" alt="1η ΗΜΕΡΑ - Εικόνα 9"/>
```
NEW:
```
\(BD\)
```
Evidence: md5(«BD») = 87a47565be4714701a8bc2354cbaea36 (VERIFIED)

## 36 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7a86131338bf955e0a56311f264aa6aa.png" alt="1η ΗΜΕΡΑ - Εικόνα 10"/>
```
NEW:
```
\(CE\)
```
Evidence: md5(«CE») = 7a86131338bf955e0a56311f264aa6aa (VERIFIED)

## 36 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="1η ΗΜΕΡΑ - Εικόνα 11"/>
```
NEW:
```
\(AB\)
```
Evidence: md5(«AB») = b86fc6b051f63d73de262d4c34e3a0a9 (VERIFIED)

## 36 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="1η ΗΜΕΡΑ - Εικόνα 12"/>
```
NEW:
```
\(AC\)
```
Evidence: md5(«AC») = 4144e097d2fa7a491cec2a7a4322f2bc (VERIFIED)

## 36 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/07710b5c43702a8bb7b9104eacc6ba71.png" alt="1η ΗΜΕΡΑ - Εικόνα 13"/>
```
NEW:
```
\(\Gamma\)
```
Evidence: md5(«\Gamma») = 07710b5c43702a8bb7b9104eacc6ba71 (VERIFIED)

## 36 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/800618943025315f869e4e1f09471012.png" alt="1η ΗΜΕΡΑ - Εικόνα 14"/>
```
NEW:
```
\(F\)
```
Evidence: md5(«F») = 800618943025315f869e4e1f09471012 (VERIFIED)

## 36 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dfcf28d0734569a6a693bc8194de62bf.png" alt="1η ΗΜΕΡΑ - Εικόνα 15"/>
```
NEW:
```
\(G\)
```
Evidence: md5(«G») = dfcf28d0734569a6a693bc8194de62bf (VERIFIED)

## 36 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a52f3c22ed6fcde5bf696a6c02c9e73.png" alt="1η ΗΜΕΡΑ - Εικόνα 16"/>
```
NEW:
```
\(DE\) 
```
Evidence: md5(«DE») = 3a52f3c22ed6fcde5bf696a6c02c9e73 (VERIFIED)

## 36 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2a5271c118492b7bb2274dd278a033ba.png" alt="1η ΗΜΕΡΑ - Εικόνα 17"/>
```
NEW:
```
\(FG\)
```
Evidence: md5(«FG») = 2a5271c118492b7bb2274dd278a033ba (VERIFIED)

## 36 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f450dbc591535aac39a439db02506de.png" alt="1η ΗΜΕΡΑ - Εικόνα 18"/>
```
NEW:
```
\(n \geqslant 3\)
```
Evidence: md5(«n \geqslant 3») = 8f450dbc591535aac39a439db02506de (VERIFIED)

## 36 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0294ba7dff029b3259f2f026c75105bc.png" alt="1η ΗΜΕΡΑ - Εικόνα 19"/>
```
NEW:
```
\(a_1, a_2, \dots, a_{n + 2}\)
```
Evidence: md5(«a_1, a_2, \dots a_{n + 2}») = 0294ba7dff029b3259f2f026c75105bc (VERIFIED)

## 36 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/313dbe0142dade1f2ce427b98c302bc5.png" alt="1η ΗΜΕΡΑ - Εικόνα 20"/>
```
NEW:
```
\(a_{n + 1} = a_1\)
```
Evidence: md5(«a_{n + 1} = a_1») = 313dbe0142dade1f2ce427b98c302bc5 (VERIFIED)

## 36 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9c828f04864fb70f1a187a98855145ae.png" alt="1η ΗΜΕΡΑ - Εικόνα 21"/>
```
NEW:
```
\(a_{n + 2} = a_2\)
```
Evidence: md5(«a_{n + 2} = a_2») = 9c828f04864fb70f1a187a98855145ae (VERIFIED)

## 36 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/781fbc18cd1d503120dc138aa199a01e.png" alt="1η ΗΜΕΡΑ - Εικόνα 22"/>
```
NEW:
```
\(a_ia_{i + 1} + 1 = a_{i + 2}\)
```
Evidence: md5(«a_ia_{i + 1} + 1 = a_{i + 2}») = 781fbc18cd1d503120dc138aa199a01e (VERIFIED)

## 36 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c920fc4d5c6089bdd8de183afa5d9dbf.png" alt="1η ΗΜΕΡΑ - Εικόνα 23"/>
```
NEW:
```
\(i = 1, 2, \dots, n\)
```
Evidence: md5(«i = 1, 2, \dots, n») = c920fc4d5c6089bdd8de183afa5d9dbf (VERIFIED)

## 36 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c4ca4238a0b923820dcc509a6f75849b.png" alt="1η ΗΜΕΡΑ - Εικόνα 24"/>
```
NEW:
```
\(1\)
```
Evidence: md5(«1») = c4ca4238a0b923820dcc509a6f75849b (VERIFIED)

## 36 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d3d9446802a44259755d38e6d163e820.png" alt="1η ΗΜΕΡΑ - Εικόνα 25"/>
```
NEW:
```
\(10\)
```
Evidence: md5(«10») = d3d9446802a44259755d38e6d163e820 (VERIFIED)

## 36 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0c7a4d0bbb5fda843110eda66b846eac.png" alt="1η ΗΜΕΡΑ - Εικόνα 26"/>
```
NEW:
```
\[\begin{array}{ccccccc} &&&4&&& \\ &&2&&6&& \\ &5&&7&&1& \\ 8&&3&&10&&9 \end{array}\]
```
Evidence: Ανάγνωση εικόνας 0c7a4d0bbb5fda843110eda66b846eac (READ): \begin{array}{ccccccc} &&&4&&& \\ &&2&&6&& \\ &5&&7&&1& \\ 8&&3&&10&&9 \end{array}

## 36 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/84ddfb34126fc3a48ee38d7044e87276.png" alt="1η ΗΜΕΡΑ - Εικόνα 27"/>
```
NEW:
```
\(2018\)
```
Evidence: md5(«2018») = 84ddfb34126fc3a48ee38d7044e87276 (VERIFIED)

## 36 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c4ca4238a0b923820dcc509a6f75849b.png" alt="1η ΗΜΕΡΑ - Εικόνα 28"/>
```
NEW:
```
\(1\)
```
Evidence: md5(«1») = c4ca4238a0b923820dcc509a6f75849b (VERIFIED)

## 36 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b6ea6a0d96ef092c7d5f2464fd9a2eb8.png" alt="1η ΗΜΕΡΑ - Εικόνα 29"/>
```
NEW:
```
\(1+2+\cdots+2018\)
```
Evidence: md5(«1+2+\cdots+2018») = b6ea6a0d96ef092c7d5f2464fd9a2eb8 (VERIFIED)

## 36 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/49b311da0ed4baee4da4dd66e37ef59c.png" alt="2η ΗΜΕΡΑ"/>
```
NEW:
```
\((x, y)\)
```
Evidence: md5(«(x, y)») = 49b311da0ed4baee4da4dd66e37ef59c (VERIFIED)

## 36 — latexrender εικόνα #30
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9dd4e461268c8034f5c8564e155c67a6.png" alt="2η ΗΜΕΡΑ - Εικόνα 2"/>
```
NEW:
```
\(x\)
```
Evidence: md5(«x») = 9dd4e461268c8034f5c8564e155c67a6 (VERIFIED)

## 36 — latexrender εικόνα #31
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/415290769594460e2e485922904f345d.png" alt="2η ΗΜΕΡΑ - Εικόνα 3"/>
```
NEW:
```
\(y\)
```
Evidence: md5(«y») = 415290769594460e2e485922904f345d (VERIFIED)

## 36 — latexrender εικόνα #32
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/98f13708210194c475687be6106a3b84.png" alt="2η ΗΜΕΡΑ - Εικόνα 4"/>
```
NEW:
```
\(20\)
```
Evidence: md5(«20») = 98f13708210194c475687be6106a3b84 (VERIFIED)

## 36 — latexrender εικόνα #33
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18d8042386b79e2c279fd162df0205c8.png" alt="2η ΗΜΕΡΑ - Εικόνα 5"/>
```
NEW:
```
\(400\)
```
Evidence: md5(«400») = 18d8042386b79e2c279fd162df0205c8 (VERIFIED)

## 36 — latexrender εικόνα #34
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/aa4e3cfb024c7ff30a8846913966dfb1.png" alt="2η ΗΜΕΡΑ - Εικόνα 6"/>
```
NEW:
```
\(\sqrt{5}\)
```
Evidence: md5(«\sqrt{5}») = aa4e3cfb024c7ff30a8846913966dfb1 (VERIFIED)

## 36 — latexrender εικόνα #35
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a5f3c6a11b03839d46af9fb43c97c188.png" alt="2η ΗΜΕΡΑ - Εικόνα 7"/>
```
NEW:
```
\(K\)
```
Evidence: md5(«K») = a5f3c6a11b03839d46af9fb43c97c188 (VERIFIED)

## 36 — latexrender εικόνα #36
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a5f3c6a11b03839d46af9fb43c97c188.png" alt="2η ΗΜΕΡΑ - Εικόνα 8"/>
```
NEW:
```
\(K\)
```
Evidence: md5(«K») = a5f3c6a11b03839d46af9fb43c97c188 (VERIFIED)

## 36 — latexrender εικόνα #37
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/52317e7d1889acfa18a311a6fd7a7c80.png" alt="2η ΗΜΕΡΑ - Εικόνα 9"/>
```
NEW:
```
\(a_1,a_2,\ldots\)
```
Evidence: md5(«a_1,a_2,\ldots») = 52317e7d1889acfa18a311a6fd7a7c80 (VERIFIED)

## 36 — latexrender εικόνα #38
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f6fb3258ec17ee260984f55232460d14.png" alt="2η ΗΜΕΡΑ - Εικόνα 10"/>
```
NEW:
```
\(N > 1\)
```
Evidence: md5(«N > 1») = f6fb3258ec17ee260984f55232460d14 (VERIFIED)

## 36 — latexrender εικόνα #39
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9add6db89f9d9c884e01bbf6b40bd064.png" alt="2η ΗΜΕΡΑ - Εικόνα 11"/>
```
NEW:
```
\(n \geqslant N\)
```
Evidence: md5(«n \geqslant N») = 9add6db89f9d9c884e01bbf6b40bd064 (VERIFIED)

## 36 — latexrender εικόνα #40
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ccd63489ae5fe77e501d30ae17bc8270.png" alt="2η ΗΜΕΡΑ - Εικόνα 12"/>
```
NEW:
```
\[\displaystyle \frac{a_1}{a_2} + \frac{a_2}{a_3} + \ldots + \frac{a_{n-1}}{a_n} + \frac{a_n}{a_1}\]
```
Evidence: md5(«\displaystyle \frac{a_1}{a_2} + \frac{a_2}{a_3} + \ldots + \frac{a_{n-1}}{a_n} + \frac{a_n}{a_1}») = ccd63489ae5fe77e501d30ae17bc8270 (VERIFIED)

## 36 — latexrender εικόνα #41
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="2η ΗΜΕΡΑ - Εικόνα 13"/>
```
NEW:
```
\(M\)
```
Evidence: md5(«M») = 69691c7bdcc3ce6d5d8a1361f22d04ac (VERIFIED)

## 36 — latexrender εικόνα #42
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/58d18ea83e74b6a585d60f663edb4aa1.png" alt="2η ΗΜΕΡΑ - Εικόνα 14"/>
```
NEW:
```
\(a_m = a_{m+1}\)
```
Evidence: md5(«a_m = a_{m+1}») = 58d18ea83e74b6a585d60f663edb4aa1 (VERIFIED)

## 36 — latexrender εικόνα #43
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/39a38e3e0b9ebdb8a9092c847057c012.png" alt="2η ΗΜΕΡΑ - Εικόνα 15"/>
```
NEW:
```
\(m \geqslant M\)
```
Evidence: md5(«m \geqslant M») = 39a38e3e0b9ebdb8a9092c847057c012 (VERIFIED)

## 36 — latexrender εικόνα #44
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="2η ΗΜΕΡΑ - Εικόνα 16"/>
```
NEW:
```
\(ABCD\)
```
Evidence: md5(«ABCD») = cb08ca4a7bb5f9683c19133a84872ca7 (VERIFIED)

## 36 — latexrender εικόνα #45
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3efa0da790249fdab90a9a369a6987ef.png" alt="2η ΗΜΕΡΑ - Εικόνα 17"/>
```
NEW:
```
\(AB\cdot  CD\)
```
Evidence: md5(«AB\cdot  CD») = 3efa0da790249fdab90a9a369a6987ef (VERIFIED)

## 36 — latexrender εικόνα #46
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0d4eb39bb4d342f568e220003e36967b.png" alt="2η ΗΜΕΡΑ - Εικόνα 18"/>
```
NEW:
```
\(BC\cdot  DA\)
```
Evidence: md5(«BC\cdot  DA») = 0d4eb39bb4d342f568e220003e36967b (VERIFIED)

## 36 — latexrender εικόνα #47
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/02129bb861061d1a052c592e2dc6b383.png" alt="2η ΗΜΕΡΑ - Εικόνα 19"/>
```
NEW:
```
\(X\)
```
Evidence: md5(«X») = 02129bb861061d1a052c592e2dc6b383 (VERIFIED)

## 36 — latexrender εικόνα #48
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="2η ΗΜΕΡΑ - Εικόνα 20"/>
```
NEW:
```
\(ABCD\)
```
Evidence: md5(«ABCD») = cb08ca4a7bb5f9683c19133a84872ca7 (VERIFIED)

## 36 — latexrender εικόνα #49
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/89d3af19d55656101116989817a18967.png" alt="2η ΗΜΕΡΑ - Εικόνα 21"/>
```
NEW:
```
\(\angle{XAB} = \angle{XCD}\)
```
Evidence: md5(«\angle{XAB} = \angle{XCD}») = 89d3af19d55656101116989817a18967 (VERIFIED)

## 36 — latexrender εικόνα #50
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9133d6f9772693d2872fcdbc7c55ace9.png" alt="2η ΗΜΕΡΑ - Εικόνα 22"/>
```
NEW:
```
\(\angle{XBC} = \angle{XDA}\)
```
Evidence: md5(«\angle{XBC} = \angle{XDA}») = 9133d6f9772693d2872fcdbc7c55ace9 (VERIFIED)

## 36 — latexrender εικόνα #51
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e5165dcde69ca44c04e6ab63533eb13e.png" alt="2η ΗΜΕΡΑ - Εικόνα 23"/>
```
NEW:
```
\(\angle{BXA} + \angle{DXC} = 180^{\circ}\)
```
Evidence: md5(«\angle{BXA} + \angle{DXC} = 180^{\circ}») = e5165dcde69ca44c04e6ab63533eb13e (VERIFIED)

## 38 — Σχετικός σύνδεσμος problems.aspx → blogger.com (404)
OLD:
```
https://www.blogger.com/problems.aspx?column=year&amp;order=asc
```
NEW:
```
https://www.imo-official.org/problems/
```
Evidence: curl https://www.imo-official.org/problems/ → 200 (σελίδα «Problems» του νέου site)· το blogger.com/problems.aspx → 404.

## 38 — Σχετικός σύνδεσμος έτους 1959 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1959"
```
NEW:
```
https://www.imo-official.org/editions/1959/"
```
Evidence: curl https://www.imo-official.org/editions/1959/ → 200, <title>IMO 1959 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1960 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1960"
```
NEW:
```
https://www.imo-official.org/editions/1960/"
```
Evidence: curl https://www.imo-official.org/editions/1960/ → 200, <title>IMO 1960 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1961 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1961"
```
NEW:
```
https://www.imo-official.org/editions/1961/"
```
Evidence: curl https://www.imo-official.org/editions/1961/ → 200, <title>IMO 1961 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1962 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1962"
```
NEW:
```
https://www.imo-official.org/editions/1962/"
```
Evidence: curl https://www.imo-official.org/editions/1962/ → 200, <title>IMO 1962 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1963 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1963"
```
NEW:
```
https://www.imo-official.org/editions/1963/"
```
Evidence: curl https://www.imo-official.org/editions/1963/ → 200, <title>IMO 1963 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1964 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1964"
```
NEW:
```
https://www.imo-official.org/editions/1964/"
```
Evidence: curl https://www.imo-official.org/editions/1964/ → 200, <title>IMO 1964 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1965 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1965"
```
NEW:
```
https://www.imo-official.org/editions/1965/"
```
Evidence: curl https://www.imo-official.org/editions/1965/ → 200, <title>IMO 1965 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1966 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1966"
```
NEW:
```
https://www.imo-official.org/editions/1966/"
```
Evidence: curl https://www.imo-official.org/editions/1966/ → 200, <title>IMO 1966 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1967 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1967"
```
NEW:
```
https://www.imo-official.org/editions/1967/"
```
Evidence: curl https://www.imo-official.org/editions/1967/ → 200, <title>IMO 1967 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1968 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1968"
```
NEW:
```
https://www.imo-official.org/editions/1968/"
```
Evidence: curl https://www.imo-official.org/editions/1968/ → 200, <title>IMO 1968 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1969 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1969"
```
NEW:
```
https://www.imo-official.org/editions/1969/"
```
Evidence: curl https://www.imo-official.org/editions/1969/ → 200, <title>IMO 1969 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1970 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1970"
```
NEW:
```
https://www.imo-official.org/editions/1970/"
```
Evidence: curl https://www.imo-official.org/editions/1970/ → 200, <title>IMO 1970 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1971 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1971"
```
NEW:
```
https://www.imo-official.org/editions/1971/"
```
Evidence: curl https://www.imo-official.org/editions/1971/ → 200, <title>IMO 1971 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1972 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1972"
```
NEW:
```
https://www.imo-official.org/editions/1972/"
```
Evidence: curl https://www.imo-official.org/editions/1972/ → 200, <title>IMO 1972 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1973 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1973"
```
NEW:
```
https://www.imo-official.org/editions/1973/"
```
Evidence: curl https://www.imo-official.org/editions/1973/ → 200, <title>IMO 1973 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1974 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1974"
```
NEW:
```
https://www.imo-official.org/editions/1974/"
```
Evidence: curl https://www.imo-official.org/editions/1974/ → 200, <title>IMO 1974 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1975 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1975"
```
NEW:
```
https://www.imo-official.org/editions/1975/"
```
Evidence: curl https://www.imo-official.org/editions/1975/ → 200, <title>IMO 1975 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1976 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1976"
```
NEW:
```
https://www.imo-official.org/editions/1976/"
```
Evidence: curl https://www.imo-official.org/editions/1976/ → 200, <title>IMO 1976 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1977 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1977"
```
NEW:
```
https://www.imo-official.org/editions/1977/"
```
Evidence: curl https://www.imo-official.org/editions/1977/ → 200, <title>IMO 1977 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1978 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1978"
```
NEW:
```
https://www.imo-official.org/editions/1978/"
```
Evidence: curl https://www.imo-official.org/editions/1978/ → 200, <title>IMO 1978 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1979 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1979"
```
NEW:
```
https://www.imo-official.org/editions/1979/"
```
Evidence: curl https://www.imo-official.org/editions/1979/ → 200, <title>IMO 1979 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1981 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1981"
```
NEW:
```
https://www.imo-official.org/editions/1981/"
```
Evidence: curl https://www.imo-official.org/editions/1981/ → 200, <title>IMO 1981 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1982 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1982"
```
NEW:
```
https://www.imo-official.org/editions/1982/"
```
Evidence: curl https://www.imo-official.org/editions/1982/ → 200, <title>IMO 1982 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1983 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1983"
```
NEW:
```
https://www.imo-official.org/editions/1983/"
```
Evidence: curl https://www.imo-official.org/editions/1983/ → 200, <title>IMO 1983 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1984 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1984"
```
NEW:
```
https://www.imo-official.org/editions/1984/"
```
Evidence: curl https://www.imo-official.org/editions/1984/ → 200, <title>IMO 1984 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1985 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1985"
```
NEW:
```
https://www.imo-official.org/editions/1985/"
```
Evidence: curl https://www.imo-official.org/editions/1985/ → 200, <title>IMO 1985 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1986 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1986"
```
NEW:
```
https://www.imo-official.org/editions/1986/"
```
Evidence: curl https://www.imo-official.org/editions/1986/ → 200, <title>IMO 1986 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1987 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1987"
```
NEW:
```
https://www.imo-official.org/editions/1987/"
```
Evidence: curl https://www.imo-official.org/editions/1987/ → 200, <title>IMO 1987 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1988 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1988"
```
NEW:
```
https://www.imo-official.org/editions/1988/"
```
Evidence: curl https://www.imo-official.org/editions/1988/ → 200, <title>IMO 1988 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1989 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1989"
```
NEW:
```
https://www.imo-official.org/editions/1989/"
```
Evidence: curl https://www.imo-official.org/editions/1989/ → 200, <title>IMO 1989 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1990 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1990"
```
NEW:
```
https://www.imo-official.org/editions/1990/"
```
Evidence: curl https://www.imo-official.org/editions/1990/ → 200, <title>IMO 1990 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1991 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1991"
```
NEW:
```
https://www.imo-official.org/editions/1991/"
```
Evidence: curl https://www.imo-official.org/editions/1991/ → 200, <title>IMO 1991 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1992 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1992"
```
NEW:
```
https://www.imo-official.org/editions/1992/"
```
Evidence: curl https://www.imo-official.org/editions/1992/ → 200, <title>IMO 1992 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1993 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1993"
```
NEW:
```
https://www.imo-official.org/editions/1993/"
```
Evidence: curl https://www.imo-official.org/editions/1993/ → 200, <title>IMO 1993 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1994 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1994"
```
NEW:
```
https://www.imo-official.org/editions/1994/"
```
Evidence: curl https://www.imo-official.org/editions/1994/ → 200, <title>IMO 1994 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1995 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1995"
```
NEW:
```
https://www.imo-official.org/editions/1995/"
```
Evidence: curl https://www.imo-official.org/editions/1995/ → 200, <title>IMO 1995 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1996 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1996"
```
NEW:
```
https://www.imo-official.org/editions/1996/"
```
Evidence: curl https://www.imo-official.org/editions/1996/ → 200, <title>IMO 1996 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1997 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1997"
```
NEW:
```
https://www.imo-official.org/editions/1997/"
```
Evidence: curl https://www.imo-official.org/editions/1997/ → 200, <title>IMO 1997 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1998 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1998"
```
NEW:
```
https://www.imo-official.org/editions/1998/"
```
Evidence: curl https://www.imo-official.org/editions/1998/ → 200, <title>IMO 1998 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 1999 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=1999"
```
NEW:
```
https://www.imo-official.org/editions/1999/"
```
Evidence: curl https://www.imo-official.org/editions/1999/ → 200, <title>IMO 1999 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2000 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2000"
```
NEW:
```
https://www.imo-official.org/editions/2000/"
```
Evidence: curl https://www.imo-official.org/editions/2000/ → 200, <title>IMO 2000 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2001 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2001"
```
NEW:
```
https://www.imo-official.org/editions/2001/"
```
Evidence: curl https://www.imo-official.org/editions/2001/ → 200, <title>IMO 2001 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2002 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2002"
```
NEW:
```
https://www.imo-official.org/editions/2002/"
```
Evidence: curl https://www.imo-official.org/editions/2002/ → 200, <title>IMO 2002 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2003 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2003"
```
NEW:
```
https://www.imo-official.org/editions/2003/"
```
Evidence: curl https://www.imo-official.org/editions/2003/ → 200, <title>IMO 2003 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2004 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2004"
```
NEW:
```
https://www.imo-official.org/editions/2004/"
```
Evidence: curl https://www.imo-official.org/editions/2004/ → 200, <title>IMO 2004 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2005 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2005"
```
NEW:
```
https://www.imo-official.org/editions/2005/"
```
Evidence: curl https://www.imo-official.org/editions/2005/ → 200, <title>IMO 2005 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2006 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2006"
```
NEW:
```
https://www.imo-official.org/editions/2006/"
```
Evidence: curl https://www.imo-official.org/editions/2006/ → 200, <title>IMO 2006 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2007 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2007"
```
NEW:
```
https://www.imo-official.org/editions/2007/"
```
Evidence: curl https://www.imo-official.org/editions/2007/ → 200, <title>IMO 2007 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2008 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2008"
```
NEW:
```
https://www.imo-official.org/editions/2008/"
```
Evidence: curl https://www.imo-official.org/editions/2008/ → 200, <title>IMO 2008 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2009 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2009"
```
NEW:
```
https://www.imo-official.org/editions/2009/"
```
Evidence: curl https://www.imo-official.org/editions/2009/ → 200, <title>IMO 2009 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2010 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2010"
```
NEW:
```
https://www.imo-official.org/editions/2010/"
```
Evidence: curl https://www.imo-official.org/editions/2010/ → 200, <title>IMO 2010 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2011 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2011"
```
NEW:
```
https://www.imo-official.org/editions/2011/"
```
Evidence: curl https://www.imo-official.org/editions/2011/ → 200, <title>IMO 2011 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2012 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2012"
```
NEW:
```
https://www.imo-official.org/editions/2012/"
```
Evidence: curl https://www.imo-official.org/editions/2012/ → 200, <title>IMO 2012 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2013 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2013"
```
NEW:
```
https://www.imo-official.org/editions/2013/"
```
Evidence: curl https://www.imo-official.org/editions/2013/ → 200, <title>IMO 2013 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2014 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2014"
```
NEW:
```
https://www.imo-official.org/editions/2014/"
```
Evidence: curl https://www.imo-official.org/editions/2014/ → 200, <title>IMO 2014 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2015 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2015"
```
NEW:
```
https://www.imo-official.org/editions/2015/"
```
Evidence: curl https://www.imo-official.org/editions/2015/ → 200, <title>IMO 2015 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2016 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2016"
```
NEW:
```
https://www.imo-official.org/editions/2016/"
```
Evidence: curl https://www.imo-official.org/editions/2016/ → 200, <title>IMO 2016 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2017 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2017"
```
NEW:
```
https://www.imo-official.org/editions/2017/"
```
Evidence: curl https://www.imo-official.org/editions/2017/ → 200, <title>IMO 2017 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Σχετικός σύνδεσμος έτους 2018 → blogger.com (404)
OLD:
```
https://www.blogger.com/year_country_r.aspx?year=2018"
```
NEW:
```
https://www.imo-official.org/editions/2018/"
```
Evidence: curl https://www.imo-official.org/editions/2018/ → 200, <title>IMO 2018 - International Mathematical Olympiad</title> (χωρίς «Page Not Found»).

## 38 — Shortlist 2006: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2006SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2006/IMO2006SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2006SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2007: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2007SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2007/IMO2007SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2007SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2008: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2008SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2008/IMO2008SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2008SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2009: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2009SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2009/IMO2009SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2009SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2010: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2010SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2010/IMO2010SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2010SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2011: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2011SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2011/IMO2011SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2011SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2012: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2012SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2012/IMO2012SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2012SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2013: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2013SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2013/IMO2013SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2013SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2014: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2014SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2014/IMO2014SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2014SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2015: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2015SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2015/IMO2015SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2015SL.pdf ανακατευθύνει εκεί).

## 38 — Shortlist 2016: σχετικός σύνδεσμος → blogger.com (404)
OLD:
```
https://www.blogger.com/problems/IMO2016SL.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2016/IMO2016SL.pdf
```
Evidence: curl → 200 application/pdf (το https://www.imo-official.org/problems/IMO2016SL.pdf ανακατευθύνει εκεί).

## 39 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 2"/>
```
NEW:
```
\(ABCD\)
```
Evidence: md5(«ABCD») = cb08ca4a7bb5f9683c19133a84872ca7 (VERIFIED)

## 39 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 3"/>
```
NEW:
```
\(k\)
```
Evidence: md5(«k») = 8ce4b16b22b58894aa86c421e8759df3 (VERIFIED)

## 39 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ffcfc6d7a6fdb428e11f538b0372b7d3.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 4"/>
```
NEW:
```
\(AB>CD\)
```
Evidence: md5(«AB>CD») = ffcfc6d7a6fdb428e11f538b0372b7d3 (VERIFIED)

## 39 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 5"/>
```
NEW:
```
\(AB\)
```
Evidence: md5(«AB») = b86fc6b051f63d73de262d4c34e3a0a9 (VERIFIED)

## 39 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4170acd6af571e8d0d59fdad999cc605.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 6"/>
```
NEW:
```
\(CD\)
```
Evidence: md5(«CD») = 4170acd6af571e8d0d59fdad999cc605 (VERIFIED)

## 39 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 7"/>
```
NEW:
```
\(AC\)
```
Evidence: md5(«AC») = 4144e097d2fa7a491cec2a7a4322f2bc (VERIFIED)

## 39 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/87a47565be4714701a8bc2354cbaea36.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 8"/>
```
NEW:
```
\(BD\)
```
Evidence: md5(«BD») = 87a47565be4714701a8bc2354cbaea36 (VERIFIED)

## 39 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 9"/>
```
NEW:
```
\(M\)
```
Evidence: md5(«M») = 69691c7bdcc3ce6d5d8a1361f22d04ac (VERIFIED)

## 39 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 10"/>
```
NEW:
```
\(E\) 
```
Evidence: md5(«E») = 3a3ea00cfc35332cedf6e5e9a32e94da (VERIFIED)

## 39 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 11"/>
```
NEW:
```
\(M\)
```
Evidence: md5(«M») = 69691c7bdcc3ce6d5d8a1361f22d04ac (VERIFIED)

## 39 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 12"/>
```
NEW:
```
\(AB\)
```
Evidence: md5(«AB») = b86fc6b051f63d73de262d4c34e3a0a9 (VERIFIED)

## 39 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b95c3d50fa47443166f7d356eaed8006.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 13"/>
```
NEW:
```
\(EM\)
```
Evidence: md5(«EM») = b95c3d50fa47443166f7d356eaed8006 (VERIFIED)

## 39 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/085aed3f5be3c71f9c1217deb1a28bcb.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 14"/>
```
NEW:
```
\(CED\)
```
Evidence: md5(«CED») = 085aed3f5be3c71f9c1217deb1a28bcb (VERIFIED)

## 39 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 15"/>
```
NEW:
```
\(AB\)
```
Evidence: md5(«AB») = b86fc6b051f63d73de262d4c34e3a0a9 (VERIFIED)

## 39 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 16"/>
```
NEW:
```
\(k\)
```
Evidence: md5(«k») = 8ce4b16b22b58894aa86c421e8759df3 (VERIFIED)

## 39 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7694f4a66316e53c8cdd9d9954bd611d.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 17"/>
```
NEW:
```
\(q\)
```
Evidence: md5(«q») = 7694f4a66316e53c8cdd9d9954bd611d (VERIFIED)

## 39 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/02129bb861061d1a052c592e2dc6b383.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 18"/>
```
NEW:
```
\(X\)
```
Evidence: md5(«X») = 02129bb861061d1a052c592e2dc6b383 (VERIFIED)

## 39 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 19"/>
```
NEW:
```
\(n\)
```
Evidence: md5(«n») = 7b8b965ad4bca0e41ab51de7b31363a1 (VERIFIED)

## 39 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/821c14bba64af186da305e2479c91649.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 20"/>
```
NEW:
```
\(n=1,2,\dots\)
```
Evidence: md5(«n=1,2,\dots») = 821c14bba64af186da305e2479c91649 (VERIFIED)

## 39 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e6079690b5af76fb6e535a78cfab1185.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 21"/>
```
NEW:
```
\(q^{n}\)
```
Evidence: md5(«q^{n}») = e6079690b5af76fb6e535a78cfab1185 (VERIFIED)

## 39 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/02129bb861061d1a052c592e2dc6b383.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 22"/>
```
NEW:
```
\(X\)
```
Evidence: md5(«X») = 02129bb861061d1a052c592e2dc6b383 (VERIFIED)

## 39 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7694f4a66316e53c8cdd9d9954bd611d.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 23"/>
```
NEW:
```
\(q\)
```
Evidence: md5(«q») = 7694f4a66316e53c8cdd9d9954bd611d (VERIFIED)

## 39 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2d05e1f15387f87456155cd96cc06235.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 24"/>
```
NEW:
```
\((a,b)\)
```
Evidence: md5(«(a,b)») = 2d05e1f15387f87456155cd96cc06235 (VERIFIED)

## 39 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0cc175b9c0f1b6a831c399e269772661.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 25"/>
```
NEW:
```
\(a\)
```
Evidence: md5(«a») = 0cc175b9c0f1b6a831c399e269772661 (VERIFIED)

## 39 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/92eb5ffee6ae2fec3ad71c777531578f.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 26"/>
```
NEW:
```
\(b\)
```
Evidence: md5(«b») = 92eb5ffee6ae2fec3ad71c777531578f (VERIFIED)

## 39 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/83878c91171338902e0fe0fb97a8c47a.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 27"/>
```
NEW:
```
\(p\)
```
Evidence: md5(«p») = 83878c91171338902e0fe0fb97a8c47a (VERIFIED)

## 39 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7694f4a66316e53c8cdd9d9954bd611d.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 28"/>
```
NEW:
```
\(q\)
```
Evidence: md5(«q») = 7694f4a66316e53c8cdd9d9954bd611d (VERIFIED)

## 39 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5b8bbe9603f8419404862ef35b18aebf.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 29"/>
```
NEW:
```
\(3p^{q-1}+1\)
```
Evidence: md5(«3p^{q-1}+1») = 5b8bbe9603f8419404862ef35b18aebf (VERIFIED)

## 39 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2df976573739e094d30c8f927ca6cc27.png" alt="35th Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ - Εικόνα 30"/>
```
NEW:
```
\(11^p+17^p\)
```
Evidence: md5(«11^p+17^p») = 2df976573739e094d30c8f927ca6cc27 (VERIFIED)

## 40 — Αγγλικά: «emphasizes on»
OLD:
```
which emphasizes on problem thinking
```
NEW:
```
which emphasizes problem thinking
```
Evidence: Το ρήμα emphasize είναι μεταβατικό (emphasize something)· «emphasis on».

## 42 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9dd4e461268c8034f5c8564e155c67a6.png" alt="Θέματα μικρών&nbsp;"/>
```
NEW:
```
\(x\)
```
Evidence: md5(«x») = 9dd4e461268c8034f5c8564e155c67a6 (VERIFIED)

## 42 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/aa6771e793e9925db0b1b290e3b15974.png" alt="Θέματα μικρών&nbsp; - Εικόνα 2"/>
```
NEW:
```
\(x+\sqrt{3}\)
```
Evidence: md5(«x+\sqrt{3}») = aa6771e793e9925db0b1b290e3b15974 (VERIFIED)

## 42 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69d5ca641ebc7ccd8716f5780211c1cc.png" alt="Θέματα μικρών&nbsp; - Εικόνα 3"/>
```
NEW:
```
\(x^2+\sqrt{3}\)
```
Evidence: md5(«x^2+\sqrt{3}») = 69d5ca641ebc7ccd8716f5780211c1cc (VERIFIED)

## 42 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/415290769594460e2e485922904f345d.png" alt="Θέματα μικρών&nbsp; - Εικόνα 4"/>
```
NEW:
```
\(y\)
```
Evidence: md5(«y») = 415290769594460e2e485922904f345d (VERIFIED)

## 42 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e297c711f8e22c6db757981a47c9c25e.png" alt="Θέματα μικρών&nbsp; - Εικόνα 5"/>
```
NEW:
```
\(y+\sqrt{3}\)
```
Evidence: md5(«y+\sqrt{3}») = e297c711f8e22c6db757981a47c9c25e (VERIFIED)

## 42 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7cb2753b6dd165cc3ff29d7c950d83b4.png" alt="Θέματα μικρών&nbsp; - Εικόνα 6"/>
```
NEW:
```
\(y^3+\sqrt{3}\)
```
Evidence: md5(«y^3+\sqrt{3}») = 7cb2753b6dd165cc3ff29d7c950d83b4 (VERIFIED)

## 42 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9f154b5b91f9e2b05c3610e44b0078c0.png" alt="Θέματα μικρών&nbsp; - Εικόνα 8"/>
```
NEW:
```
\({\rm{AB}}\Gamma\Delta\)
```
Evidence: md5(«{\rm{AB}}\Gamma\Delta») = 9f154b5b91f9e2b05c3610e44b0078c0 (VERIFIED)

## 42 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b974bc1695830a49e995b2611453a408.png" alt="Θέματα μικρών&nbsp; - Εικόνα 9"/>
```
NEW:
```
\(8\,cm\)
```
Evidence: md5(«8\,cm») = b974bc1695830a49e995b2611453a408 (VERIFIED)

## 42 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ea5d2f1c4608232e07d3aa3d998e5135.png" alt="Θέματα μικρών&nbsp; - Εικόνα 10"/>
```
NEW:
```
\(64\)
```
Evidence: md5(«64») = ea5d2f1c4608232e07d3aa3d998e5135 (VERIFIED)

## 42 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1c93a2b1fd7b50f1d482a50fe21d1cb4.png" alt="Θέματα μικρών&nbsp; - Εικόνα 11"/>
```
NEW:
```
\(1\,cm\)
```
Evidence: md5(«1\,cm») = 1c93a2b1fd7b50f1d482a50fe21d1cb4 (VERIFIED)

## 42 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f14e45fceea167a5a36dedd4bea2543.png" alt="Θέματα μικρών&nbsp; - Εικόνα 12"/>
```
NEW:
```
\(7\)
```
Evidence: md5(«7») = 8f14e45fceea167a5a36dedd4bea2543 (VERIFIED)

## 42 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/72b32a1f754ba1c09b3695e0cb6cde7f.png" alt="Θέματα μικρών&nbsp; - Εικόνα 13"/>
```
NEW:
```
\(57\)
```
Evidence: md5(«57») = 72b32a1f754ba1c09b3695e0cb6cde7f (VERIFIED)

## 42 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Θέματα μικρών&nbsp; - Εικόνα 14"/>
```
NEW:
```
\(k\)
```
Evidence: md5(«k») = 8ce4b16b22b58894aa86c421e8759df3 (VERIFIED)

## 42 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8f14e45fceea167a5a36dedd4bea2543.png" alt="Θέματα μικρών&nbsp; - Εικόνα 15"/>
```
NEW:
```
\(7\)
```
Evidence: md5(«7») = 8f14e45fceea167a5a36dedd4bea2543 (VERIFIED)

## 42 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7e06280e00b26eeb90dc048568658658.png" alt="Θέματα μικρών&nbsp; - Εικόνα 16"/>
```
NEW:
```
\(k\,cm^2\)
```
Evidence: md5(«k\,cm^2») = 7e06280e00b26eeb90dc048568658658 (VERIFIED)

## 42 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9f154b5b91f9e2b05c3610e44b0078c0.png" alt="Θέματα μικρών&nbsp; - Εικόνα 17"/>
```
NEW:
```
\({\rm{AB}}\Gamma\Delta\)
```
Evidence: md5(«{\rm{AB}}\Gamma\Delta») = 9f154b5b91f9e2b05c3610e44b0078c0 (VERIFIED)

## 42 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9f154b5b91f9e2b05c3610e44b0078c0.png" alt="Θέματα μικρών&nbsp; - Εικόνα 18"/>
```
NEW:
```
\({\rm{AB}}\Gamma\Delta\)
```
Evidence: md5(«{\rm{AB}}\Gamma\Delta») = 9f154b5b91f9e2b05c3610e44b0078c0 (VERIFIED)

## 42 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Θέματα μικρών&nbsp; - Εικόνα 19"/>
```
NEW:
```
\(k\)
```
Evidence: md5(«k») = 8ce4b16b22b58894aa86c421e8759df3 (VERIFIED)

## 42 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b345e1dc09f20fdefdea469f09167892.png" alt="Θέματα μικρών&nbsp; - Εικόνα 20"/>
```
NEW:
```
\(a,b\)
```
Evidence: md5(«a,b») = b345e1dc09f20fdefdea469f09167892 (VERIFIED)

## 42 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a5f3c6a11b03839d46af9fb43c97c188.png" alt="Θέματα μικρών&nbsp; - Εικόνα 21"/>
```
NEW:
```
\(K\)
```
Evidence: md5(«K») = a5f3c6a11b03839d46af9fb43c97c188 (VERIFIED)

## 42 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/67107726bab3710b5ccd83f34a35744c.png" alt="Θέματα μικρών&nbsp; - Εικόνα 22"/>
```
NEW:
```
\[K=\dfrac{(a+b)^2+4a}{ab}\,,\]
```
Evidence: Ανάγνωση εικόνας 67107726bab3710b5ccd83f34a35744c (READ): K=\dfrac{(a+b)^2+4a}{ab}\,,

## 42 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/92eb5ffee6ae2fec3ad71c777531578f.png" alt="Θέματα μικρών&nbsp; - Εικόνα 23"/>
```
NEW:
```
\(b\)
```
Evidence: md5(«b») = 92eb5ffee6ae2fec3ad71c777531578f (VERIFIED)

## 42 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0cc175b9c0f1b6a831c399e269772661.png" alt="Θέματα μικρών&nbsp; - Εικόνα 24"/>
```
NEW:
```
\(a\)
```
Evidence: md5(«a») = 0cc175b9c0f1b6a831c399e269772661 (VERIFIED)

## 42 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/13f8cd286234064637a5594b00d14dc9.png" alt="Θέματα μικρών&nbsp; - Εικόνα 25"/>
```
NEW:
```
\({\rm{AB}}\Gamma\)
```
Evidence: md5(«{\rm{AB}}\Gamma») = 13f8cd286234064637a5594b00d14dc9 (VERIFIED)

## 42 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/218d3a2595bf500bfbc4b1f4f265984b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 26"/>
```
NEW:
```
\({\rm{AB}}\lt {\rm{A}}\Gamma\lt {\rm{B}}\Gamma\)
```
Evidence: md5(«{\rm{AB}}<{\rm{A}}\Gamma<{\rm{B}}\Gamma») = 218d3a2595bf500bfbc4b1f4f265984b (VERIFIED)

## 42 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4a8a08f09d37b73795649038408b5f33.png" alt="Θέματα μικρών&nbsp; - Εικόνα 27"/>
```
NEW:
```
\(c\)
```
Evidence: md5(«c») = 4a8a08f09d37b73795649038408b5f33 (VERIFIED)

## 42 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2903465f29295ea311243b6eb52fc28f.png" alt="Θέματα μικρών&nbsp; - Εικόνα 28"/>
```
NEW:
```
\(\rm{O}\)
```
Evidence: md5(«\rm{O}») = 2903465f29295ea311243b6eb52fc28f (VERIFIED)

## 42 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1e1d3d40573127e9ee0480caf1283d6.png" alt="Θέματα μικρών&nbsp; - Εικόνα 29"/>
```
NEW:
```
\(R\)
```
Evidence: md5(«R») = e1e1d3d40573127e9ee0480caf1283d6 (VERIFIED)

## 42 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/967878d1da852d4b07a961e3168b0fff.png" alt="Θέματα μικρών&nbsp; - Εικόνα 30"/>
```
NEW:
```
\(\Delta\)
```
Evidence: md5(«\Delta») = 967878d1da852d4b07a961e3168b0fff (VERIFIED)

## 42 — latexrender εικόνα #30
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1a55e39b609bbd7f396b261e6ab22931.png" alt="Θέματα μικρών&nbsp; - Εικόνα 31"/>
```
NEW:
```
\(\rm{A}\)
```
Evidence: md5(«\rm{A}») = 1a55e39b609bbd7f396b261e6ab22931 (VERIFIED)

## 42 — latexrender εικόνα #31
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/576f1dacd615219d9f8bea06b26d5fdc.png" alt="Θέματα μικρών&nbsp; - Εικόνα 32"/>
```
NEW:
```
\(c_1\)
```
Evidence: md5(«c_1») = 576f1dacd615219d9f8bea06b26d5fdc (VERIFIED)

## 42 — latexrender εικόνα #32
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/10f1b71718832f175b99ccdfedaab562.png" alt="Θέματα μικρών&nbsp; - Εικόνα 33"/>
```
NEW:
```
\(\rm{K}\)
```
Evidence: md5(«\rm{K}») = 10f1b71718832f175b99ccdfedaab562 (VERIFIED)

## 42 — latexrender εικόνα #33
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a0cfc5f14dd72c964b9169dc5caf5f61.png" alt="Θέματα μικρών&nbsp; - Εικόνα 34"/>
```
NEW:
```
\({\rm{B}}\Delta\)
```
Evidence: md5(«{\rm{B}}\Delta») = a0cfc5f14dd72c964b9169dc5caf5f61 (VERIFIED)

## 42 — latexrender εικόνα #34
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fd423aea0b98068c1565622d10a91fef.png" alt="Θέματα μικρών&nbsp; - Εικόνα 35"/>
```
NEW:
```
\(\rm{B}\)
```
Evidence: md5(«\rm{B}») = fd423aea0b98068c1565622d10a91fef (VERIFIED)

## 42 — latexrender εικόνα #35
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/07710b5c43702a8bb7b9104eacc6ba71.png" alt="Θέματα μικρών&nbsp; - Εικόνα 36"/>
```
NEW:
```
\(\Gamma\)
```
Evidence: md5(«\Gamma») = 07710b5c43702a8bb7b9104eacc6ba71 (VERIFIED)

## 42 — latexrender εικόνα #36
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/576f1dacd615219d9f8bea06b26d5fdc.png" alt="Θέματα μικρών&nbsp; - Εικόνα 37"/>
```
NEW:
```
\(c_1\)
```
Evidence: md5(«c_1») = 576f1dacd615219d9f8bea06b26d5fdc (VERIFIED)

## 42 — latexrender εικόνα #37
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bc5573983f61eb9bee1ca17cbbc95435.png" alt="Θέματα μικρών&nbsp; - Εικόνα 38"/>
```
NEW:
```
\({\rm{A}}\Gamma\) 
```
Evidence: md5(«{\rm{A}}\Gamma») = bc5573983f61eb9bee1ca17cbbc95435 (VERIFIED)

## 42 — latexrender εικόνα #38
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/659a217672af02bd5fc869a1c0d69bd5.png" alt="Θέματα μικρών&nbsp; - Εικόνα 39"/>
```
NEW:
```
\(\rm{E}\)
```
Evidence: md5(«\rm{E}») = 659a217672af02bd5fc869a1c0d69bd5 (VERIFIED)

## 42 — latexrender εικόνα #39
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8749f7c27ba99b32dccf6bfc9f18232f.png" alt="Θέματα μικρών&nbsp; - Εικόνα 40"/>
```
NEW:
```
\(\rm{BKE}\)
```
Evidence: md5(«\rm{BKE}») = 8749f7c27ba99b32dccf6bfc9f18232f (VERIFIED)

## 42 — latexrender εικόνα #40
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/71f0427a673c14326195285a092cc63a.png" alt="Θέματα μικρών&nbsp; - Εικόνα 41"/>
```
NEW:
```
\(c_2\)
```
Evidence: md5(«c_2») = 71f0427a673c14326195285a092cc63a (VERIFIED)

## 42 — latexrender εικόνα #41
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4a8a08f09d37b73795649038408b5f33.png" alt="Θέματα μικρών&nbsp; - Εικόνα 42"/>
```
NEW:
```
\(c\)
```
Evidence: md5(«c») = 4a8a08f09d37b73795649038408b5f33 (VERIFIED)

## 42 — latexrender εικόνα #42
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/13f8cd286234064637a5594b00d14dc9.png" alt="Θέματα μικρών&nbsp; - Εικόνα 43"/>
```
NEW:
```
\({\rm{AB}}\Gamma\)
```
Evidence: md5(«{\rm{AB}}\Gamma») = 13f8cd286234064637a5594b00d14dc9 (VERIFIED)

## 42 — latexrender εικόνα #43
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3bff156e8b985bf02282e5b086f30b43.png" alt="Θέματα μικρών&nbsp; - Εικόνα 44"/>
```
NEW:
```
\((x_n),\; n\in\mathbb{N}^{*}\,,\)
```
Evidence: md5(«(x_n),\; n\in\mathbb{N}^{*}\,,») = 3bff156e8b985bf02282e5b086f30b43 (VERIFIED)

## 42 — latexrender εικόνα #44
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d282ce9e685080c17336b3263dab2ad.png" alt="Θέματα μικρών&nbsp; - Εικόνα 45"/>
```
NEW:
```
 \(x_{n+1}=3\,x_n^3+x_n\,,\) 
```
Evidence: Ανάγνωση εικόνας 8d282ce9e685080c17336b3263dab2ad (READ): x_{n+1}=3\,x_n^3+x_n\,,

## 42 — latexrender εικόνα #45
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb663284d85e040913198489a3197675.png" alt="Θέματα μικρών&nbsp; - Εικόνα 46"/>
```
NEW:
```
\(x_1=\dfrac{a}{b}\)
```
Evidence: md5(«x_1=\dfrac{a}{b}») = cb663284d85e040913198489a3197675 (VERIFIED)

## 42 — latexrender εικόνα #46
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b345e1dc09f20fdefdea469f09167892.png" alt="Θέματα μικρών&nbsp; - Εικόνα 47"/>
```
NEW:
```
\(a,b\)
```
Evidence: md5(«a,b») = b345e1dc09f20fdefdea469f09167892 (VERIFIED)

## 42 — latexrender εικόνα #47
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eccbc87e4b5ce2fe28308fd9f2a7baf3.png" alt="Θέματα μικρών&nbsp; - Εικόνα 48"/>
```
NEW:
```
\(3\)
```
Evidence: md5(«3») = eccbc87e4b5ce2fe28308fd9f2a7baf3 (VERIFIED)

## 42 — latexrender εικόνα #48
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/92eb5ffee6ae2fec3ad71c777531578f.png" alt="Θέματα μικρών&nbsp; - Εικόνα 49"/>
```
NEW:
```
\(b\)
```
Evidence: md5(«b») = 92eb5ffee6ae2fec3ad71c777531578f (VERIFIED)

## 42 — latexrender εικόνα #49
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f8f57715090da2632453988d9a1501b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 50"/>
```
NEW:
```
\(m\)
```
Evidence: md5(«m») = 6f8f57715090da2632453988d9a1501b (VERIFIED)

## 42 — latexrender εικόνα #50
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a478be0a3487efa896d71540d271d49.png" alt="Θέματα μικρών&nbsp; - Εικόνα 51"/>
```
NEW:
```
\(x_m\)
```
Evidence: md5(«x_m») = 3a478be0a3487efa896d71540d271d49 (VERIFIED)

## 42 — latexrender εικόνα #51
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/aa687da0086c1ea060a8838e24611319.png" alt="Θέματα μικρών&nbsp; - Εικόνα 52"/>
```
NEW:
```
\(x_1\)
```
Evidence: md5(«x_1») = aa687da0086c1ea060a8838e24611319 (VERIFIED)

## 42 — latexrender εικόνα #52
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/13f8cd286234064637a5594b00d14dc9.png" alt="Θέματα μικρών&nbsp; - Εικόνα 53"/>
```
NEW:
```
\({\rm{AB}}\Gamma\)
```
Evidence: md5(«{\rm{AB}}\Gamma») = 13f8cd286234064637a5594b00d14dc9 (VERIFIED)

## 42 — latexrender εικόνα #53
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/218d3a2595bf500bfbc4b1f4f265984b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 54"/>
```
NEW:
```
\({\rm{AB}}\lt {\rm{A}}\Gamma\lt {\rm{B}}\Gamma\)
```
Evidence: md5(«{\rm{AB}}<{\rm{A}}\Gamma<{\rm{B}}\Gamma») = 218d3a2595bf500bfbc4b1f4f265984b (VERIFIED)

## 42 — latexrender εικόνα #54
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4a8a08f09d37b73795649038408b5f33.png" alt="Θέματα μικρών&nbsp; - Εικόνα 55"/>
```
NEW:
```
\(c\)
```
Evidence: md5(«c») = 4a8a08f09d37b73795649038408b5f33 (VERIFIED)

## 42 — latexrender εικόνα #55
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2903465f29295ea311243b6eb52fc28f.png" alt="Θέματα μικρών&nbsp; - Εικόνα 56"/>
```
NEW:
```
\(\rm{O}\)
```
Evidence: md5(«\rm{O}») = 2903465f29295ea311243b6eb52fc28f (VERIFIED)

## 42 — latexrender εικόνα #56
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1e1d3d40573127e9ee0480caf1283d6.png" alt="Θέματα μικρών&nbsp; - Εικόνα 57"/>
```
NEW:
```
\(R\)
```
Evidence: md5(«R») = e1e1d3d40573127e9ee0480caf1283d6 (VERIFIED)

## 42 — latexrender εικόνα #57
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bc5573983f61eb9bee1ca17cbbc95435.png" alt="Θέματα μικρών&nbsp; - Εικόνα 58"/>
```
NEW:
```
\({\rm{A}}\Gamma\)
```
Evidence: md5(«{\rm{A}}\Gamma») = bc5573983f61eb9bee1ca17cbbc95435 (VERIFIED)

## 42 — latexrender εικόνα #58
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f4ef9d46c0454b1f824055bf694f4b4c.png" alt="Θέματα μικρών&nbsp; - Εικόνα 59"/>
```
NEW:
```
\({\rm{AB}}\) 
```
Evidence: md5(«{\rm{AB}}») = f4ef9d46c0454b1f824055bf694f4b4c (VERIFIED)

## 42 — latexrender εικόνα #59
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/967878d1da852d4b07a961e3168b0fff.png" alt="Θέματα μικρών&nbsp; - Εικόνα 60"/>
```
NEW:
```
\(\Delta\)
```
Evidence: md5(«\Delta») = 967878d1da852d4b07a961e3168b0fff (VERIFIED)

## 42 — latexrender εικόνα #60
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/659a217672af02bd5fc869a1c0d69bd5.png" alt="Θέματα μικρών&nbsp; - Εικόνα 61"/>
```
NEW:
```
\(\rm{E}\)
```
Evidence: md5(«\rm{E}») = 659a217672af02bd5fc869a1c0d69bd5 (VERIFIED)

## 42 — latexrender εικόνα #61
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/10f1b71718832f175b99ccdfedaab562.png" alt="Θέματα μικρών&nbsp; - Εικόνα 62"/>
```
NEW:
```
\(\rm{K}\)
```
Evidence: md5(«\rm{K}») = 10f1b71718832f175b99ccdfedaab562 (VERIFIED)

## 42 — latexrender εικόνα #62
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/549fd9a944554b389f966c800116aa0c.png" alt="Θέματα μικρών&nbsp; - Εικόνα 63"/>
```
NEW:
```
\({\rm{B}}\Delta,\;\Gamma{\rm{E}}\)
```
Evidence: Ανάγνωση εικόνας 549fd9a944554b389f966c800116aa0c (READ): {\rm{B}}\Delta,\;\Gamma{\rm{E}}

## 42 — latexrender εικόνα #63
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1b27b2b059eee80d7f79b0f3228a63a7.png" alt="Θέματα μικρών&nbsp; - Εικόνα 64"/>
```
NEW:
```
\(\rm{N}\)
```
Evidence: md5(«\rm{N}») = 1b27b2b059eee80d7f79b0f3228a63a7 (VERIFIED)

## 42 — latexrender εικόνα #64
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9cdeb5978083758ace4221d9ee354c1b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 65"/>
```
NEW:
```
\({\rm{BKE}}\)
```
Evidence: md5(«{\rm{BKE}}») = 9cdeb5978083758ace4221d9ee354c1b (VERIFIED)

## 42 — latexrender εικόνα #65
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/576f1dacd615219d9f8bea06b26d5fdc.png" alt="Θέματα μικρών&nbsp; - Εικόνα 66"/>
```
NEW:
```
\(c_1\)
```
Evidence: md5(«c_1») = 576f1dacd615219d9f8bea06b26d5fdc (VERIFIED)

## 42 — latexrender εικόνα #66
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/852599a65841503d3d24c7266af051c4.png" alt="Θέματα μικρών&nbsp; - Εικόνα 67"/>
```
NEW:
```
\(\Gamma{\rm{K}}\Delta\)
```
Evidence: md5(«\Gamma{\rm{K}}\Delta») = 852599a65841503d3d24c7266af051c4 (VERIFIED)

## 42 — latexrender εικόνα #67
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/71f0427a673c14326195285a092cc63a.png" alt="Θέματα μικρών&nbsp; - Εικόνα 68"/>
```
NEW:
```
\(c_2\)
```
Evidence: md5(«c_2») = 71f0427a673c14326195285a092cc63a (VERIFIED)

## 42 — latexrender εικόνα #68
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/db49873afafa9f826e6a6950fd8c83a2.png" alt="Θέματα μικρών&nbsp; - Εικόνα 69"/>
```
NEW:
```
\({\rm{A}}\)
```
Evidence: md5(«{\rm{A}}») = db49873afafa9f826e6a6950fd8c83a2 (VERIFIED)

## 42 — latexrender εικόνα #69
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/730293164cac941398d46757f56eff07.png" alt="Θέματα μικρών&nbsp; - Εικόνα 70"/>
```
NEW:
```
\({\rm{K}}\)
```
Evidence: md5(«{\rm{K}}») = 730293164cac941398d46757f56eff07 (VERIFIED)

## 42 — latexrender εικόνα #70
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5e4b3b8b9dbaaac250e0efc5deae467b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 71"/>
```
NEW:
```
\({\rm{N}}\)
```
Evidence: md5(«{\rm{N}}») = 5e4b3b8b9dbaaac250e0efc5deae467b (VERIFIED)

## 42 — latexrender εικόνα #71
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/730293164cac941398d46757f56eff07.png" alt="Θέματα μικρών&nbsp; - Εικόνα 72"/>
```
NEW:
```
\({\rm{K}}\)
```
Evidence: md5(«{\rm{K}}») = 730293164cac941398d46757f56eff07 (VERIFIED)

## 42 — latexrender εικόνα #72
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/13f8cd286234064637a5594b00d14dc9.png" alt="Θέματα μικρών&nbsp; - Εικόνα 73"/>
```
NEW:
```
\({\rm{AB}}\Gamma\)
```
Evidence: md5(«{\rm{AB}}\Gamma») = 13f8cd286234064637a5594b00d14dc9 (VERIFIED)

## 42 — latexrender εικόνα #73
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/db49873afafa9f826e6a6950fd8c83a2.png" alt="Θέματα μικρών&nbsp; - Εικόνα 74"/>
```
NEW:
```
\({\rm{A}}\)
```
Evidence: md5(«{\rm{A}}») = db49873afafa9f826e6a6950fd8c83a2 (VERIFIED)

## 42 — latexrender εικόνα #74
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/563fd7c79ab36a0d89f73df2a700bda1.png" alt="Θέματα μικρών&nbsp; - Εικόνα 75"/>
```
NEW:
```
\(n,\,m\)
```
Evidence: md5(«n,\,m») = 563fd7c79ab36a0d89f73df2a700bda1 (VERIFIED)

## 42 — latexrender εικόνα #75
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae390809ea53e689da14225a49b05429.png" alt="Θέματα μικρών&nbsp; - Εικόνα 76"/>
```
NEW:
```
\(n\lt m\)
```
Evidence: md5(«n<m») = ae390809ea53e689da14225a49b05429 (VERIFIED)

## 42 — latexrender εικόνα #76
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e055050b94da57668b9f84335875c222.png" alt="Θέματα μικρών&nbsp; - Εικόνα 77"/>
```
NEW:
```
\(a_1,\,a_2,\ldots, a_m\)
```
Evidence: md5(«a_1,\,a_2,\ldots, a_m») = e055050b94da57668b9f84335875c222 (VERIFIED)

## 42 — latexrender εικόνα #77
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Θέματα μικρών&nbsp; - Εικόνα 78"/>
```
NEW:
```
\(P\)
```
Evidence: md5(«P») = 44c29edb103a2872f519ad0c9a0fdaaa (VERIFIED)

## 42 — latexrender εικόνα #78
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Θέματα μικρών&nbsp; - Εικόνα 79"/>
```
NEW:
```
\(n\)
```
Evidence: md5(«n») = 7b8b965ad4bca0e41ab51de7b31363a1 (VERIFIED)

## 42 — latexrender εικόνα #79
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bc9b2fb0c901747d3e356368e43596a3.png" alt="Θέματα μικρών&nbsp; - Εικόνα 80"/>
```
NEW:
```
 \(\Big|P(a_i)-P(a_j)\Big|=|a_i-a_j|\) 
```
Evidence: Ανάγνωση εικόνας bc9b2fb0c901747d3e356368e43596a3 (READ): \Big|P(a_i)-P(a_j)\Big|=|a_i-a_j|

## 42 — latexrender εικόνα #80
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ee813f0ede8664a8049b1b6720f03b60.png" alt="Θέματα μικρών&nbsp; - Εικόνα 81"/>
```
NEW:
```
\(i,j\)
```
Evidence: md5(«i,j») = ee813f0ede8664a8049b1b6720f03b60 (VERIFIED)

## 42 — latexrender εικόνα #81
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7f58991fd3785a98f16f4b1fe3e2d14b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 82"/>
```
NEW:
```
\(1\leqslant i\lt j\leqslant m\)
```
Evidence: Ανάγνωση εικόνας 7f58991fd3785a98f16f4b1fe3e2d14b (READ): 1\leqslant i<j\leqslant m

## 42 — latexrender εικόνα #82
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d3571bb61ea240bf079c16692febed25.png" alt="Θέματα μικρών&nbsp; - Εικόνα 83"/>
```
NEW:
```
\(m,\,n\geqslant2\)
```
Evidence: md5(«m,\,n\geqslant2») = d3571bb61ea240bf079c16692febed25 (VERIFIED)

## 42 — latexrender εικόνα #83
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae390809ea53e689da14225a49b05429.png" alt="Θέματα μικρών&nbsp; - Εικόνα 84"/>
```
NEW:
```
\(n\lt m\)
```
Evidence: md5(«n<m») = ae390809ea53e689da14225a49b05429 (VERIFIED)

## 42 — latexrender εικόνα #84
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f09564c9ca56850d4cd6b3319e541aee.png" alt="Θέματα μικρών&nbsp; - Εικόνα 85"/>
```
NEW:
```
\(Q\)
```
Evidence: md5(«Q») = f09564c9ca56850d4cd6b3319e541aee (VERIFIED)

## 42 — latexrender εικόνα #85
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Θέματα μικρών&nbsp; - Εικόνα 86"/>
```
NEW:
```
\(n\)
```
Evidence: md5(«n») = 7b8b965ad4bca0e41ab51de7b31363a1 (VERIFIED)

## 42 — latexrender εικόνα #86
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e055050b94da57668b9f84335875c222.png" alt="Θέματα μικρών&nbsp; - Εικόνα 87"/>
```
NEW:
```
\(a_1,\,a_2,\ldots, a_m\)
```
Evidence: md5(«a_1,\,a_2,\ldots, a_m») = e055050b94da57668b9f84335875c222 (VERIFIED)

## 42 — latexrender εικόνα #87
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/02dc740435127b63a531d1d203163f81.png" alt="Θέματα μικρών&nbsp; - Εικόνα 88"/>
```
NEW:
```
 \(\Big|Q(a_i)-Q(a_j)\Big|\lt |a_i-a_j|\) 
```
Evidence: Ανάγνωση εικόνας 02dc740435127b63a531d1d203163f81 (READ): \Big|Q(a_i)-Q(a_j)\Big|<|a_i-a_j|

## 42 — latexrender εικόνα #88
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ee813f0ede8664a8049b1b6720f03b60.png" alt="Θέματα μικρών&nbsp; - Εικόνα 89"/>
```
NEW:
```
\(i,j\)
```
Evidence: md5(«i,j») = ee813f0ede8664a8049b1b6720f03b60 (VERIFIED)

## 42 — latexrender εικόνα #89
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7f58991fd3785a98f16f4b1fe3e2d14b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 90"/>
```
NEW:
```
\(1\leqslant i\lt j\leqslant m\)
```
Evidence: Ανάγνωση εικόνας 7f58991fd3785a98f16f4b1fe3e2d14b (READ): 1\leqslant i<j\leqslant m

## 42 — latexrender εικόνα #90
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Θέματα μικρών&nbsp; - Εικόνα 91"/>
```
NEW:
```
\(n\)
```
Evidence: md5(«n») = 7b8b965ad4bca0e41ab51de7b31363a1 (VERIFIED)

## 42 — latexrender εικόνα #91
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b1a0d8dc4e76788c3671ba0de45debcc.png" alt="Θέματα μικρών&nbsp; - Εικόνα 92"/>
```
NEW:
```
\(n\geqslant4\)
```
Evidence: md5(«n\geqslant4») = b1a0d8dc4e76788c3671ba0de45debcc (VERIFIED)

## 42 — latexrender εικόνα #92
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cf75c3c91ec32827667d489fab242297.png" alt="Θέματα μικρών&nbsp; - Εικόνα 93"/>
```
NEW:
```
\(A(n)\)
```
Evidence: md5(«A(n)») = cf75c3c91ec32827667d489fab242297 (VERIFIED)

## 42 — latexrender εικόνα #93
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c4ca4238a0b923820dcc509a6f75849b.png" alt="Θέματα μικρών&nbsp; - Εικόνα 94"/>
```
NEW:
```
\(1\)
```
Evidence: md5(«1») = c4ca4238a0b923820dcc509a6f75849b (VERIFIED)

## 42 — latexrender εικόνα #94
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0060e3ca046e52a4cf34fef37c5ec840.png" alt="Θέματα μικρών&nbsp; - Εικόνα 95"/>
```
NEW:
```
\[A(n)\leqslant\dfrac{n^2-3n}{4}\,,\]
```
Evidence: Ανάγνωση εικόνας 0060e3ca046e52a4cf34fef37c5ec840 (READ): A(n)\leqslant\dfrac{n^2-3n}{4}\,,

## 42 — latexrender εικόνα #95
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b1a0d8dc4e76788c3671ba0de45debcc.png" alt="Θέματα μικρών&nbsp; - Εικόνα 96"/>
```
NEW:
```
\(n\geqslant4\)
```
Evidence: md5(«n\geqslant4») = b1a0d8dc4e76788c3671ba0de45debcc (VERIFIED)

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=award&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=name&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=p1&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=p2&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=p3&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=p4&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=p5&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=p6&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=rank&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=rrank&amp;order=desc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (team_r.aspx)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2017&amp;column=total&amp;order=asc&amp;gender=hide
```
NEW:
```
https://www.imo-official.org/results/team/year/2017/country/HEL/
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· το νέο (200) περιέχει τους 6 Έλληνες με βαθμούς ίδιους με τον πίνακα (π.χ. «Vasileios Georgiadis [7, 7, 0, 7, 7, 0] 28 14 gold»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=25794" shape
```
NEW:
```
https://www.imo-official.org/results/contestant/25794/" shape
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/25794/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=25794" style
```
NEW:
```
https://www.imo-official.org/results/contestant/25794/" style
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/25794/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=26938" shape
```
NEW:
```
https://www.imo-official.org/results/contestant/26938/" shape
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/26938/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=26938" style
```
NEW:
```
https://www.imo-official.org/results/contestant/26938/" style
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/26938/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=26952" shape
```
NEW:
```
https://www.imo-official.org/results/contestant/26952/" shape
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/26952/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=26952" style
```
NEW:
```
https://www.imo-official.org/results/contestant/26952/" style
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/26952/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=27439" shape
```
NEW:
```
https://www.imo-official.org/results/contestant/27439/" shape
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/27439/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=27439" style
```
NEW:
```
https://www.imo-official.org/results/contestant/27439/" style
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/27439/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=27440" shape
```
NEW:
```
https://www.imo-official.org/results/contestant/27440/" shape
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/27440/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=27440" style
```
NEW:
```
https://www.imo-official.org/results/contestant/27440/" style
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/27440/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=27441" shape
```
NEW:
```
https://www.imo-official.org/results/contestant/27441/" shape
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/27441/» (curl 200, «IMO Contestant Results»).

## 44 — imo-official soft-404 (participant_r.aspx)
OLD:
```
https://www.imo-official.org/participant_r.aspx?id=27441" style
```
NEW:
```
https://www.imo-official.org/results/contestant/27441/" style
```
Evidence: Το παλιό URL επιστρέφει «Page Not Found»· η σελίδα ομάδας HEL 2017 συνδέει στο «/results/contestant/27441/» (curl 200, «IMO Contestant Results»).

## 48 — Λατινικό K στο «Κάντε»
OLD:
```
Kάντε κλικ
```
NEW:
```
Κάντε κλικ
```
Evidence: Το πρώτο γράμμα είναι λατινικό K (U+004B).

## LX 36
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 07710b5c43702a8bb7b9104eacc6ba71 | \Gamma | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- b86fc6b051f63d73de262d4c34e3a0a9 | AB | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- b9d4cb850d8bfc6f9fa1b3aa94c2f42b | AD = AE | VERIFIED
- 87a47565be4714701a8bc2354cbaea36 | BD | VERIFIED
- 7a86131338bf955e0a56311f264aa6aa | CE | VERIFIED
- 800618943025315f869e4e1f09471012 | F | VERIFIED
- dfcf28d0734569a6a693bc8194de62bf | G | VERIFIED
- 3a52f3c22ed6fcde5bf696a6c02c9e73 | DE | VERIFIED
- 2a5271c118492b7bb2274dd278a033ba | FG | VERIFIED
- 8f450dbc591535aac39a439db02506de | n \geqslant 3 | VERIFIED
- 0294ba7dff029b3259f2f026c75105bc | a_1, a_2, \dots a_{n + 2} | VERIFIED
- 313dbe0142dade1f2ce427b98c302bc5 | a_{n + 1} = a_1 | VERIFIED
- 9c828f04864fb70f1a187a98855145ae | a_{n + 2} = a_2 | VERIFIED
- 781fbc18cd1d503120dc138aa199a01e | a_ia_{i + 1} + 1 = a_{i + 2} | VERIFIED
- c920fc4d5c6089bdd8de183afa5d9dbf | i = 1, 2, \dots, n | VERIFIED
- c4ca4238a0b923820dcc509a6f75849b | 1 | VERIFIED
- d3d9446802a44259755d38e6d163e820 | 10 | VERIFIED
- 0c7a4d0bbb5fda843110eda66b846eac | \begin{array}{ccccccc} &&&4&&& \\ &&2&&6&& \\ &5&&7&&1& \\ 8&&3&&10&&9 \end{array} | READ
- 84ddfb34126fc3a48ee38d7044e87276 | 2018 | VERIFIED
- b6ea6a0d96ef092c7d5f2464fd9a2eb8 | 1+2+\cdots+2018 | VERIFIED
- 49b311da0ed4baee4da4dd66e37ef59c | (x, y) | VERIFIED
- 9dd4e461268c8034f5c8564e155c67a6 | x | VERIFIED
- 415290769594460e2e485922904f345d | y | VERIFIED
- 98f13708210194c475687be6106a3b84 | 20 | VERIFIED
- 18d8042386b79e2c279fd162df0205c8 | 400 | VERIFIED
- aa4e3cfb024c7ff30a8846913966dfb1 | \sqrt{5} | VERIFIED
- a5f3c6a11b03839d46af9fb43c97c188 | K | VERIFIED
- 52317e7d1889acfa18a311a6fd7a7c80 | a_1,a_2,\ldots | VERIFIED
- f6fb3258ec17ee260984f55232460d14 | N > 1 | VERIFIED
- 9add6db89f9d9c884e01bbf6b40bd064 | n \geqslant N | VERIFIED
- ccd63489ae5fe77e501d30ae17bc8270 | \displaystyle \frac{a_1}{a_2} + \frac{a_2}{a_3} + \ldots + \frac{a_{n-1}}{a_n} + \frac{a_n}{a_1} | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- 58d18ea83e74b6a585d60f663edb4aa1 | a_m = a_{m+1} | VERIFIED
- 39a38e3e0b9ebdb8a9092c847057c012 | m \geqslant M | VERIFIED
- cb08ca4a7bb5f9683c19133a84872ca7 | ABCD | VERIFIED
- 3efa0da790249fdab90a9a369a6987ef | AB\cdot  CD | VERIFIED
- 0d4eb39bb4d342f568e220003e36967b | BC\cdot  DA | VERIFIED
- 02129bb861061d1a052c592e2dc6b383 | X | VERIFIED
- 89d3af19d55656101116989817a18967 | \angle{XAB} = \angle{XCD} | VERIFIED
- 9133d6f9772693d2872fcdbc7c55ace9 | \angle{XBC} = \angle{XDA} | VERIFIED
- e5165dcde69ca44c04e6ab63533eb13e | \angle{BXA} + \angle{DXC} = 180^{\circ} | VERIFIED

## LX 39
- cb08ca4a7bb5f9683c19133a84872ca7 | ABCD | VERIFIED
- 8ce4b16b22b58894aa86c421e8759df3 | k | VERIFIED
- ffcfc6d7a6fdb428e11f538b0372b7d3 | AB>CD | VERIFIED
- b86fc6b051f63d73de262d4c34e3a0a9 | AB | VERIFIED
- 4170acd6af571e8d0d59fdad999cc605 | CD | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- 87a47565be4714701a8bc2354cbaea36 | BD | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- b95c3d50fa47443166f7d356eaed8006 | EM | VERIFIED
- 085aed3f5be3c71f9c1217deb1a28bcb | CED | VERIFIED
- 7694f4a66316e53c8cdd9d9954bd611d | q | VERIFIED
- 02129bb861061d1a052c592e2dc6b383 | X | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 821c14bba64af186da305e2479c91649 | n=1,2,\dots | VERIFIED
- e6079690b5af76fb6e535a78cfab1185 | q^{n} | VERIFIED
- 2d05e1f15387f87456155cd96cc06235 | (a,b) | VERIFIED
- 0cc175b9c0f1b6a831c399e269772661 | a | VERIFIED
- 92eb5ffee6ae2fec3ad71c777531578f | b | VERIFIED
- 83878c91171338902e0fe0fb97a8c47a | p | VERIFIED
- 5b8bbe9603f8419404862ef35b18aebf | 3p^{q-1}+1 | VERIFIED
- 2df976573739e094d30c8f927ca6cc27 | 11^p+17^p | VERIFIED

## LX 42
- 9dd4e461268c8034f5c8564e155c67a6 | x | VERIFIED
- aa6771e793e9925db0b1b290e3b15974 | x+\sqrt{3} | VERIFIED
- 69d5ca641ebc7ccd8716f5780211c1cc | x^2+\sqrt{3} | VERIFIED
- 415290769594460e2e485922904f345d | y | VERIFIED
- e297c711f8e22c6db757981a47c9c25e | y+\sqrt{3} | VERIFIED
- 7cb2753b6dd165cc3ff29d7c950d83b4 | y^3+\sqrt{3} | VERIFIED
- 9f154b5b91f9e2b05c3610e44b0078c0 | {\rm{AB}}\Gamma\Delta | VERIFIED
- b974bc1695830a49e995b2611453a408 | 8\,cm | VERIFIED
- ea5d2f1c4608232e07d3aa3d998e5135 | 64 | VERIFIED
- 1c93a2b1fd7b50f1d482a50fe21d1cb4 | 1\,cm | VERIFIED
- 8f14e45fceea167a5a36dedd4bea2543 | 7 | VERIFIED
- 72b32a1f754ba1c09b3695e0cb6cde7f | 57 | VERIFIED
- 8ce4b16b22b58894aa86c421e8759df3 | k | VERIFIED
- 7e06280e00b26eeb90dc048568658658 | k\,cm^2 | VERIFIED
- b345e1dc09f20fdefdea469f09167892 | a,b | VERIFIED
- a5f3c6a11b03839d46af9fb43c97c188 | K | VERIFIED
- 67107726bab3710b5ccd83f34a35744c | K=\dfrac{(a+b)^2+4a}{ab}\,, | READ
- 92eb5ffee6ae2fec3ad71c777531578f | b | VERIFIED
- 0cc175b9c0f1b6a831c399e269772661 | a | VERIFIED
- 13f8cd286234064637a5594b00d14dc9 | {\rm{AB}}\Gamma | VERIFIED
- 218d3a2595bf500bfbc4b1f4f265984b | {\rm{AB}}<{\rm{A}}\Gamma<{\rm{B}}\Gamma | VERIFIED
- 4a8a08f09d37b73795649038408b5f33 | c | VERIFIED
- 2903465f29295ea311243b6eb52fc28f | \rm{O} | VERIFIED
- e1e1d3d40573127e9ee0480caf1283d6 | R | VERIFIED
- 967878d1da852d4b07a961e3168b0fff | \Delta | VERIFIED
- 1a55e39b609bbd7f396b261e6ab22931 | \rm{A} | VERIFIED
- 576f1dacd615219d9f8bea06b26d5fdc | c_1 | VERIFIED
- 10f1b71718832f175b99ccdfedaab562 | \rm{K} | VERIFIED
- a0cfc5f14dd72c964b9169dc5caf5f61 | {\rm{B}}\Delta | VERIFIED
- fd423aea0b98068c1565622d10a91fef | \rm{B} | VERIFIED
- 07710b5c43702a8bb7b9104eacc6ba71 | \Gamma | VERIFIED
- bc5573983f61eb9bee1ca17cbbc95435 | {\rm{A}}\Gamma | VERIFIED
- 659a217672af02bd5fc869a1c0d69bd5 | \rm{E} | VERIFIED
- 8749f7c27ba99b32dccf6bfc9f18232f | \rm{BKE} | VERIFIED
- 71f0427a673c14326195285a092cc63a | c_2 | VERIFIED
- 3bff156e8b985bf02282e5b086f30b43 | (x_n),\; n\in\mathbb{N}^{*}\,, | VERIFIED
- 8d282ce9e685080c17336b3263dab2ad | x_{n+1}=3\,x_n^3+x_n\,, | READ
- cb663284d85e040913198489a3197675 | x_1=\dfrac{a}{b} | VERIFIED
- eccbc87e4b5ce2fe28308fd9f2a7baf3 | 3 | VERIFIED
- 6f8f57715090da2632453988d9a1501b | m | VERIFIED
- 3a478be0a3487efa896d71540d271d49 | x_m | VERIFIED
- aa687da0086c1ea060a8838e24611319 | x_1 | VERIFIED
- f4ef9d46c0454b1f824055bf694f4b4c | {\rm{AB}} | VERIFIED
- 549fd9a944554b389f966c800116aa0c | {\rm{B}}\Delta,\;\Gamma{\rm{E}} | READ
- 1b27b2b059eee80d7f79b0f3228a63a7 | \rm{N} | VERIFIED
- 9cdeb5978083758ace4221d9ee354c1b | {\rm{BKE}} | VERIFIED
- 852599a65841503d3d24c7266af051c4 | \Gamma{\rm{K}}\Delta | VERIFIED
- db49873afafa9f826e6a6950fd8c83a2 | {\rm{A}} | VERIFIED
- 730293164cac941398d46757f56eff07 | {\rm{K}} | VERIFIED
- 5e4b3b8b9dbaaac250e0efc5deae467b | {\rm{N}} | VERIFIED
- 563fd7c79ab36a0d89f73df2a700bda1 | n,\,m | VERIFIED
- ae390809ea53e689da14225a49b05429 | n<m | VERIFIED
- e055050b94da57668b9f84335875c222 | a_1,\,a_2,\ldots, a_m | VERIFIED
- 44c29edb103a2872f519ad0c9a0fdaaa | P | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- bc9b2fb0c901747d3e356368e43596a3 | \Big|P(a_i)-P(a_j)\Big|=|a_i-a_j| | READ
- ee813f0ede8664a8049b1b6720f03b60 | i,j | VERIFIED
- 7f58991fd3785a98f16f4b1fe3e2d14b | 1\leqslant i<j\leqslant m | READ
- d3571bb61ea240bf079c16692febed25 | m,\,n\geqslant2 | VERIFIED
- f09564c9ca56850d4cd6b3319e541aee | Q | VERIFIED
- 02dc740435127b63a531d1d203163f81 | \Big|Q(a_i)-Q(a_j)\Big|<|a_i-a_j| | READ
- b1a0d8dc4e76788c3671ba0de45debcc | n\geqslant4 | VERIFIED
- cf75c3c91ec32827667d489fab242297 | A(n) | VERIFIED
- c4ca4238a0b923820dcc509a6f75849b | 1 | VERIFIED
- 0060e3ca046e52a4cf34fef37c5ec840 | A(n)\leqslant\dfrac{n^2-3n}{4}\,, | READ

Έλεγχος μαθηματικών (mo8CD_42math.py): Μικρών Π1α x=1/2−√3 → x+√3=1/2, x²+√3=13/4 (υπάρχει)· Π1β y=q−√3 → y³+√3 = q³+9q − (3q²+2)√3, ποτέ ρητός (δεν υπάρχει)· Π2 8×8=64, 64−7=57 (συνεπή με το κείμενο)· Π3 για a,b<1500, b περιττός, K ακέραιος: 5 περιπτώσεις, όλες με a τέλειο τετράγωνο. Κανένα σφάλμα.

## UNVERIFIED
- 25: Οι 27 σύνδεσμοι PDF του recreatiimatematice.ro (το κύριο περιεχόμενο) δεν είναι νεκροί με βεβαιότητα: http://recreatiimatematice.ro/problems/PBRM12018.pdf επιστρέφει 200 αλλά με σελίδα anti-bot JavaScript («This site requires Javascript to work») που ο checker διάβασε ως 404· HTTPS δεν απαντά (000). Δεν παρακάμφθηκε η προστασία, άρα δεν επιβεβαιώθηκε ότι τα PDF υπάρχουν. Αν δεν ανοίγουν σε browser → DEAD.
- 31: Η απάντηση δεν δίνεται στην ανάρτηση· δεν υπάρχει κάτι να ελεγχθεί υπολογιστικά. Η προέλευση «Μαθηματική Ολυμπιάδα Αγίας Πετρούπολης» δεν επαληθεύτηκε.
- 35: Η απόδοση και των τριών προβλημάτων στην «Azerbaijan National Olympiad 2015» δεν επαληθεύτηκε. Υπολογιστικά: πρόβλημα 2 → μοναδική λύση M = 1996 (διαιρέτες 1, 2, 4, 499, 998, 1996, άθροισμα 3500· mo8CD_riddles.py «[1996]»)· πρόβλημα 1: το P(x)=x²+x ικανοποιεί την ταυτότητα (έλεγχος sympy = 0). Η ανάρτηση δεν δίνει απαντήσεις, οπότε τίποτα προς διόρθωση.
- 37: Ο σύνδεσμος www.vwo.be δεν απαντά (curl 000, και για την αρχική σελίδα)· πιθανό πρόβλημα δικτύου/αποκλεισμού, όχι επιβεβαιωμένα νεκρός.
- 40: patakis.gr → 403 Cloudflare «Just a moment…»· δεν επαληθεύτηκε ότι το προϊόν υπάρχει.
- 44: «12η θέση (από 111 χώρες)» ΕΠΑΛΗΘΕΥΤΗΚΕ (imo-official results/team/year/2017: «Rio de Janeiro, Brazil · 111 teams … Greece HEL 12 127», ισοβαθμία με Γεωργία), όπως και όλοι οι βαθμοί/κατατάξεις/μετάλλια του πίνακα (1 G, 4 S, 1 B) και ότι η 12η θέση είναι η καλύτερη ελληνική ιστορικά (results/team/country/HEL: όλα τα άλλα έτη ≥ 15). Όμως «2η θέση στην Ευρώπη»: γεωγραφικά προηγούνται United Kingdom (9η) και Russian Federation (11η), άρα 3η (ισοβαθμία με Γεωργία)· ισχύει μόνο αν εννοείται η ΕΕ του 2017 (με το ΗΒ μέλος). Δεν προτείνεται διόρθωση χωρίς διευκρίνιση του συντάκτη.
- 46: Ο πίνακας είναι εσωτερικά συνεπής (108 γραμμές, όλα τα σύνολα = P1+…+P4, φθίνουσα σειρά, κατώφλια GOLD ≥35, SILVER 19–33, BRONZE 9–18) και οι Έλληνες είναι 5 BRONZE (Margaritis 16, Ntokas 15, Adamopoulos 12, Lignos 12, Skoularikis 11) + Mastoris 3 χωρίς μετάλλιο, όπως γράφει το κείμενο. Η επίσημη σελίδα jbmo2017.bg/results-balkan.html δεν δίνει πλέον τα δεδομένα (σελίδα web-archive χωρίς πίνακα), οπότε δεν συγκρίθηκε με πηγή.
- 49: Οι βαθμοί BMO 2017 (40, 32, 31, 30, 27, 14) και τα μετάλλια δεν επαληθεύτηκαν από πηγή.

## DRAFT 41
Ψευδο-shortlist με λάθος/κατασκευασμένες εκφωνήσεις και νεκρούς συνδέσμους λύσεων. Το πραγματικό shortlist 1996 (prase.cz/kalva/short/sh96.html, 200) έχει αριθμημένα προβλήματα 1–30 («1. x, y, z are positive real numbers with product 1. Show that xy/(x 5 + xy + y 5 ) + …»), κανένα από τα A1–N4 της ανάρτησης· και οι 14 σύνδεσμοι sh96a1…sh96n4 είναι 404 (το kalva χρησιμοποιεί sh961.html…). Επιπλέον αρκετές εκφωνήσεις είναι ψευδείς (mo8CD/false41_43.py): A2 με \(x_i>0\): x=(0.01, 0.25) → «LHS 1.7901 RHS 1.9048»· G1 \(PA+PB+PC\le 2(s-a)\): τρίγωνο 3-4-5, P≈A → «PA+PB+PC 6.9994 2(s-a) 2.0000»· G2 \(\angle BDE=\angle BAC\): A=(1,3), B=(0,0), C=(4,0) → «angle BDE 116.565 angle BAC 63.435» (= 180°−A)· G3: «BDE+CEF 225.000 BAC 63.435»· C3/C4 τετριμμένα. Ίδιο μοτίβο με τα mo1#29–31 που ήδη απορρίφθηκαν («ψευδο-shortlist με λάθος εκφωνήσεις»). Πρόταση: διαγραφή ή πλήρης αναδημιουργία από το sh96.html.

## DRAFT 43
Ψευδο-shortlist: το πραγματικό IMO 1995 shortlist (prase.cz/kalva/short/sh95.html) έχει A2 «a, b, c are integers such that a ≥ 0, b ≥ 0, ab ≥ c 2 . Show that for some n we can find integers x 1 , … », G2 «… unique point P such that PA 2 + PB 2 + AB 2 = …», N1 «… infinitely many squares of the form 2 k n - 7» κ.λπ. — τίποτα κοινό με τα A1–N2 της ανάρτησης. Αρκετές εκφωνήσεις της ανάρτησης είναι ψευδείς (mo8CD/false41_43.py): N1 «no integer solution to x²+y²=2^z, z>1» — αντιπαράδειγμα 2²+2²=2³· C2 «entries between 0 and 1» — αντιπαράδειγμα [[2,−1],[−1,2]] (γραμμές/στήλες άθροισμα 1)· A2 \(\sum 1/(1+x_i)\ge n/2\) με γινόμενο 1 — x=(100,100,10⁻⁴): «sum 1.0197 n/2 1.5»· G2: A=(1,3), B=(0,0), C=(4,0) → «angle AED 56.310 angle ABC 71.565»· C1/C3/G1 τετριμμένα. 5 από τους 10 συνδέσμους λύσεων 404 (sh95a1, c1, c2, c3, g1 — δεν υπάρχουν στο kalva, που για το 1995 ξεκινά από A2), οι υπόλοιποι 5 ανοίγουν λύσεις άλλων προβλημάτων. Πρόταση: διαγραφή (βλ. DUP).

## DRAFT 38
Ο πίνακας είναι αντιγραφή της παλιάς φόρμας λήψης του imo-official.org (<form action="download_file.aspx?file=dummy.pdf">, <select> γλωσσών, κουμπιά «Download» με JavaScript): η φόρμα στέλνει σε σχετικό URL του blogger.com και το παλιό download_file.aspx του imo-official επιστρέφει πλέον 404 (curl «download_file.aspx?file=2017/eng.pdf» → 404 «Page Not Found»), άρα κανένα κουμπί λήψης δεν λειτουργεί και η ανάρτηση δεν περιέχει κανένα πρόβλημα. Οι 71 σύνδεσμοι διορθώνονται παραπάνω (editions/<έτος>/, problems/, PDF shortlist), αλλά για να ξαναγίνει χρήσιμη χρειάζεται αναδημιουργία με άμεσους συνδέσμους PDF· το νέο μοτίβο επαληθεύτηκε: https://www.imo-official.org/assets/documents/problems/<έτος>/<έτος>_<γλώσσα>.pdf (π.χ. 1959_eng.pdf, 1979_hel.pdf, 2016_hel.pdf, 2017_hel.pdf → 200 application/pdf). Εναλλακτικά διαγραφή: το θέμα καλύπτεται από mo7 2627344906261709981 και mo1 592535294291395230 (όχι DUP κειμένου).

## DUP 10 30
Το #30 (2019-01-17, «ΔΙΑΓΩΝΙΣΜΟΙ ΕΠΙΛΟΓΗΣ ΓΙΑ ΙΜΟ, ΒΜΟ…», 2005–2018) είναι υποσύνολο του #10 (2022-02-16, 2005–2021): και οι 46 σύνδεσμοι εγγράφων του #30 (cdn.b3web.xyz, όλοι 200 application/pdf) υπάρχουν αυτούσιοι στο #10, που έχει 70 συνδέσμους. KEEP 10, DELETE 30 (πληρέστερο, νεότερα έτη· το #30 έχει επιπλέον μόνο 9 διακοσμητικές εικόνες).

## DUP 28 lt1:2862353438103503270
Ίδια προβλήματα Mathematics and Youth, τεύχη 499–510 (2019). Το lt1 2862353438103503270 (2019-05-26) είναι καθαρή, δομημένη έκδοση (144 <li>, εισαγωγή, πλοήγηση ανά τεύχος, διορθωμένες εκφωνήσεις, π.χ. «construct externally two isosceles right triangles ABD and ACE, right-angled at A»), ενώ το #28 (2019-05-05) είναι μια ενιαία γραμμή με σφάλματα μεταγραφής («with the right angles $A A B D$ and $A C E .$»). KEEP lt1:2862353438103503270, DELETE 28. (Γι' αυτό δεν προτείνονται διορθώσεις στο #28.)

## DUP 43 mo7:8484403293825873602
Και τα δύο είναι «IMO 1995 Shortlisted Problems». Το mo7 8484403293825873602 (2023-02-27, «IMO 1995: Shortlisted Problems with solutions (pdf)») δίνει το πραγματικό αρχείο, ενώ το #43 (2017-07-27, σημερινό περιεχόμενο προφανώς ξαναγραμμένο) έχει κατασκευασμένες/ψευδείς εκφωνήσεις (βλ. DRAFT 43). KEEP mo7:8484403293825873602, DELETE 43.

Ελέγχθηκαν, όχι DUP: #39 vs sy5 2355470201137416099 (εκεί μόνο το Πρόβλημα 3 BMO 2018 με λύση)· #44 vs #45 (αποτελέσματα vs θέματα IMO 2017)· #46/#47/#48 (επίσημα αποτελέσματα / PDF θεμάτων-λύσεων «JBMO_English_Solutions.pdf» / σύνδεσμος ιστοσελίδας διοργάνωσης — διαφορετικό περιεχόμενο, αν και το #48 είναι πολύ φτωχό)· #36 (IMO 2018 θέματα) — κανένα άλλο post με το κείμενο «αντι-Πασκάλ»· #32/#34 vs mo1 (άλλα έτη)· #26/#27 (διαφορετικά έτη AoPS)· #49 vs #44 (BMO vs IMO 2017).

## NOTE
- 25, 30, 33, 37, 40 κ.ά.: τίποτα από mathematica.gr/forum/download/file.php στις αναρτήσεις 25–49.
- 29, 39, 42: οι σύνδεσμοι «λύσεις εδώ» / «Πηγή» δείχνουν στο mathematica.gr, που για bots δίνει Cloudflare challenge (curl → «Just a moment…»)· δεν είναι νεκροί.
- 34, 43: ενσωματωμένο <script> MathJax 3 από jsdelivr μέσα στο σώμα — πιθανή διπλή φόρτωση MathJax αν το θέμα του blog το φορτώνει ήδη.
- 34: λείπει το Πρόβλημα 2 του shortlist 1997 (kalva: «2. The sequences R n are defined as follows…»)· δεν προστέθηκε.
- 36, 39, 42: όλες οι latexrender εικόνες είχαν display:block, δηλαδή κάθε σύμβολο έσπαγε σε ξεχωριστή γραμμή· μετά τις αντικαταστάσεις όπου η εικόνα ακολουθούνταν/προηγούνταν από γράμμα χωρίς κενό προστέθηκε κενό στο NEW.
- 36 #18: η εικόνα έγραφε «a_1, a_2, \dots a_{n + 2}» (λείπει κόμμα)· το NEW είναι «a_1, a_2, \dots, a_{n + 2}».
- 44: το <map id="mapTeamI"> δεν συνδέεται με καμία εικόνα (κανένα usemap) — άχρηστο αλλά αβλαβές.
- 46: 374 KB HTML λόγω inline styles του Excel σε κάθε κελί (1100 style=)· λειτουργεί, αλλά καλό θα ήταν καθάρισμα· «table-layout: d» άκυρο CSS.
- 26, 27: AoPS 403 = bot block, όχι νεκροί.

## TITLE 30: Κυπριακή Μαθηματική Εταιρεία: ΔΙΑΓΩΝΙΣΜΟΙ ΕΠΙΛΟΓΗΣ ΓΙΑ IMO, BMO, EGMO, MYMC
(Τα «ΙΜΟ, ΒΜΟ» του τίτλου είναι γραμμένα με ελληνικά Ι, Μ, Ο, Β· προτείνεται διαγραφή της ανάρτησης, βλ. DUP 10 30.)

## TITLE 32: IMO 1998 Shortlisted Problems with Solutions
(Κενό στο τέλος.)

## TITLE 33: Poland in Mathematical Olympiads
(Κενό στο τέλος.)

## TITLE 34: IMO 1997 Shortlisted Problems with Solutions
(Κενό στο τέλος.)

## TITLE 36: 59th International Mathematical Olympiad 2018 - ΤΑ ΠΡΟΒΛΗΜΑΤΑ
(Κενό στο τέλος. «59th» σωστό: 1959 = 1η, χωρίς 1980 → 2018−1959+1−1 = 59.)

## TITLE 39: 35η Βαλκανική Μαθηματική Ολυμπιάδα 2018 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ ΤΟΥΣ
(Μικτό «35th Βαλκανική»· 1η BMO 1984 → 2018−1984+1 = 35.)

## TITLE 40: Thoughts behind the Solution (e-book/pdf)
(Όνομα συγγραφέα «Νίκος Αθανασίου» στην αρχή του τίτλου.)

## TITLE 41: IMO 1996 Shortlisted Problems with Solutions
(Κενό στο τέλος· βλ. DRAFT 41.)

## TITLE 42: 35η Εθνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» 2018 - ΘΕΜΑΤΑ ΚΑΙ ΛΥΣΕΙΣ
(Τυπογραφικό «2018ι» και διπλό κενό.)

## TITLE 44: International Mathematical Olympiad 2017: Η καλύτερη επίδοση όλων των εποχών για την ομάδα μας!
(Διπλό κενό και κενό στο τέλος· 95 χαρακτήρες.)

## TITLE 46: 21st Junior Balkan Mathematical Olympiad 2017 - ΤΑ ΕΠΙΣΗΜΑ ΑΠΟΤΕΛΕΣΜΑΤΑ
(Κενό στην αρχή.)

## TITLE 47: 21st Junior Balkan Mathematical Olympiad 2017 - Problems and solutions
(Διπλό κενό.)

## DESC
- 25: Σύνδεσμοι στα PDF με τις εκφωνήσεις «Training problems for mathematical contests» του περιοδικού Recreații Matematice, τεύχη 2005–2018.
- 26: Σύνδεσμος (μέσω εικόνας) στη συλλογή του AoPS με τους μαθηματικούς διαγωνισμούς του 2019 από όλο τον κόσμο.
- 27: Σύνδεσμος (μέσω εικόνας) στη συλλογή του AoPS με τους μαθηματικούς διαγωνισμούς του 2018 από όλο τον κόσμο.
- 28: Τα προβλήματα των τευχών 499–510 (2019) του βιετναμέζικου περιοδικού Mathematics and Youth, στα αγγλικά και χωρίς λύσεις.
- 29: Τα θέματα μικρών και μεγάλων της 36ης Εθνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» (2019), με σύνδεσμο για τις λύσεις.
- 30: Θέματα και λύσεις των διαγωνισμών επιλογής της Κυπριακής Μαθηματικής Εταιρείας για IMO, BMO, EGMO και MYMC, 2005–2018, σε PDF.
- 31: Πρόβλημα της Ολυμπιάδας Αγίας Πετρούπολης: 10^2015 πλανήτες, 2015 εταιρείες· πόσες μπορούν να κλείσουν ώστε το δίκτυο να μείνει συνεκτικό;
- 32: Τα προκριθέντα προβλήματα (shortlist) της IMO 1998 σε άλγεβρα, συνδυαστική, γεωμετρία και θεωρία αριθμών, με συνδέσμους σε λύσεις.
- 33: Σύνδεσμος σε σελίδα με πληροφορίες και θέματα των ολυμπιάδων μαθηματικών στις οποίες συμμετέχουν οι Πολωνοί μαθητές.
- 34: Τα προκριθέντα προβλήματα (shortlist) της IMO 1997, αριθμημένα, με κουμπιά «S» που οδηγούν στις λύσεις του αρχείου Kalva.
- 35: Τρία προβλήματα διαγωνισμών: πολυωνυμική εξίσωση P(P(x)), αριθμός με 6 διαιρέτες άθροισμα 3500, και γωνία σε κυρτό τετράπλευρο.
- 36: Τα έξι προβλήματα της 59ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2018) στα ελληνικά, χωρισμένα σε 1η και 2η ημέρα.
- 37: Σύνδεσμος (μέσω εικόνας) στα θέματα της Φλαμανδικής Ολυμπιάδας Μαθηματικών (VWO), ανά έτος και γύρο.
- 38: Πίνακας με τα έτη της IMO 1959–2017, τις γλώσσες των θεμάτων και συνδέσμους στα shortlist 2006–2016 του imo-official.org.
- 39: Τα τέσσερα θέματα της 35ης Βαλκανικής Μαθηματικής Ολυμπιάδας (BMO 2018) στα ελληνικά, με σύνδεσμο για τις λύσεις.
- 40: Παρουσίαση του αγγλόγλωσσου e-book «Thoughts behind the Solution» του Νίκου Αθανασίου για τη σκέψη πριν από τη λύση προβλημάτων.
- 41: Προβλήματα που παρουσιάζονται ως shortlist της IMO 1996 (άλγεβρα, συνδυαστική, γεωμετρία, θεωρία αριθμών), με συνδέσμους λύσεων.
- 42: Τα θέματα μικρών και μεγάλων της 35ης Εθνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» 2018, με σύνδεσμο στις επίσημες λύσεις.
- 43: Προβλήματα που παρουσιάζονται ως shortlist της IMO 1995 (άλγεβρα, συνδυαστική, γεωμετρία, θεωρία αριθμών), με συνδέσμους λύσεων.
- 44: Η ελληνική ομάδα στην IMO 2017 (Βραζιλία): 12η θέση στις 111 χώρες, ένα χρυσό, τέσσερα αργυρά και ένα χάλκινο, με τις βαθμολογίες.
- 45: Τα θέματα της Διεθνούς Μαθηματικής Ολυμπιάδας 2017 στα ελληνικά, σε αρχείο PDF ενσωματωμένο στη σελίδα.
- 46: Τα επίσημα αποτελέσματα της 21ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2017· η ελληνική ομάδα κέρδισε πέντε χάλκινα μετάλλια.
- 47: Τα προβλήματα και οι λύσεις της 21ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων (JBMO 2017) στα αγγλικά, σε αρχείο PDF.
- 48: Σύνδεσμος (μέσω εικόνας) στην ιστοσελίδα της διοργάνωσης της 21ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων (JBMO 2017).
- 49: Οι βαθμολογίες της ελληνικής ομάδας στη 34η Βαλκανική Μαθηματική Ολυμπιάδα 2017: ένα χρυσό με 40/40, δύο αργυρά, δύο χάλκινα.
