# md3 — ομάδα CD (αναρτήσεις 25–49): έλεγχος γεγονότων

Όλα τα OLD ελέγχθηκαν με python: content.count(OLD)==1 (33/33). Script: md3CD_edits.py.

## 26 — Κλάσματα με άθροισμα 3980 (ελληνικά μέσα σε math)
OLD:
```
$\textbf{γνήσιων}$
```
NEW:
```
<b>γνήσιων</b>
```
Evidence: Κανόνας: όχι ελληνικές λέξεις μέσα σε math. (Μαθηματικά σωστά: python md3CD_solve.py -> "26 792" = φ(3980)/2, υπάρχει ως επιλογή Γ.)

## 26 — Κλάσματα με άθροισμα 3980 (ελληνικά μέσα σε math)
OLD:
```
$\textbf{μη αναγώγιμα}$
```
NEW:
```
<b>μη αναγώγιμα</b>
```
Evidence: Όπως παραπάνω.

## 27 — Τρεις γωνίες (bare &lt; μέσα σε math)
OLD:
```
$0 &lt; \alpha, \beta, \theta \leq 180^\circ,$
```
NEW:
```
$0 \lt \alpha, \beta, \theta \leq 180^\circ,$
```
Evidence: Κανόνας brief: \lt αντί για «<». (Μαθηματικά: md3CD_solve.py -> "27 angles [125.0, 5.0, 65.0] 13.0" -> απάντηση ε) 13, υπάρχει στις επιλογές.)

## 33 — Τραπεζομάντηλο (τελεία αντί ερωτηματικού)
OLD:
```
ποιος είναι ο αριθμός των άδειων τετραγώνων.
```
NEW:
```
ποιος είναι ο αριθμός των άδειων τετραγώνων;
```
Evidence: Ερώτηση· το ελληνικό ερωτηματικό είναι «;». (Μαθηματικά: από την εικόνα κάθε σειρά k έχει 2k−1 τετράγωνα, χρωματιστά 2 (1 στην κάτω)· 2n−1=21 → n=11, σύνολο 121, άδεια 121−21=100 → C), υπάρχει στις επιλογές.)

## 34 — Μετατροπές (τυπογραφικό)
OLD:
```
Με βάση τις παρακάτω μετροπές:
```
NEW:
```
Με βάση τις παρακάτω μετατροπές:
```
Evidence: Τυπογραφικό «μετροπές» → «μετατροπές» (όπως και στον τίτλο «Μετατροπές»). Λύση (υπολογισμός): III 4^d=16 → d=2, a=2·4+3·2=14· IV e=0, 2b=10 → b=5 (5^0=1, 0^5=0)· V 6+3f=12 → f=2, c=f^3=8· a+b+c=27.

