# Αναφορά επαλήθευσης — ομάδα A (mo8: 3, 6, 7, 9, 14, 16, 18, 21)

Όλα τα OLD ελέγχθηκαν με python (content.count(OLD)==1 στο live 'content'). Βοηθητικά αρχεία στο /tmp/claude-0/s/436192197584/scratchpad/ver/ (A_*). Δεν άλλαξε τίποτα online.


## mo8#3 — Ονόματα συγγραφέων στη λίστα Olympiad books + CSS «whie/wite»
FINDING:
- «loan Serdean» → **Ioan Serdean**. Evidence: https://book.mathvn.com/2009/03/junior-balkan-mathematical-olympiads.html : «Title: Junior Balkan Mathematical Olympiads  Author: Dan Branzei,Ioan Serdean, Vasile Serdean». (Βιβλιογραφικά: Plus Publishing House, 2003, ISBN 9738526509 — μόνο από αναζήτηση, όχι από σελίδα εκδότη.)
- «Stephen Kruli» → **Stephen Krulik**. Evidence: Open Library search (title "Problem Solving Strategies for Efficient and Elegant Solutions"): «Problem-Solving Strategies for Efficient and Elegant Solutions, Grades 6-12 | ['Alfred S. Posamentier', 'Stephen Krulik'] | ['Corwin Press'] | 2014».
- «Tamas Erdely» → **Tamás Erdélyi**. Evidence: Springer https://link.springer.com/book/10.1007/978-1-4612-0793-1 («Polynomials and Polynomial Inequalities | Springer Nature Link»), author JSON: «"name":"Tamás Erdélyi"».
- «Alijadallah Belabess»: **σωστό όπως είναι** (έτσι το γράφει η έκδοση). Evidence: Open Library: «Advanced Olympiad Inequalities | ['Alijadallah Belabess'] | ['Independently Published'] | 2019 | ['1794193928', '9781794193925']».
- Επιπλέον λάθη που επαληθεύτηκαν: «Jose Antonio Ortega» → **José Antonio Gómez Ortega** (Springer https://link.springer.com/book/10.1007/978-3-0346-0050-7 «Inequalities: A Mathematical Olympiad Approach»: «"name":"José Antonio Gómez Ortega"»)· «Lint and Wilson» → **van Lint and Wilson** (Open Library: «A course in combinatorics | ['Jacobus Hendricus van Lint'] | Cambridge University Press | 1992»).
- CSS: 10× «background-color: whie;» και 5× «background-color: wite;» (άκυρη τιμή, ο browser την αγνοεί) → «white». Βρέθηκε και «margin: 0.3em 0x 0px 1.6em» (άκυρη μονάδα «0x») → «0px» (περιλαμβάνεται στο ίδιο OLD).
- Άλλα σημεία (δεν αλλάζουν): «Hungarian Problem Book (three volumes) - Andy Liu», «APMO 1989-2009 - Dong Suugaku», «Putnam … Volume 1: Gleason, Greenwood, Kelly» προέρχονται αυτούσια από τη σελίδα AoPS «Olympiad books» (πηγή της ανάρτησης)· η AoPS απαντά 403 στο curl, οπότε δεν τα σύγκρινα με την πηγή. Δεν τα αλλάζω.

OLD:
```
Dan Branzei, loan Serdean, Vasile Serdean
```
NEW:
```
Dan Branzei, Ioan Serdean, Vasile Serdean
```

OLD:
```
Alfred S. Posamentier, Stephen Kruli</b>
```
NEW:
```
Alfred S. Posamentier, Stephen Krulik</b>
```

OLD:
```
Peter Borwein - Tamas Erdely</b>
```
NEW:
```
Peter Borwein - Tamás Erdélyi</b>
```

OLD:
```
Radmila Bulajich Manfrino, Jose Antonio Ortega, Rogelio Valdez Delgado
```
NEW:
```
Radmila Bulajich Manfrino, José Antonio Gómez Ortega, Rogelio Valdez Delgado
```

OLD:
```
<b style="box-sizing: border-box;">Lint and Wilson</b>
```
NEW:
```
<b style="box-sizing: border-box;">van Lint and Wilson</b>
```

OLD:
```
ullo</b>.</li></ul><ul style="background-color: wite;
```
NEW:
```
ullo</b>.</li></ul><ul style="background-color: white;
```

OLD:
```
</b>.</li></ul><ul style="background-color: whie;
```
NEW:
```
</b>.</li></ul><ul style="background-color: white;
```

OLD:
```
uations</span></h3><ul style="background-color: wite;
```
NEW:
```
uations</span></h3><ul style="background-color: white;
```

OLD:
```
mall</b>.</li></ul><h2 style="background-color: whie;
```
NEW:
```
mall</b>.</li></ul><h2 style="background-color: white;
```

OLD:
```
</h2><ul style="background-color: whie;
```
NEW:
```
</h2><ul style="background-color: white;
```

OLD:
```
</ul><h2 style="background-color: wite;
```
NEW:
```
</ul><h2 style="background-color: white;
```

OLD:
```
reat</b>.</li></ul><ul style="background-color: wite;
```
NEW:
```
reat</b>.</li></ul><ul style="background-color: white;
```

OLD:
```
Both</b>&nbsp;book.</li></ul><ul style="background-color: whie;
```
NEW:
```
Both</b>&nbsp;book.</li></ul><ul style="background-color: white;
```

OLD:
```
</ul><ul style="background-color: whie; box-sizing: border-box; font-family: Roboto, sans-serif; font-size: 15px; list-style-image: none; list-style-type: square; margin: 0.3em 0x 0px
```
NEW:
```
</ul><ul style="background-color: white; box-sizing: border-box; font-family: Roboto, sans-serif; font-size: 15px; list-style-image: none; list-style-type: square; margin: 0.3em 0px 0px
```

OLD:
```
bsp;book.</li></ul><h2 style="background-color: whie;
```
NEW:
```
bsp;book.</li></ul><h2 style="background-color: white;
```

OLD:
```
iram</b>.</li></ul><h2 style="background-color: whie;
```
NEW:
```
iram</b>.</li></ul><h2 style="background-color: white;
```

OLD:
```
Algebra</span></h3><ul style="background-color: whie;
```
NEW:
```
Algebra</span></h3><ul style="background-color: white;
```

OLD:
```
 Theory</span></h3><ul style="background-color: whie;
```
NEW:
```
 Theory</span></h3><ul style="background-color: white;
```

OLD:
```
</li></ul><p style="background-color: whie;
```
NEW:
```
</li></ul><p style="background-color: white;
```

OLD:
```
atorics</span></h3><ul style="background-color: wite;
```
NEW:
```
atorics</span></h3><ul style="background-color: white;
```


## mo8#6 — Αδύνατα έτη έκδοσης βιβλίων AMT
FINDING: Και τα δύο λάθη υπάρχουν αυτούσια και στην ίδια την πηγή (Kalva, https://prase.cz/kalva/book1.html): «Lausch, Bosch Giral, Asian Pacific Mathematics Olympiads 1989-2000, AMT 1994, ISBN 1876420111» και «Taylor, Storozhev, Tournament of the Towns 1993-1997, AMT 1992». Η πηγή λοιπόν είναι λάθος. Τα σωστά έτη:
- APMO 1989-2000: **2000**. Evidence: Open Library https://openlibrary.org/isbn/1876420111.json : «Asian Pacific Mathematics Olympiad 1989-2000 (Enrichment Series, Volume 8) | 2000 | ['AMT Publishing']». Συγγραφείς επιβεβαιωμένοι από το AMT shop https://shop.amt.edu.au/products/apo : «Authors: H Lausch & C Bosch-Giral», «mpn":"978-1-876420-11-6"».
- Tournament of Towns 1993-1997: **1998**, ISBN 1876420030. Evidence: Open Library search: «/works/OL19858570W Tournament of towns 1993-1997 | AMT Publishing | [1998] | ['1876420030', '9781876420031']», και https://openlibrary.org/isbn/9781876420031.json : «International Mathematics Tournament of Towns, Book 4 | 1998 | ['AMT Publishing']». AMT shop https://shop.amt.edu.au/products/tt4 : «International Mathematics Tournament of Towns Book 4, 1993–1997», «mpn":"978-1-876420-03-1"».
- Έλεγχος των άλλων εγγραφών με ISBN μέσω Open Library (A_isbn.txt): οι περισσότερες διαφορές είναι ανατυπώσεις της Dover/Springer (π.χ. Steinhaus 1964 → ανατύπωση 1979, Yaglom 1964/67 → 1987), οπότε η ανάρτηση δίνει την πρώτη έκδοση και **δεν είναι λάθος**. Πιθανό αλλά όχι βέβαιο: «Andreescu, Feng, Mathematical Olympiads … 1999-2000, MAA 2000. ISBN 0883858053»: η Open Library δίνει «April 2002». Δεν το αλλάζω χωρίς σελίδα του MAA (μπορεί να είναι η ημερομηνία της ανατύπωσης). Τα τρία πρώτα βιβλία Tournament of Towns (1993/1992/1994) δεν έχουν ISBN στην ανάρτηση και το AMT shop δεν δείχνει έτη· δεν είναι αδύνατα, οπότε μένουν ως έχουν (δεν επαληθεύτηκαν).

OLD:
```
Asian Pacific Mathematics Olympiads 1989-2000, AMT 1994, ISBN 1876420111
```
NEW:
```
Asian Pacific Mathematics Olympiads 1989-2000, AMT 2000, ISBN 1876420111
```

OLD:
```
Taylor, Storozhev, Tournament of the Towns 1993-1997, AMT 1992
```
NEW:
```
Taylor, Storozhev, Tournament of the Towns 1993-1997, AMT 1998, ISBN 1876420030
```


## mo8#7 — IMO 2022 Κύπρος: ημερομηνίες, ονόματα, 5 εύφημες μνείες
FINDING: Όλα όσα γράφει η ανάρτηση είναι **σωστά**, δεν χρειάζεται διόρθωση.
- Ημερομηνίες διαγωνισμού. Evidence: https://www.imo-official.org/assets/documents/problems/2022/2022_eng.pdf : «English (eng), day 1 / Monday, 11. July 2022» και «English (eng), day 2 / Tuesday, 12. July 2022».
- Διάρκεια, πόλη και αριθμός χωρών. Evidence: https://www.imo-official.org/editions/2022/ : «Oslo, Norway · July 6 - 16 | 104 | Countries».
- Ομάδα CYP. Evidence: https://www.imo-official.org/results/team/year/2022/country/CYP/ : Theofanis Orfanou 22 hm· Panagiotis Chatzikostas 18 hm· Ara Mahdessian 18 hm· Kyriakos Tsiannis 10 hm· Konstantinos Charalampous 9 hm· Axel Dobloug 8 (χωρίς διάκριση). Άρα 5 εύφημες μνείες, και οι μαθητές είναι οι ίδιοι με την ανάρτηση. Επίσης «Team Results | 67» (67η θέση) και «Leader: Andreas Philippou | Deputy Leader: Theoklitos Paragyiou» (Ανδρέας Φιλίππου, Θεόκλητος Παραγυίου: σωστά).

(Χωρίς OLD/NEW.)


## mo8#9 — Mathematics and Youth 2022, τεύχη 541 και 543
FINDING: Σύγκριση όλων των προβλημάτων με την πηγή https://www.molympiad.net/2022/01/mym-2022.html («Mathematics and Youth Magazine Problems 2022»· το URL /2022/03/mym-2022.html του brief δίνει 404). Το script A_mymdiff.py συγκρίνει ένα-ένα τα <li>.
- Τα «lim n→−∞» και «2022/2022!» υπάρχουν **αυτούσια και στην πηγή**: «Find the values of $q$ for which the limit $\lim _{n \rightarrow-\infty} a_n$ exists.» και «$$S=\frac{1}{2 !}+\frac{2}{3 !}+\frac{3}{4 !}+\ldots+\frac{2020}{2021 !}+\frac{2022}{2022 !}$$». Το ίδιο ισχύει για το 541/1 «$$(x y+3)(x y+2)=2007^{n 7}+1930 .$$». Άρα η πηγή είναι λάθος. Έψαξα το βιετναμέζικο πρωτότυπο (Toán Học và Tuổi Trẻ 543) με WebSearch και δεν το βρήκα. Πρόταση: για το lim η διόρθωση σε +∞ είναι λογικά αναγκαστική (αφού n∈ℕ), οπότε διορθώνω και προσθέτω σημείωση επιμέλειας. Για τα άλλα δύο αφήνω την εκφώνηση και προσθέτω μόνο σημείωση, γιατί το σωστό δεν είναι μονοσήμαντο.
- Λάθη μεταγραφής της ανάρτησης σε σχέση με την πηγή: 541/8 «with radius $\mathbb{R}$» (πηγή: «with radius $R$») και 543/4 «$(O ; \mathbb{R})$» (πηγή: «Given a circle $(O ; R)$»). Τα διορθώνω.
- Τα δύο προβλήματα του τεύχους 541 (∠ADM και 6√2 < … < 3∜216) είναι, εκτός από το \mathbb{R}, ίδια με την πηγή. Οι άλλες διαφορές (544/4 «Give»→«Given», 544/11 «∀∀»→«∀», 545/10–11 ανακατεμένο κείμενο, 545/12 «repectively») είναι λάθη της πηγής που η ανάρτηση έχει ήδη διορθώσει σωστά.
- Υπενθύμιση: η προηγούμενη αναφορά (mo8_rep_AB, DUP 9) προτείνει ΔΙΑΓΡΑΦΗ της #9 αφού μεταφερθούν τα δύο προβλήματα του 541 στη lt1/353613905352436813. Αν γίνει αυτό, τα προβλήματα να μεταφερθούν με «radius $R$».

OLD:
```
with radius $\mathbb{R}$
```
NEW:
```
with radius $R$
```

OLD:
```
$(O ; \mathbb{R})$
```
NEW:
```
$(O ; R)$
```

OLD:
```
\lim _{n \rightarrow-\infty} a_n$ exists.
```
NEW:
```
\lim _{n \rightarrow+\infty} a_n$ exists. <i>[Σημ. επιμ.: στην πηγή (molympiad.net) γράφει $n \rightarrow-\infty$· αφού $n \in \mathbb{N}$, εννοείται $n \rightarrow+\infty$.]</i>
```

OLD:
```
+\frac{2022}{2022 !}\]
```
NEW:
```
+\frac{2022}{2022 !}\] <i>[Σημ. επιμ.: έτσι και στην πηγή (molympiad.net)· σύμφωνα με το μοτίβο $\frac{k}{(k+1)!}$ ο τελευταίος όρος θα ήταν $\frac{2021}{2022 !}$· το πρωτότυπο τεύχος δεν βρέθηκε.]</i>
```

OLD:
```
2007^{n 7}+1930 .\]
```
NEW:
```
2007^{n 7}+1930 .\] <i>[Σημ. επιμ.: ο εκθέτης $n 7$ είναι έτσι και στην πηγή (molympiad.net) και είναι πιθανότατα αλλοιωμένος· το πρωτότυπο τεύχος δεν βρέθηκε.]</i>
```


## mo8#14 — Ενσωματωμένο βίντεο YouTube z64BmERWJLo
FINDING: Το βίντεο είναι **ιδιωτικό** (δεν παίζει για κανέναν επισκέπτη).
Evidence: το oEmbed https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=z64BmERWJLo&format=json απαντά «Forbidden» με HTTP 403 (για σύγκριση, ένα δημόσιο βίντεο δίνει 200). Η σελίδα embed https://www.youtube.com/embed/z64BmERWJLo (με referer eisatopon.gr) δίνει `"status":"LOGIN_REQUIRED"` και `"title":{"content":"This video is private"` (ένα δημόσιο βίντεο δίνει `"status":"OK"`). Η μικρογραφία i.ytimg.com/vi/z64BmERWJLo/hqdefault.jpg δίνει 404.
Η ανάρτηση δεν έχει κείμενο: το περιεχόμενο είναι μόνο μια εικόνα base64 και το iframe (κείμενο χωρίς tags: 0 χαρακτήρες). Το βίντεο είναι λοιπόν το κύριο περιεχόμενο. **Πρόταση: DRAFT** (ή διαγραφή), εκτός αν βρεθεί δημόσιο αντίγραφο του ίδιου βίντεο. Δεν δίνω OLD/NEW.

(Χωρίς OLD/NEW.)


## mo8#16 — BMO 2020: προέλευση προβλημάτων και «Σκόπια»
FINDING: Οι προελεύσεις είναι **σωστές**. Evidence: αναφορά του αρχηγού της ομάδας του Ηνωμένου Βασιλείου, https://www.imo-register.org.uk/2020-balkan-report.pdf (pdftotext): «In fact, Q1 was set by the UK (Sam Bealing), Q2 by Albania, Q3 by Cyprus and Q4 by North Macedonia.» Οι εκφωνήσεις της ανάρτησης συμφωνούν με το επίσημο «The 2020 Balkan Mathematical Olympiad contest paper» της ίδιας αναφοράς.
- «Σκόπια» → «Βόρεια Μακεδονία»: έτσι το γράφει η επίσημη πηγή («North Macedonia»), και αυτό είναι το συνταγματικό όνομα της χώρας από το 2019.
- Π3 βήμα (2): η επίσημη διατύπωση είναι «choose k and remove at least half of the coins from each, and add to the remaining box, if labelled b_i, a number of i coins». Η ελληνική φράση «Δεδομένου ότι περίσσεψε το κουτί b_i» είναι κακή μετάφραση. Προτείνω την πιστή απόδοση παρακάτω.

OLD:
```
(Σκόπια)
```
NEW:
```
(Βόρεια Μακεδονία)
```

OLD:
```
Δεδομένου ότι περίσσεψε το κουτί \(b_i\), προσθέτουμε σε αυτό \(i\) νομίσματα.
```
NEW:
```
Στο κουτί που απομένει, αν είναι το \(b_i\), προσθέτουμε \(i\) νομίσματα.
```


## mo8#18 — Mathematics and Youth 511–522: σημειώσεις 511/8 και 513/2
FINDING: Πηγή: https://www.molympiad.net/2022/03/mym-2020.html («Mathematics and Youth Magazine Problems 2020», τεύχη 511–522). Η ανάρτηση δεν είναι μεταγραφή. Είναι παράφραση όλων των εκφωνήσεων (AI rewrite), οπότε κατά λέξη επαναφορά και των 144 θα σήμαινε ξαναγράψιμο όλης της ανάρτησης. Για να βρω πραγματικές αλλοιώσεις, σύγκρινα τους αριθμούς κάθε προβλήματος (A_numcmp.py) και διόρθωσα τα παρακάτω.
- 511/8. Η πηγή γράφει: «The line which passes through $F$ and is perpendicular to $C E$ at $N$ intersects $B I$ at $M$.» Άρα το N είναι το ίχνος της κάθετης από το F στη CE, και ο ορισμός δεν είναι ασαφής. Αριθμητικός έλεγχος (A_511_8.py) με αυτόν τον ορισμό: det(M,N,D,C) ≈ 1e-16 σε 5 τυχαία τρίγωνα (control με A στη θέση του C ≈ 0.03–0.11), δηλαδή τα M,N,D,C είναι ομοκυκλικά. Διορθώνω τη διατύπωση και αφαιρώ τη σημείωση.
- 513/2. Η πηγή έχει **το ίδιο λάθος**: «$$P=\frac{2^{2}+1}{2^{2}+3.2+4}+\frac{3^{2}+1}{3^{2}+3.3+4}+\ldots+\frac{98^{2}+1}{98^{2}+3.98+4}$$ (including 97 terms). Show that $$\frac{6}{10^{6}}<P<\frac{1}{83325}.$$». Υπολογισμός (A_513.py, ακριβή κλάσματα): άθροισμα = 87.207 (εκτός φραγμάτων), **γινόμενο = 1.19320e-05**, και «6/1e6 < prod < 1/83325: True» (1/83325 = 1.20012e-05). Το πρόβλημα είναι επομένως γινόμενο 97 παραγόντων· ο συμβολισμός «+» είναι λάθος της αγγλικής πηγής. Διορθώνω σε γινόμενο με σημείωση.
- Εκτός λίστας, ίδιος τύπος λάθους: 521/8 «EC^4». Η πηγή γράφει επίσης «EC^{4}», αλλά με EC² η ανισότητα ισχύει (A_520_521.py: min(lhs−rhs) = 7.5e-06 ≥ 0 σε 20000 τυχαία τρίγωνα· ταυτότητα ΣEX² = ΣGX² + 3EG²). Με EC⁴ το b) δεν είναι ομογενές. Διορθώνω σε EC² με σημείωση.
- Μένουν σημειώσεις επιμέλειας που δεν μπορώ να κλείσω: 517/12 και 520/12 (η ανάρτηση δίνει περίληψη· η πηγή έχει την πλήρη εκφώνηση, αλλά με λάθη: 517/12 «V, N, I collinear» ενώ ορίζεται J, 520/12 «tangent to (O) at B, which is different from B», κανονικά B_2). Πρόταση: ΚΡΑΤΗΣΗ ως έχουν ή αντικατάσταση με την εκφώνηση της πηγής συν σημείωση. 520/10: η πηγή γράφει «for any odd prime number $p$, $2019 \sum_{i=1}^{n-1} u_{i}$ is always divisble by $p$». Η απόδοση με n=p αποτυγχάνει (A_520_521.py: p=7,11,13,… αποτυγχάνουν), οπότε η υπάρχουσα σημείωση είναι σωστή → ΚΡΑΤΗΣΗ.
- Τα σχόλια «<!--SEO TITLE…-->» δεν υπάρχουν πια (μένει μόνο το <!--more-->).

OLD:
```
A line through \(F\), perpendicular
to \(CE\) at \(N\), meets \(BI\) at \(M\).

Let \(D=AN\cap BC\).

Prove that \(M,N,D,C\) are concyclic.

<div class="mym-caution">
<i><strong>Σημείωση επιμέλειας:</strong>
Ο ορισμός του \(N\) στην ηλεκτρονική
εκφώνηση είναι ασαφής.
Απαιτείται έλεγχος του πρωτοτύπου.
</i></div>
</li>
```
NEW:
```
The line through \(F\) perpendicular
to \(CE\) meets \(CE\) at \(N\) and \(BI\) at \(M\).

Let \(D=AN\cap BC\).

Prove that \(M,N,D,C\) are concyclic.
</li>
```

OLD:
```
\[
P=
\frac{2^2+1}{2^2+3\cdot2+4}
+
\frac{3^2+1}{3^2+3\cdot3+4}
+\cdots+
\frac{98^2+1}{98^2+3\cdot98+4}.
\]

Show that
\[
\frac6{10^6}\lt P
\lt\frac1{83325}.
\]

<div class="mym-caution">
<strong>Σημείωση επιμέλειας:</strong>
Τα αριθμητικά φράγματα δεν
συμφωνούν με το άθροισμα όπως
έχει μεταγραφεί.
Χρειάζεται διασταύρωση.
</div>
```
NEW:
```
\[
P=
\frac{2^2+1}{2^2+3\cdot2+4}
\cdot
\frac{3^2+1}{3^2+3\cdot3+4}
\cdots
\frac{98^2+1}{98^2+3\cdot98+4}
\]
(product of 97 factors).

Show that
\[
\frac6{10^6}\lt P
\lt\frac1{83325}.
\]

<div class="mym-caution">
<strong>Σημείωση επιμέλειας:</strong>
Η ηλεκτρονική πηγή (molympiad.net) γράφει άθροισμα·
το άθροισμα των 97 όρων είναι περίπου \(87.2\),
ενώ το γινόμενο είναι περίπου \(1.1932\cdot10^{-5}\)
και ικανοποιεί τα φράγματα. Γι’ αυτό διορθώθηκε σε γινόμενο.
</div>
```

OLD:
```
EA^2+EB^2+EC^4
\geq
GA^2+GB^2+GC^2.
\]
</p>

<div class="mym-caution">
<strong>Editorial note:</strong>
The exponent \(4\) in \(EC^4\)
may be a transcription error.
It has not been changed.
</div>
```
NEW:
```
EA^2+EB^2+EC^2
\geq
GA^2+GB^2+GC^2.
\]
</p>

<div class="mym-caution">
<strong>Σημείωση επιμέλειας:</strong>
Η ηλεκτρονική πηγή (molympiad.net) γράφει \(EC^4\)· διορθώθηκε σε \(EC^2\)
(ομοιογένεια· η ανισότητα με \(EC^2\) ελέγχθηκε αριθμητικά).
</div>
```


## mo8#21 — IMO 1999 Shortlist G4, G7
FINDING: Εκφωνήσεις από το Kalva (σύνδεσμοι S της ίδιας ανάρτησης):
- https://prase.cz/kalva/short/soln/sh99g4.html : «ABC is a triangle. The point X on the side AB is such that AX/XB = 4/5. The point Y on the segment CX is such that CY = 2 XY, and the point Z on the ray CA is such that ∠CXZ + ∠B = 180o. Also ∠XYZ = 45o. Show that the angles of ABC are determined and find the smallest angle.» (Answer: 45o, cot A = 1, cot B = 1/2, cot C = 1/3.)
- https://prase.cz/kalva/short/soln/sh99g7.html : «P is a point inside the convex quadrilateral ABCD such that PA = PC, ∠APB = ∠PAD + ∠PCD, and ∠CPD = ∠PCB + ∠PAB. Show that AB·PC = BC·PD and CD·PA = DA·PB.»
Αριθμητικός έλεγχος (A_g4g7.py):
- G4: με A=45°, B=63.4349°, C=71.5651° κατασκευάστηκε Z στην ημιευθεία CA με ∠CXZ+B=180.000000, και βγήκε «XYZ=45.000000». Η μικρότερη γωνία είναι 45°.
- G7: 177 τυχαίες κυρτές διατάξεις με τις δύο γωνιακές συνθήκες και PA=PC έδωσαν υπόλοιπα AB·PC−BC·PD και CD·PA−DA·PB ≈ 1e-15. Η εκφώνηση επαληθεύεται.
Οι αόριστες εκφωνήσεις αντικαθίστανται με τις ακριβείς (σε μορφή LaTeX).

OLD:
```
Triangle \(ABC\) contains points \(X,Y,Z\) defined by given ratios and angles.
Show that the angles of triangle \(ABC\) are uniquely determined
and find the smallest of them.
```
NEW:
```
In triangle \(ABC\), the point \(X\) on the side \(AB\) is such that \(AX/XB=4/5\).
The point \(Y\) on the segment \(CX\) is such that \(CY=2\,XY\),
and the point \(Z\) on the ray \(CA\) is such that \(\angle CXZ+\angle B=180^\circ\).
Also \(\angle XYZ=45^\circ\).
Show that the angles of triangle \(ABC\) are determined
and find the smallest angle.
```

OLD:
```
Point \(P\) lies inside quadrilateral \(ABCD\) with given angle conditions.
Prove that
```
NEW:
```
\(P\) is a point inside the convex quadrilateral \(ABCD\) such that
\(PA=PC\), \(\angle APB=\angle PAD+\angle PCD\) and \(\angle CPD=\angle PCB+\angle PAB\).
Prove that
```