## 40 — Δύο ασκήσεις — άσκηση 1: χάθηκε το «\\» και τα μείον
OLD:
```
$abc=8\\ a^2b+b^2a+c^2a=73$
```
NEW:
```
$abc=8$</div><div style="text-align: center;">$a^2b+b^2a+c^2a=73$
```
Evidence: Το «\\» μέσα σε inline $...$ δεν αλλάζει γραμμή· οι δύο εξισώσεις εμφανίζονται κολλημένες. Πρωτότυπο (PhysicsForums POTW #438, 12/10/2020): "abc=8\\ a^2b+b^2a+c^2a=73\\a(b-c)^2+b(c-a)^2+c(a-b)^2=98".

## 40 — Δύο ασκήσεις — άσκηση 1: τρίτη εξίσωση χωρίς μείον
OLD:
```
$a(bc)^2+b(ca)^2+c(ab)^2=98$
```
NEW:
```
$a(b-c)^2+b(c-a)^2+c(a-b)^2=98$
```
Evidence: Πηγή (PhysicsForums POTW #438): "a(b-c)^2+b(c-a)^2+c(a-b)^2=98", απάντηση "(1, 8, 1) and (4, 1/2, 4)". sympy (md3CD_40b.py) με τη διορθωμένη εξίσωση: [{a: 1, b: 8, c: 1}, {a: 4, b: 1/2, c: 4}]. Με την εξίσωση όπως είναι στο άρθρο (md3CD_40.py) το σύστημα δίνει πολυώνυμο 9ου βαθμού 32c^9 − 3577c^7 + … χωρίς ωραίες λύσεις — σαφώς χαμένα «−».

## 40 — Δύο ασκήσεις — άσκηση 2: ψευδής ταυτότητα (χάθηκαν τα μείον)
OLD:
```
$$\left(\dfrac{a}{bc}+\dfrac{b}{ca}+\dfrac{c}{ab}\right)\left( \dfrac{bc}{a}+\dfrac{ca} {b}+\dfrac{ab}{c}\right)=9.$$
```
NEW:
```
$$\left(\dfrac{a}{b-c}+\dfrac{b}{c-a}+\dfrac{c}{a-b}\right)\left( \dfrac{b-c}{a}+\dfrac{c-a}{b}+\dfrac{a-b}{c}\right)=9.$$
```
Evidence: Όπως είναι γραμμένη, η ταυτότητα είναι ψευδής: sympy με c=−a−b δίνει 2(a²+ab+b²)³/(a²b²(a+b)²)· για (a,b,c)=(1,2,−3) η τιμή είναι 343/18 ≠ 9. Η διορθωμένη μορφή δίνει 9.000000000000002 για (1,2,−3) και (2,5,−7). Πηγή: PhysicsForums POTW #433 (8/9/2020): "Show that if $a+b+c=0$, then $\left(\dfrac{a}{b-c}+\dfrac{b}{c-a}+\dfrac{c}{a-b}\right)\left(\dfrac{b-c}{a}+\dfrac{c-a}{b}+\dfrac{a-b}{c}\right)=9$." (AoPS: Lithuanian MO 2006).

## 46 — Υπολογισμός Αθροίσματος (σπασμένο \rceil)
OLD:
```
\left\lceil \dfrac{m}{2} \right\lceil ^2
```
NEW:
```
\left\lceil \dfrac{m}{2} \right\rceil ^2
```
Evidence: Το κλείσιμο του ceiling είναι \rceil, όχι \lceil. Επίσημο HMMT February 2025 Guts #28 (hmmt-archive …/2025/feb/guts/solutions.pdf): "f(m) = f(⌊m/2⌋) + ⌈m/2⌉^2 … Answer: 341/32". Δικός μου υπολογισμός: f(1..9)=[1, 2, 5, 6, 11, 14, 21, 22, 31], άθροισμα = 341/32.

## 46 — Υπολογισμός Αθροίσματος (κενό)
OLD:
```
(όπου,$\lfloor
```
NEW:
```
(όπου $\lfloor
```
Evidence: Λείπει κενό / περιττό κόμμα πριν από τον τύπο.

## 46 — Υπολογισμός Αθροίσματος (ακριβής πηγή)
OLD:
```
Harvard MIT Math Tournament 2025 — GUTS ROUND
```
NEW:
```
Harvard-MIT Math Tournament, February 2025 — Guts Round, Problem 28
```
Evidence: hmmt-archive.s3.amazonaws.com/tournaments/2025/feb/guts/solutions.pdf: "28. [14] Let f be a function from nonnegative integers to nonnegative integers such that f (0) = 0 …".

## 39 — Bhaskaracharya — λάθος σύνδεσμος «Round2» στις λύσεις 2022-23
OLD:
```
2022-2023 BMTSC_solutions to question_paper </a><a href="https://www.bprim.org/sites/default/files/Round2_QP_BMTSC%202022-2023.pdf">Round2</a>
```
NEW:
```
2022-2023 BMTSC_solutions to question_paper </a><a href="https://www.bprim.org/sites/default/files/Round2_Solutions%20BMTSC%202022-23.pdf">Round2</a>
```
Evidence: Το δεύτερο κομμάτι του συνδέσμου «λύσεις» οδηγεί στα θέματα (Round2_QP…). Το αρχείο λύσεων Round2_Solutions%20BMTSC%202022-23.pdf απαντά 200 application/pdf 1708411 bytes.

## 39 — Bhaskaracharya — τρεις σύνδεσμοι «2015» οδηγούν στο zip λύσεων του 2016
OLD:
```
<li><a href="https://www.bprim.org/sites/default/files/BMTSC-2016-EXMS.zip">2015 Paper for reference</a></li><li><a href="https://www.bprim.org/sites/default/files/BMTSC-2016-EXMS.zip">Bhaskaracharya Mathematics Talent Search Examination 2015 Paper for reference</a></li><li><a href="https://www.bprim.org/sites/default/files/BMTSC-2016-EXMS.zip">Paper for reference</a></li>
```
NEW:
```

```
Evidence: Και τα τρία δείχνουν στο BMTSC-2016-EXMS.zip, που ήδη υπάρχει ως «Download solutions of 2016 exam». unzip -l: 17 αρχεία BMTSC-2016-EXMS-0..16.jpg, δηλαδή υλικό του 2016, όχι του 2015. Το θέμα του 2015 υπάρχει ήδη ως «Mar 2015 paper for reference».

## 39 — Bhaskaracharya — διπλός σύνδεσμος 2016
OLD:
```
<li><a href="https://www.bprim.org/sites/default/files/BMTSC-question-paper-2016.pdf">2016 Paper for reference</a></li>
```
NEW:
```

```
Evidence: md5sum: τα BMTSC-Jan-2016-question-paper.pdf και BMTSC-question-paper-2016.pdf είναι το ίδιο αρχείο (468c1d93a9fcf62ee8cb48ab813d384e). Μένει το «Jan 2016 paper for reference».

## 41 — Κανγκουρό (τυπογραφικό)
OLD:
```
τρεις ομαάδες δασκάλων
```
NEW:
```
τρεις ομάδες δασκάλων
```
Evidence: Τυπογραφικό.

## 41 — Κανγκουρό (όνομα)
OLD:
```
Peter O’Holloran
```
NEW:
```
Peter O’Halloran
```
Evidence: Wikipedia raw «Mathematical Kangaroo»: "visited their Australian colleagues Peter O’Halloran<ref>[http://www.amt.edu.au/obitpoh.html Obituary: Peter Joseph O'Halloran (1931-1994) at AMT website]</ref>". (Η σελίδα aksf.org/history γράφει «O’Holloran», αλλά η νεκρολογία του AMT δίνει O'Halloran.)

## 41 — Κανγκουρό (αριθμός χωρών)
OLD:
```
με τις συμμετέχουσες χώρες να φτάνουν τις 75 μέχρι το 2025 – αύξηση 50% από το 2010 –
```
NEW:
```
με τις συμμετέχουσες χώρες να αυξάνονται κατά 50% στη δεύτερη δεκαετία του 21ου αιώνα και να ξεπερνούν τις 75 το 2019 –
```
Evidence: aksf.org/history.xhtml: "The number of participants remained rather stable around 6 million, but the number of participating countries increased by 50% during that period." Wikipedia raw: "The number of members of the association exceeded 75 countries in 2019 and is still increasing." Καμία πηγή δεν λέει «75 μέχρι το 2025».

## 41 — Κανγκουρό (τίτλος ενότητας)
OLD:
```
Η Μελλοντική Εξέλιξη του Κανγκουρό (2011-σήμερα)
```
NEW:
```
Η Περαιτέρω Επαγγελματοποίηση του Κανγκουρό (2011-σήμερα)
```
Evidence: aksf.org/history.xhtml: "The Further Professionalization of Kangaroo (2011-present)". Η ενότητα περιγράφει γεγονότα, όχι μέλλον.

## 41 — Κανγκουρό — νέος φορέας στην Ελλάδα
OLD:
```
μπορείτε να επισκεφτείτε την επίσημη σελίδα του ελληνικού φορέα που τον διεξάγει: <a class="" data-end="5419" data-start="5369" href="http://www.kangaroo.gr/" rel="noopener" target="_new">http://www.kangaroo.gr/</a>.
```
NEW:
```
μπορείτε να επισκεφτείτε την ιστοσελίδα του νέου ελληνικού φορέα, <a href="https://www.ed-hub.gr/" rel="noopener" target="_blank">www.ed-hub.gr</a>· η Καγκουρό Ελλάς (<a href="http://www.kangaroo.gr/" rel="noopener" target="_blank">kangaroo.gr</a>) οργάνωσε τον διαγωνισμό έως το 2025.
```
Evidence: kangaroo.gr (αρχική σελίδα, ανακτήθηκε σήμερα): "Ο διαγωνισμός Καγκουρό από το 2026 θα διεξάγεται από νέο οργανισμό. Παρακαλώ δείτε την ιστοσελίδα τους: www.ed-hub.gr … Η Καγκουρό Ελλάς οργάνωσε τον διαγωνισμό για 19 χρόνια". aksf.org/countries.xhtml: "Greece (GR) Education Hub Innovations (ED-HUB) https://ed-hub.eu/". www.ed-hub.gr → 200 (ανακατεύθυνση στο ed-hub.eu/el/home-el/).

## 43 — Cambridge — «Información general» είναι πια ο τόμος Oct–Nov 2024
OLD:
```
Información general                 <a href="http://www.toomates.net/biblioteca/Cambridge.pdf">Download</a>
```
NEW:
```
Oct – Nov 2024                 <a href="http://www.toomates.net/biblioteca/Cambridge.pdf">Download</a>
```
Evidence: Το Cambridge.pdf είναι 968 σελίδες, εξώφυλλο: "CAMBRIDGE INTERNATIONAL AS & A LEVEL / Oct - Nov 2024 / … Toomates Coolección vol. 78.1".

## 43 — Cambridge — οι τόμοι 2001–2023 δεν υπάρχουν πια
OLD:
```
2001 – 2008                           <a href="http://www.toomates.net/biblioteca/CompendiumALevel1.pdf">Download</a>
```
NEW:
```
May – June 2024                           <a href="http://www.toomates.net/biblioteca/Cambridge2.pdf">Download</a>
```
Evidence: Τα CompendiumALevel1…5.pdf είναι τώρα ίδιο PDF μίας σελίδας (5365 bytes) που γράφει μόνο: "Oct - Nov 2024 http://www.toomates.net/biblioteca/Cambridge.pdf May - June 2024 …/Cambridge2.pdf Oct - Nov 2023 …/Cambridge3.pdf May - June 2023 …/Cambridge4.pdf". Τα Cambridge2/3/4.pdf απαντούν 200 application/pdf (6.4 / 7.3 / 9.6 MB).

## 43 — Cambridge
OLD:
```
2009 – 2012                           <a href="http://www.toomates.net/biblioteca/CompendiumALevel2.pdf">Download</a>
```
NEW:
```
Oct – Nov 2023                           <a href="http://www.toomates.net/biblioteca/Cambridge3.pdf">Download</a>
```
Evidence: Όπως παραπάνω.

## 43 — Cambridge
OLD:
```
2013 – 2015                           <a href="http://www.toomates.net/biblioteca/CompendiumALevel3.pdf">Download</a>
```
NEW:
```
May – June 2023                           <a href="http://www.toomates.net/biblioteca/Cambridge4.pdf">Download</a>
```
Evidence: Όπως παραπάνω.

## 43 — Cambridge
OLD:
```
<div style="text-align: justify;">2016 – 2018                           <a href="http://www.toomates.net/biblioteca/CompendiumALevel4.pdf">Download</a></div>
```
NEW:
```

```
Evidence: Όπως παραπάνω (ο σύνδεσμος οδηγεί πλέον στο ίδιο ευρετήριο 2023–2024).

## 43 — Cambridge
OLD:
```
<div style="text-align: justify;">2019 – 2023                           <a href="http://www.toomates.net/biblioteca/CompendiumALevel5.pdf">Download</a></div>
```
NEW:
```

```
Evidence: Όπως παραπάνω.

## 44 — AMC→IMO (AMC 10: τάξη)
OLD:
```
Για μαθητές μέχρι και τη Β’ Λυκείου. Περιλαμβάνει 25 ερωτήσεις πολλαπλής επιλογής με διάρκεια 75 λεπτά.
```
NEW:
```
Για μαθητές μέχρι και την Α’ Λυκείου (10η τάξη). Περιλαμβάνει 25 ερωτήσεις πολλαπλής επιλογής με διάρκεια 75 λεπτά.
```
Evidence: Wikipedia raw «American Mathematics Competitions»: "the AMC 10, for students under the age of 17.5 and in grades 10 and below"· "The AMC 10 and AMC 12 are 25 question, 75-minute multiple choice competitions". Η 10η τάξη αντιστοιχεί στην Α’ Λυκείου (το AMC 8, «grades 8 and below», αντιστοιχεί σωστά στη Β’ Γυμνασίου).

## 44 — AMC→IMO (έτος πρώτης συμμετοχής ΗΠΑ)
OLD:
```
Οι Ηνωμένες Πολιτείες συμμετέχουν από το 1975
```
NEW:
```
Οι Ηνωμένες Πολιτείες συμμετέχουν από το 1974
```
Evidence: imo-official.org/results/team/year/1974/country/USA/: "USA — IMO 1974 United States of America" (η λίστα ετών της χώρας ξεκινά από το 1974). Wikipedia raw «International Mathematical Olympiad»: πρώτη θέση των ΗΠΑ "in 1977, 1981, …".

## 44 — AMC→IMO (IMO 2025 έχει γίνει)
OLD:
```
Η διοργάνωση του 2025 θα διεξαχθεί στην Αυστραλία.
```
NEW:
```
Η διοργάνωση του 2025 διεξήχθη στο Sunshine Coast της Αυστραλίας (10–20 Ιουλίου 2025).
```
Evidence: Σελίδα των διοργανωτών στο imo-official.org: "66 2025 Australia AUS Sunshine Coast July 10 - 20 110 630". Το άρθρο γράφτηκε 3/2025, οπότε ο μελλοντικός χρόνος δεν ισχύει πια.

## 45 — Math Kangaroo (τυπογραφικό από PDF)
OLD:
```
In this paper we brie˛y explain
```
NEW:
```
In this paper we briefly explain
```
Evidence: Το «˛» είναι σπασμένη απόδοση της απολίνωσης «fl». Περίληψη ETH (σελίδα της εγγραφής): "…what Math Kangaroo is. This is followed by a representative sample…".

## 45 — Math Kangaroo (κομμένη πρόταση)
OLD:
```
suggestions about how.</div>
```
NEW:
```
suggestions about how Math Kangaroo and this type of questions may be used in Math Clubs.</div>
```
Evidence: Περίληψη στη σελίδα της εγγραφής στο ETH Research Collection: "…and suggestions about how Math Kangaroo and this type of questions may be used in Math Clubs."

## 45 — Math Kangaroo (νεκρός σύνδεσμος)
OLD:
```
href="https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/456237/2/200102-01.pdf"
```
NEW:
```
href="https://doi.org/10.3929/ethz-b-000456237"
```
Evidence: Ο παλιός σύνδεσμος bitstream δίνει πλέον σελίδα HTML 782 bytes (soft 404). Το PDF (server/api/core/bitstreams/56cd828d-…/content, 200 application/pdf) γράφει: "The Math Kangaroo Competition … Akveld, Meike; Caceres-Duque, Luis F.; Nieto Said, José H.; Sánchez Lamoneda, Rafael … Permanent link: https://doi.org/10.3929/ethz-b-000456237 … Originally published in: Espacio Matemático 1(2)". Το DOI → 200, στη σελίδα της εγγραφής.

## 30 — BMC (προαιρετικό: νέο έτος 2024-2025 στην πηγή)
OLD:
```
<a href="https://mathcircle.berkeley.edu/circle-archives/handouts/2023-2024">2023-2024</a><br />
```
NEW:
```
<a href="https://mathcircle.berkeley.edu/circle-archives/handouts/2023-2024">2023-2024</a>&nbsp; &nbsp;<a href="https://mathcircle.berkeley.edu/circle-archives/handouts/2024-2025">2024-2025</a><br />
```
Evidence: Η σελίδα mathcircle.berkeley.edu/circle-archives έχει πλέον και τα circle-archives/handouts/2024-2025 και contests/2024-2025 (και τα δύο → 200). Όλοι οι 49 υπάρχοντες σύνδεσμοι → 200. Τα κενά στους Monthly Contests (2002-03, 2004-05, 2009-10) είναι και στην πηγή.

## 30 — BMC (προαιρετικό)
OLD:
```
<a href="https://mathcircle.berkeley.edu/circle-archives/contests/2023-2024">2023-2024</a><br />
```
NEW:
```
<a href="https://mathcircle.berkeley.edu/circle-archives/contests/2023-2024">2023-2024</a>&nbsp; &nbsp;<a href="https://mathcircle.berkeley.edu/circle-archives/contests/2024-2025">2024-2025</a><br />
```
Evidence: Όπως παραπάνω.

## TITLE 43: 📚 Cambridge International AS & A Level Compendium: 2023–2024
(Οι τόμοι 2001–2023 δεν υπάρχουν πια στο toomates. Υπάρχουν μόνο Oct–Nov 2024, May–June 2024, Oct–Nov 2023, May–June 2023· βλ. τις αλλαγές στο #43.)

## TITLE 30: 🏅 Berkeley Math Circle (BMC) Archives 1998 - 2025
(Μόνο αν περάσουν οι δύο προαιρετικές αλλαγές για το 2024-2025 στο #30.)

## TITLE 32: Problem of the Week: What is the perimeter?
(Αφαιρείται το κενό πριν από το «?».)

## IMG 25
Η εικόνα περιέχει μόνο τη σειρά (και το «Find the sum»). Μεταγραφή για προσθήκη κάτω από την εικόνα:
`<p style="text-align:center;">Να βρεθεί το άθροισμα \[\frac{2^1}{4^1-1}+\frac{2^2}{4^2-1}+\frac{2^4}{4^4-1}+\frac{2^8}{4^8-1}+\cdots\]</p>`
(Δεν υπάρχει απάντηση στο άρθρο. Έλεγχος: md3CD_solve.py, μερικό άθροισμα 6 όρων = 1 − 1/18446744073709551615 → το άθροισμα είναι 1.)

## IMG 42
Η εικόνα περιέχει μόνο την εκφώνηση και το άρθρο δεν έχει καθόλου κείμενο. Μεταγραφή:
`<p>Να βρεθούν τα ψηφία $a,b,c,d,e,f,m$ ώστε $$\frac{\overline{abcdef}}{\overline{fedcba}}=\frac{9m}{9m+1}.$$</p>`
(Brute force, md3CD_42_31.py: 8 λύσεις, m=2…9: 197802/208791 (m=2), 296703/307692, 395604/406593, 494505/505494, 593406/604395, 692307/703296, 791208/802197, 890109/901098 (m=9). Αν προστεθεί λύση, να αναφέρει ότι η λύση δεν είναι μοναδική.)

## IMG 44
Η εικόνα είναι παραγμένη με AI και τα σκαλοπάτια γράφουν ακαταλαβίστικες ετικέτες («HIAQUEHL», «FISZEIANA», «PIQHLJ», «ASAMO» κ.λπ.) αντί για AMC/AIME/USAMO. Προτείνεται αντικατάσταση ή περικοπή. Δεν χρειάζεται DRAFT, γιατί το κείμενο δεν εξαρτάται από την εικόνα.

## Έλεγχος λύσεων (καμία από τις αναρτήσεις 25–49 δεν δίνει απάντηση, εκτός από τις επιλογές)
- 25: άθροισμα = 1 (βλ. IMG 25).
- 26: 792 = φ(3980)/2 → Γ) (md3CD_solve.py «26 792»).
- 27: γωνίες 125°, 5°, 65° → 12·195/180 = 13 → ε).
- 28: το αυτοκίνητο φτάνει το λεωφορείο που έφυγε 3k λεπτά νωρίτερα τη στιγμή 4,2k < 35 → k ≤ 8 → 8 λεωφορεία.
- 29: (a³−b)(b²+a²) − (b²−a²)(a³+b) = 2(a⁵ − b³) (sympy) → a=t³, b=t⁵, t⁵ ≤ 100000 → t ≤ 10 → 10 ζεύγη.
- 31: n_max = 10. Οι ίπποι στο ίδιο χρώμα δεν αλληλοεπιτίθενται ποτέ (έλεγχος: False), οπότε κάθε χρώμα έχει ≤5 → n ≤ 10. Η διάταξη με 5 ζεύγη ίππων που αλληλοεπιτίθενται επαληθεύτηκε σε όλες τις εξάδες (True).
- 32: c=3a, r=2/a, 4a=3/a → a=√3/2· το κάτω αριστερά έχει εμβαδόν ar=2 και περίμετρο 2(a+r) = 11√3/3 ≈ 6,35 cm. Η υπόδειξη του άρθρου είναι συνεπής.
- 33: 100 → C). 34: 27. 37: 4, 12, 20 → (Γ).
- 40: μετά τις διορθώσεις: (1,8,1), (4,1/2,4)· η ταυτότητα δίνει 9.
- 46: 341/32 (ταυτίζεται με την επίσημη απάντηση HMMT).

## UNVERIFIED
- 28: Ο τίτλος λέει «Καγκουρό 2017». WebSearch («Kangaroo 2017 buses airport every 3 minutes 60 minutes car 35 minutes») δεν βρήκε το πρωτότυπο. Η μαθηματική λύση (8) είναι υπολογισμένη, αλλά η πηγή και το έτος δεν επιβεβαιώθηκαν.
- 32: Senior Mathematical Challenge 1997. Δεν βρέθηκε επίσημο PDF της UKMT για να συγκριθεί η εκφώνηση. Η απάντηση δεν δίνεται στο άρθρο· η δική μου είναι 11√3/3 cm.
- 26, 27, 29, 31, 33, 34, 37: δεν αναφέρουν πηγή. Τα 26 και 33 μοιάζουν με θέματα Kangaroo/AMC, αλλά η πηγή δεν αναζητήθηκε περαιτέρω, γιατί τα κλειδιά επαληθεύονται με υπολογισμό.
- 35: Το Google Drive απαντά 200, με τίτλο αρχείου «240885242-AMC-8-2008-2009-American-Mathematics-Competition-AMC-8-Math-Club-2008-2009-132p.pdf». Το περιεχόμενο δεν ελέγχθηκε σελίδα-σελίδα. Πιθανό αντίγραφο υλικού MAA από Scribd (θέμα πνευματικών δικαιωμάτων, απλή σημείωση).
- 48: Ο σύνδεσμος uc3m → 200. Η σελίδα καλύπτει πλέον Matemáticas II έως 2024-2025 και μοντέλα 2025-2026, οπότε ο τίτλος «(2018 -2024)» είναι απλώς παλιός. Προαιρετικά: «… (2018–2025)».

## Έλεγχος συνδέσμων (curl -sL, 139 μοναδικοί, όχι εικόνες)
- Όλοι 200 με σωστό τύπο: #30 (49/49), #36 (48/48 PDF), #38 (4 PDF), #39 (18), #47 (4 PDF), #41 (aksf.org, kangaroo.gr), #48, #35.
- #49: Και τα τρία toomates (EdexcelIGCSEA/B/F.pdf) είναι κανονικά PDF: 34,2 MB / 25,6 MB / 21,1 MB, εξώφυλλα «Compendium IGCSE Mathematics A», «… B» και «Compendium Further Pure Mathematics». Η «HTML αντί για PDF» που αναφέρει το brief είναι σελίδα αναμονής anti-bot του toomates («One moment, please...», reload σε 5 s). Σε επανάληψη μετά από λίγα δευτερόλεπτα έρχεται το PDF. **Το #49 ΔΕΝ είναι DEAD.**
- #43: Το ίδιο anti-bot μοτίβο, αλλά και πραγματική αλλαγή περιεχομένου (βλ. αλλαγές 43 και TITLE 43).
- #45: Ο παλιός σύνδεσμος είναι soft 404 → αντικαθίσταται με το DOI (βλ. αλλαγή).

## DUP — δεν βρέθηκαν διπλότυπα
- 41 και 45: μόνο ίδιο θέμα. Το #41 είναι ελληνικό ιστορικό άρθρο (μετάφραση/περίληψη του aksf.org/history), ενώ το #45 είναι σύνδεσμος στο άρθρο Akveld et al. (Espacio Matemático 2020). KEEP και τα δύο.
- 38 και 47: ίδιος διαγωνισμός, διαφορετικό περιεχόμενο (θέματα/λύσεις και οδηγίες/προκήρυξη). KEEP και τα δύο.
- 43, 49, 39, 36, 30, 48: grep σε batches/*/*.json για toomates, CompendiumALevel, EdexcelIGCSE, IGCSE, Cambridge International, Bhaskaracharya/BMTSC, una.edu, mathcircle.berkeley, uc3m, «Carlos III» → καμία άλλη ανάρτηση με το ίδιο αρχείο. Τα toomates στα mo1–mo3 είναι άλλα compendia (Excalibur, OME, Balkan MO).
- Προβλήματα (grep για 3980, pi}{12}, 2x + 3y, abc=8, f(31), fedcba, ιππότ, τραπεζομάντ, «τρεις εξετάσεις»): οι εμφανίσεις σε άλλα batches είναι άσχετα προβλήματα (π.χ. a1 «abc=8» ανισότητα, b160 κυκλικό τραπεζομάντηλο). Κανένα διπλότυπο.
- Σε σχέση με την ομάδα AB του md3: δεν υπάρχει επικάλυψη θέματος.

## Λοιπές σημειώσεις (χωρίς απαραίτητη αλλαγή)
- 41: Το άρθρο γράφει άλλοτε «Κανγκουρό» και άλλοτε «Καγκουρό». Ο ελληνικός φορέας γράφει «Καγκουρό»· προτείνεται ενιαία γραφή «Καγκουρό» (και στον τίτλο). Υπάρχει επίσης ένα άδειο <p> με ~20 αλλαγές γραμμής κάτω από «Πληροφορίες για την Ελλάδα». Τα υπόλοιπα στοιχεία επιβεβαιώνονται από aksf.org/history και Wikipedia: 1978, 80%, 1990, 15/5/1991, 1993, 120.000/300.000/500.000, 1994 επτά χώρες, Στρασβούργο, 10 χώρες, 17/1/1995, Deledicq, 1996 >1 εκατ./17 χώρες/620.000, 5 κατηγορίες, 25→50 χώρες, 2→6 εκατ., Μινσκ 2009 (17η), Καζακστάν 2003, Τυνησία, Dolinar 2010, Akveld 2019. Το «Ελλάδα από το 2007» επιβεβαιώνεται από kangaroo.gr: «Η Ελλάδα άρχισε να συμμετέχει στον διαγωνισμό από τον Μάρτιο του 2007» (το aksf έχει «Greece (2006)» ως έτος ένταξης).
- 44: Τα AMC 8 (25/40′), AMC 12, AIME (15 ερωτήσεις, 000–999, 3 ώρες), USAMO (6 προβλήματα, 9 ώρες, δύο ημέρες × 4,5 ώρες) και IMO (6 μαθητές, 42 μονάδες) επιβεβαιώνονται από Wikipedia raw («The 3-hour competition consists of 15 questions … integer between 000 and 999», «Since 2002, the USAMO has been a six-question, nine-hour … over two days … four and a half hours»). Δεν αναφέρεται το USAJMO· αυτό είναι παράλειψη, όχι λάθος.
- 46: Ο ορισμός «ελάχιστος θετικός ακέραιος ≥ z» είναι αυτούσια μετάφραση του επίσημου («least positive integer greater than or equal to z»), οπότε μένει.
- 39: Η άγκυρα «2018_BMTSC </a>question_paper» είναι μισή μέσα στον σύνδεσμο· κοσμητικό.
- 47: Τα στοιχεία επιβεβαιώνονται από την προκήρυξη: «ΠΑΡΑΣΚΕΥΗ 4 ΑΠΡΙΛΙΟΥ 2025», «Ο 19ος Μαθητικός Διαγωνισμός …», «μαθητές/τριες της Ε΄ και ΣΤ΄ τάξης», ΕΜΕ / «ο μικρός Ευκλείδης», αιγίδα ΥΠΑΙΘΑ (Φ.14/ΦΔ/905/11886/Δ1/3-2-2025).
- Δεν βρέθηκαν AI artifacts (contentReference/oaicite/chatgpt). Υπάρχουν πολλά υπολείμματα data-start/data-end (#41, #49), που είναι αβλαβή.

## DESC
- 25: Πρόβλημα: να βρεθεί το άθροισμα της άπειρης σειράς 2/(4−1) + 4/(16−1) + 16/(256−1) + … με εκθέτες δυνάμεις του 2.
- 26: Πόσα από τα κλάσματα 1/3979, 2/3978, …, 3979/1 είναι γνήσια και μη αναγώγιμα; Ερώτηση πολλαπλής επιλογής με πέντε απαντήσεις.
- 27: Οι ρίζες μιας κυβικής εξίσωσης με συντελεστή tan(π/12) είναι εφαπτομένες τριών γωνιών· ζητείται η τιμή του 12(α+β+θ)/π.
- 28: Πρόβλημα Καγκουρό: λεωφορεία φεύγουν κάθε 3 λεπτά και κάνουν 60 λεπτά, ένα αυτοκίνητο κάνει 35· πόσα λεωφορεία προσπερνά;
- 29: Πόσα ζεύγη θετικών ακεραίων a, b ≤ 100000 ικανοποιούν την εξίσωση (a³−b)/(a³+b) = (b²−a²)/(b²+a²);
- 30: Σύνδεσμοι στο αρχείο του Berkeley Math Circle: φυλλάδια συναντήσεων από το 1998 και μηνιαίοι διαγωνισμοί ανά σχολικό έτος.
- 31: Σε σκακιέρα 8×8 τοποθετούνται ίπποι ώστε σε κάθε εξάδα δύο να αλληλοεπιτίθενται· ποιος είναι ο μέγιστος αριθμός ίππων;
- 32: Πρόβλημα από το Senior Mathematical Challenge 1997: τετράγωνο χωρισμένο σε εννέα ορθογώνια, ζητείται η περίμετρος του κάτω αριστερά.
- 33: Τραπεζομάντηλο με τετράγωνα μοτίβα κρέμεται τριγωνικά· τα πλαϊνά 21 είναι χρωματιστά, πόσα είναι τα άδεια τετράγωνα;
- 34: Άσκηση με αλυσίδες μετατροπών (x, y) → x^y → y^x → 2x+3y· από τα δεδομένα ζητείται το άθροισμα a+b+c.
- 35: Ενσωματωμένο PDF με το υλικό «AMC 8 Math Club 2008–2009» του American Mathematics Competition, με κουμπί για άνοιγμα σε νέα καρτέλα.
- 36: Γραπτά θέματα του διαγωνισμού του University of North Alabama σε Geometry, Algebra II και Comprehensive από το 2014 έως το 2025, με απαντήσεις.
- 37: Μια μαθήτρια έχει γράψει τρία διαγωνίσματα· από τρεις πιθανούς μέσους όρους μετά το τέταρτο ζητούνται οι τρεις πρώτοι βαθμοί.
- 38: Θέματα και λύσεις του 19ου διαγωνισμού «Παιχνίδι και Μαθηματικά» της ΕΜΕ (4 Απριλίου 2025) για την Ε΄ και τη ΣΤ΄ Δημοτικού.
- 39: Θέματα, λύσεις και ασκήσεις αναφοράς του διαγωνισμού Bhaskaracharya Mathematics Talent Search (BMTSC) από το 2015 έως το 2024-25.
- 40: Δύο ασκήσεις για διαγωνισμούς: σύστημα με abc=8 για πραγματικές τριάδες και ταυτότητα με κλάσματα όταν a+b+c=0.
- 41: Η ιστορία του διαγωνισμού Καγκουρό από την Αυστραλία και τη Γαλλία ως τον διεθνή θεσμό Kangourou Sans Frontières και τη συμμετοχή της Ελλάδας.
- 42: Γρίφος σε εικόνα: να βρεθούν τα ψηφία ώστε ο εξαψήφιος abcdef προς τον αντεστραμμένο fedcba να ισούται με 9m/(9m+1).
- 43: Συλλογές θεμάτων Cambridge International AS & A Level Mathematics από το toomates, για μελέτη και εξάσκηση.
- 44: Η διαδρομή των μαθηματικών διαγωνισμών των ΗΠΑ: AMC 8/10/12, AIME, USAMO και MOP έως την ομάδα της Διεθνούς Μαθηματικής Ολυμπιάδας.
- 45: Σύνδεσμος στο άρθρο «The Math Kangaroo Competition», που εξηγεί τον διαγωνισμό με δείγματα θεμάτων και στατιστικά στοιχεία.
- 46: Πρόβλημα HMMT 2025: f(0)=0 και f(m)=f(⌊m/2⌋)+⌈m/2⌉²· ζητείται το άθροισμα των f(k)/(k(k+1)) για k=1 έως 31.
- 47: Οδηγίες, προκήρυξη, αιγίδα ΥΠΑΙΘΑ και δήλωση γονικής συναίνεσης για τον 19ο διαγωνισμό «Παιχνίδι και Μαθηματικά» της 4ης Απριλίου 2025.
- 48: Σύνδεσμος στη σελίδα του Universidad Carlos III de Madrid με εξετάσεις Matemáticas II (EvAU) από το 2018 και μετά.
- 49: Τι είναι το Pearson Edexcel IGCSE, με τρεις συλλογές θεμάτων και λύσεων: IGCSE Mathematics A, Mathematics B και Further Pure Mathematics.
