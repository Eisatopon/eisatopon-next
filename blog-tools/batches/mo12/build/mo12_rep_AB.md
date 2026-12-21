# mo12 — group AB (indices 0–24)

What I checked and how. I read the HTML ('content') of all 25 posts and looked at every image in mo12i/ for indices 0–24, including image 01 (the final-ranking table) and both images of #18. For #8 (123 photos) I checked the source page.
- **Results** (#0, #1, #4, #5): mo12AB_t4.py parses the 123 rows of the #4 table and compares them with the official PDF https://bmo2012.tubitak.gov.tr/sites/default/files/Official_Results_Of_BMO2012.pdf (curl 200, pdftotext). Rank, P1–P4, total and medal agree on all 123 rows. The only name differences are PDF extraction artefacts (Ć→D). The cutoffs 39/30/20 in #5 match the table. The sums in the two tables of #1 are correct, and the image 01 arithmetic (Αρχιμήδης+Προκριματικός=Σύνολο, +BMO=Τελικός) is correct on every row. The top six of image 01 (Λώλας, Μουσάτοβ, Τσαμπασίδης, Δημάκης, Σκιαδόπουλος, Τσίνας) are exactly the Greek team at IMO 2012 according to imo-official results/individual/country/HEL. Mousatov won bronze at IMO 2011 (imo-official). IMO 2011 was in Amsterdam and IMO 2012 (the 53rd) in Mar del Plata, Argentina (Wikipedia raw List_of_International_Mathematical_Olympiads). The leaders Μπόλης and Κοντοκώστας are confirmed by the hms.gr Greece_medal_BMO.pdf.
- **Math** (mo12AB_math.py, mo12AB_math13.py): #3 (random sampling, minimum ratio 1 at a=b=c), #6 (exhaustive search: minimum a=5), #9/#21 (sampling, minimum difference about 0), #11 (BFS for N=8, 12, 16: the sum W+2G+3R mod 4 is invariant; 3-ball states are only (2,1,0) and (0,1,2); a single ball is never reached), #19 (sympy: (1/3,3,3) and (2,−2,−2)). For #13 I checked the claims that can be computed: 367.4 (factor x²−3x+1, roots reciprocal), 368.1 (n=91), 369.3, 373.3, 374.1, 375.3, 376.1, 376.2, 377.6 (49, 77, 91; 100 numbers), 378.1. All are consistent. #18: I checked every step of the two images by hand and found no error.
- **Links**: curl -L -A "eisatopon-image-research/1.0" on every external link. box.com: www.box.com/s/… → 403, but app.box.com/s/… → 200 with the file name in the page, so it is a bot block and the files are alive. I also checked telemath.gr (now a placeholder page), the 41 imo-official PDFs (all 200), Drive (#2 → 200 MedMO99.pdf; #24 → Google sign-in page) and the bmo2012 links.
- **Text**: a python scan for Greek/Latin mixing, Greek «ΙΜΟ», AI leftovers and the title rules.
- **Duplicates**: I grepped all batches (titles and content) for the distinctive strings of each post.
- **OLD blocks**: every OLD satisfies content.count(OLD)==1, and the fixes of each post apply in the order listed (mo12AB_mkrep.py, assert).

## 0 — Τίτλος/alt: λατινικό O
OLD:
```
alt="▪ O 17χρονος
```
NEW:
```
alt="▪ Ο 17χρονος
```
Evidence: Το πρώτο γράμμα είναι το λατινικό O (U+004F)· python: ord=79. Ελληνικό Ο = U+039F.

## 0 — Τονισμός κεφαλαίου
OLD:
```
Εναν μήνα
```
NEW:
```
Έναν μήνα
```
Evidence: Ορθογραφία: τα κεφαλαία φωνήεντα τονίζονται (Έναν).

## 0 — Τονισμός κεφαλαίου
OLD:
```
Οπως και
```
NEW:
```
Όπως και
```
Evidence: Ορθογραφία (Όπως).

## 0 — Τονισμός κεφαλαίου
OLD:
```
στο Αμστερνταμ
```
NEW:
```
στο Άμστερνταμ
```
Evidence: Ορθογραφία (Άμστερνταμ). Η ΔΜΟ 2011 έγινε στο Άμστερνταμ: Wikipedia raw List_of_International_Mathematical_Olympiads: «|align=right|52&nbsp; !scope=row|{{flagicon|Netherlands}} [[Amsterdam]] |align=center|2011».

## 0 — Τονισμός κεφαλαίου
OLD:
```
της Ενωσης
```
NEW:
```
της Ένωσης
```
Evidence: Ορθογραφία (Ένωσης).

## 0 — Τονισμός κεφαλαίου
OLD:
```
Ελληνας με
```
NEW:
```
Έλληνας με
```
Evidence: Ορθογραφία (Έλληνας).

## 0 — Λάθος: δεν ήταν η πρώτη φορά με δύο χρυσά
OLD:
```
για πρώτη φορά στην ιστορία του θεσμού αυτού δύο χρυσά μετάλλια
```
NEW:
```
δύο χρυσά μετάλλια, όπως είχε συμβεί μόνο μία φορά στο παρελθόν (το 1987)
```
Evidence: hms.gr «Η Ελλάδα στις Βαλκανικές Μαθηματικές Ολυμπιάδες 1984–2025» (https://hms.gr/wp-content/uploads/2025/07/Greece_medal_BMO.pdf), pdftotext, γραμμή 1987: «2 … Γ. Ιβρισιμιτζής, Χ. Σαμβάκης» στη στήλη ΧΡΥΣΑ (2 χρυσά το 1987, Αθήνα)· γραμμή 2012: «2 Α. Μουσάτοβ, Π. Λώλας … Θ. Μπόλης, Δ. Κοντοκώστας». Άρα το 2012 δεν ήταν η πρώτη φορά. Στον ίδιο πίνακα κάθε άλλη χρονιά από το 1984 ως το 2011 έχει 0 ή 1 χρυσό (1999: δεν συμμετείχε), άρα το 1987 είναι η μόνη προηγούμενη φορά με δύο χρυσά.

## 0 — Γραμματική
OLD:
```
εύφημο μνεία
```
NEW:
```
εύφημη μνεία
```
Evidence: Το «μνεία» είναι θηλυκό: «εύφημη μνεία» (όπως γράφει και το #5).

## 0 — Νεκρός σύνδεσμος πηγής
OLD:
```
<a href="http://trelokouneli/">trelokouneli</a>
```
NEW:
```
«Espresso της Κυριακής», μέσω <a href="https://trelokouneli.gr/">trelokouneli.gr</a>
```
Evidence: Το href «http://trelokouneli/» δεν έχει domain (curl: 000, το όνομα δεν επιλύεται). curl -L https://trelokouneli.gr/ → 200 (<title>TreloKouneli.gr). Το ίδιο το άρθρο κατονομάζει ως πηγή την «Espresso της Κυριακής». Δεν βρέθηκε η συγκεκριμένη σελίδα του άρθρου: η αναζήτηση του trelokouneli.gr για «Μουσάτοβ» λέει «No results were found» και το WebSearch δεν έδωσε αποτέλεσμα. Γι' αυτό ο σύνδεσμος δείχνει στην αρχική σελίδα.

## 1 — Λείπει κενό
OLD:
```
ΑΝΑΠΛΗΡΩΜΑΤΙΚΗΣΕΛΛΗΝΙΚΗΣ
```
NEW:
```
ΑΝΑΠΛΗΡΩΜΑΤΙΚΗΣ ΕΛΛΗΝΙΚΗΣ
```
Evidence: Δύο λέξεις κολλημένες.

## 1 — Τελεία συντομογραφίας
OLD:
```
Δ.Μ.Ο,
```
NEW:
```
Δ.Μ.Ο.,
```
Evidence: Συντομογραφία Δ.Μ.Ο. (λείπει η τελευταία τελεία).

## 2 — «2 - nd» → «2nd»
OLD:
```
<strong>2 - nd Mediterranean
```
NEW:
```
<strong>2nd Mediterranean
```
Evidence: Το συνδεδεμένο PDF (Drive MedMO99.pdf, curl 200, pdftotext γραμμή 1): «2-nd Mediterranean Mathematical Competition 1999». Η σωστή αγγλική γραφή είναι «2nd».

## 3 — Λατινικό N
OLD:
```
Nα αποδειχθεί
```
NEW:
```
Να αποδειχθεί
```
Evidence: Το «N» είναι λατινικό (U+004E).

## 3 — Όνομα προτείνοντος
OLD:
```
Jose Luis-Diaz Barrero
```
NEW:
```
José Luis Díaz-Barrero
```
Evidence: Crossref API (query.author=Diaz-Barrero): given «Jose L.», family «Diaz-Barrero». Το παυλάκι μπαίνει ανάμεσα στα δύο επώνυμα (Díaz-Barrero), όχι μετά το «Luis». mo12AB_math.py: 200.000 τυχαία δείγματα με a+b+c=1 δίνουν ελάχιστο L/R = 1.0000000000 (ισότητα στο a=b=c=1/3), άρα η ανισότητα στέκει.

## 4 — Νεκρός σύνδεσμος στην κεφαλίδα του πίνακα
OLD:
```
<a href="http://bmo2012.tubitak.gov.tr/results" style="color: white; text-decoration: none;">Rank</a>
```
NEW:
```
Rank
```
Evidence: curl -L http://bmo2012.tubitak.gov.tr/results → 404 (και το results%3Dcode → 404). Είναι σύνδεσμοι ταξινόμησης που αντιγράφηκαν από την παλιά σελίδα. Ο κύριος σύνδεσμος (Official_Results_Of_BMO2012.pdf) δουλεύει (200).

## 4 — Νεκρός σύνδεσμος στην κεφαλίδα του πίνακα
OLD:
```
<a href="http://bmo2012.tubitak.gov.tr/results%3Dcode" style="color: white; text-decoration: none;">Code</a>
```
NEW:
```
Code
```
Evidence: curl -L http://bmo2012.tubitak.gov.tr/results → 404 (και το results%3Dcode → 404). Είναι σύνδεσμοι ταξινόμησης που αντιγράφηκαν από την παλιά σελίδα. Ο κύριος σύνδεσμος (Official_Results_Of_BMO2012.pdf) δουλεύει (200).

## 4 — Νεκρός σύνδεσμος στην κεφαλίδα του πίνακα
OLD:
```
<a href="http://bmo2012.tubitak.gov.tr/results" style="color: white; text-decoration: none;">∑</a>
```
NEW:
```
∑
```
Evidence: curl -L http://bmo2012.tubitak.gov.tr/results → 404 (και το results%3Dcode → 404). Είναι σύνδεσμοι ταξινόμησης που αντιγράφηκαν από την παλιά σελίδα. Ο κύριος σύνδεσμος (Official_Results_Of_BMO2012.pdf) δουλεύει (200).

## 5 — Ενιαία γραφή επωνύμου
OLD:
```
Αλέξανδρος Μουσάτοφ
```
NEW:
```
Αλέξανδρος Μουσάτοβ
```
Evidence: Η ΕΜΕ γράφει «Α. Μουσάτοβ» (hms.gr Greece_medal_BMO.pdf, γραμμή 2012), όπως και τα #0 και #1.

## 6 — Μεταβλητές εκτός math
OLD:
```
όπου a φυσικός αριθμός και b, c ακέραιοι. Αν η εξίσωση f(x) = 0
```
NEW:
```
όπου $a$ φυσικός αριθμός και $b, c$ ακέραιοι. Αν η εξίσωση $f(x) = 0$
```
Evidence: Οι μεταβλητές γράφονται σε math με τα $ $ που χρησιμοποιεί ήδη η ανάρτηση.

## 6 — Γραμματική
OLD:
```
να υπολογίσετε την ελάχιστης τιμής του φυσικούς αριθμού a.
```
NEW:
```
να υπολογίσετε την ελάχιστη τιμή του φυσικού αριθμού $a$.
```
Evidence: «την ελάχιστης τιμής του φυσικούς» είναι λάθος πτώσεις. mo12AB_math.py (εξαντλητικός έλεγχος για a ≤ 9): το πρώτο a είναι το 5, με 5x²−5x+1 και ρίζες 0.2764 και 0.7236. Το ίδιο λέει και η kalva (prase.cz/kalva/putnam/psoln/psol673.html): «Answer: n = 5 with equation 5x² - 5x + 1».

## 6 — Πηγή: πρόκειται για το Putnam 1967 A3
OLD:
```
Πανενωσιακές Μαθηματικές Ολυμπιάδες Ε.Σ.Σ.Δ.</span>
```
NEW:
```
Πανενωσιακές Μαθηματικές Ολυμπιάδες Ε.Σ.Σ.Δ. (επίσης 28th Putnam 1967, A3)</span>
```
Evidence: kalva psol673: «28th Putnam 1967 Problem A3 Find the smallest positive integer n such that we can find a polynomial nx² + ax + b with integer coefficients and two distinct roots in the interval (0, 1).» Η προέλευση από τις Πανενωσιακές δεν επιβεβαιώθηκε (βλ. UNVERIFIED).

## 7 — Σύνδεσμος box.com (403 στο www)
OLD:
```
http://www.box.com/s/080a20249a3a25ca9ded
```
NEW:
```
https://app.box.com/s/080a20249a3a25ca9ded
```
Evidence: curl -L -A eisatopon-image-research/1.0: το www.box.com/s/080a20249a3a25ca9ded δίνει 403 (μπλοκάρισμα bot). Το https://app.box.com/s/080a20249a3a25ca9ded δίνει 200 και η σελίδα περιέχει «"name":"Geometric Inequalities Marathon - The First 100 Problems and Solutions.pdf"», άρα το αρχείο υπάρχει.

## 8 — Πλεονασμός και ελληνικά γράμματα στο «ΙΜΟ»
OLD:
```
Διεθνή Μαθηματική Ολυμπιάδα Μαθηματικών (ΙΜΟ) 1995
```
NEW:
```
Διεθνή Μαθηματική Ολυμπιάδα (IMO) 1995
```
Evidence: Το «Μαθηματική Ολυμπιάδα Μαθηματικών» είναι πλεονασμός. Το «ΙΜΟ» είναι γραμμένο με ελληνικά Ι, Μ, Ο (python scan), ενώ το ακρωνύμιο είναι λατινικό. Οι φωτογραφίες είναι από το «IMO95 Picture Gallery» (https://www.math.mun.ca/~bshawyer/ → 200, κείμενο: «International Mathematical Olympiad IMO95 Picture Gallery»).

## 12 — Λατινικό M
OLD:
```
των Mαθηματικών
```
NEW:
```
των Μαθηματικών
```
Evidence: Το «M» είναι λατινικό (U+004D).

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
A B^{\prime}=c .$ Denote
```
NEW:
```
A B=c .$ Denote
```
Evidence: Οι πλευρές ορίζονται ως BC=a, CA=b, άρα η τρίτη είναι AB=c· το «A B^{\prime}» είναι λάθος μεταγραφής.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
\left(Q_{1}\right),\left(O_{2}\right)
```
NEW:
```
\left(O_{1}\right),\left(O_{2}\right)
```
Evidence: Παρακάτω χρησιμοποιείται «\mathcal{P}_{A/\left(O_{1}\right)}», άρα ο κύκλος είναι ο (O_1).

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
\left(26^{32008}\right)^{2}
```
NEW:
```
\left(26^{3^{2008}}\right)^{2}
```
Evidence: Με a=26^{3^{2008}}, η f(x)=ax δίνει f(f(x))+f(x)=(a+a²)x, που ταιριάζει με τον πρώτο όρο 26^{3^{2008}}. Το «32008» είναι χαμένος εκθέτης (sympy: (a*(a*x))+a*x = (a**2+a)*x).

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
\dfrac{z}{d-14}+\dfrac{1}{d-10}
```
NEW:
```
\dfrac{z}{d-14}+\dfrac{t}{d-10}
```
Evidence: Στις τρεις πρώτες εξισώσεις ο τέταρτος όρος είναι t/(·−10). Στην τέταρτη το «1» είναι λάθος αντί για t.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
\left(a_{n}\right)$ (n=0,1, \ldots)$ converges
```
NEW:
```
\left(a_{n}\right)$ $(n=0,1, \ldots)$ converges
```
Evidence: Λείπει το άνοιγμα του $, οπότε το (n=0,1,\ldots) αποδίδεται χωρίς math.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Given a function $f: \mathrm{N} \rightarrow \mathrm{N}$
```
NEW:
```
Given a function $f: \mathbb{N} \rightarrow \mathbb{N}$
```
Evidence: Αμέσως μετά γράφει $n \in \mathbb{N}$. Ενιαίος συμβολισμός.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
m \in f(\mathrm{N})
```
NEW:
```
m \in f(\mathbb{N})
```
Evidence: Όπως παραπάνω.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
a_{2 \times 13}
```
NEW:
```
a_{2003}
```
Evidence: Η ακολουθία είναι a_{2003}>…>a_1 με a_1=2003. Το διάστημα είναι (2003; a_{2003}). Το «2 \times 13» είναι λάθος OCR του «2003».

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
\min _{1 \leq \leq j \leq n}
```
NEW:
```
\min _{1 \leq i \lt j \leq n}
```
Evidence: Λείπει ο δείκτης i (η παράσταση έχει |a_j−a_i|). Το \lt αποφεύγει το «<» μέσα σε HTML.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
\max \{|a-b|, b-c|,| c-a \mid\}
```
NEW:
```
\max \{|a-b|,|b-c|,|c-a|\}
```
Evidence: Σπασμένες απόλυτες τιμές στο max{|a−b|,|b−c|,|c−a|}.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
f_{4}(x)=f(f f(f(x)))
```
NEW:
```
f_{4}(x)=f(f(f(f(x))))
```
Evidence: f_4 είναι η τετραπλή σύνθεση· λείπει παρένθεση.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
$(n=0.1,2, \ldots)$
```
NEW:
```
$(n=0,1,2, \ldots)$
```
Evidence: Τελεία αντί για κόμμα.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
triple of distinct intergers $a_{1}$
```
NEW:
```
triple of distinct integers $a_{1}$
```
Evidence: Ορθογραφία (integers).

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Find all pairs of intergers $x$, $y$
```
NEW:
```
Find all pairs of integers $x$, $y$
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
are positive intergers which are greater than $2$
```
NEW:
```
are positive integers which are greater than $2$
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Find all intergers $x, y, z, t$
```
NEW:
```
Find all integers $x, y, z, t$
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Find the interger part of
```
NEW:
```
Find the integer part of
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
is $a$ multiple of $a^{n}+n$ for every postive integer
```
NEW:
```
is a multiple of $a^{n}+n$ for every positive integer
```
Evidence: Το «a» εδώ είναι το αγγλικό άρθρο, όχι η μεταβλητή. Και «postive» → «positive».

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
meet at $H$ Denote by
```
NEW:
```
meet at $H$. Denote by
```
Evidence: Λείπει τελεία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
the othocenters of
```
NEW:
```
the orthocenters of
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
the anglebisector and the altitude
```
NEW:
```
the angle bisector and the altitude
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
the median throught vertex
```
NEW:
```
the median through vertex
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Solve the quation
```
NEW:
```
Solve the equation
```
Evidence: Ορθογραφία.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
When does equality occur?.</li></ol>
```
NEW:
```
When does equality occur?</li></ol>
```
Evidence: Διπλό σημείο στίξης.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
When does equality hold? $?$
```
NEW:
```
When does equality hold?
```
Evidence: Περιττό «$?$».

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
be a cubic whose side is a.
```
NEW:
```
be a cube whose side is $a$.
```
Evidence: «cubic» → «cube». Η μεταβλητή a μπαίνει σε math.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Let $S$ be denote the set
```
NEW:
```
Let $S$ denote the set
```
Evidence: Γραμματική.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Let $s$ be denote the sum
```
NEW:
```
Let $s$ denote the sum
```
Evidence: Γραμματική.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Rewritten $a$ to the base $b,$ prove that the resulting contains
```
NEW:
```
Writing $a$ in base $b,$ prove that the result contains
```
Evidence: Γραμματική.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
the circumcircles's radius of the opposite faces
```
NEW:
```
the circumradii of the opposite faces
```
Evidence: Γραμματική (circumradii).

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
Prove the equality $$\frac{a}{b^{k}}
```
NEW:
```
Prove the inequality $$\frac{a}{b^{k}}
```
Evidence: Η σχέση έχει ≥, άρα είναι ανισότητα.

## 13 — Mathematics and Youth 2008: διόρθωση
OLD:
```
When does equality holds?
```
NEW:
```
When does equality hold?
```
Evidence: Γραμματική.

## 14 — Σύνδεσμος box.com (403 στο www)
OLD:
```
http://www.box.com/s/1lag8rk9d5o1mh9kzlam
```
NEW:
```
https://app.box.com/s/1lag8rk9d5o1mh9kzlam
```
Evidence: curl -L -A eisatopon-image-research/1.0: το www.box.com/s/1lag8rk9d5o1mh9kzlam δίνει 403 (μπλοκάρισμα bot). Το https://app.box.com/s/1lag8rk9d5o1mh9kzlam δίνει 200 και η σελίδα περιέχει «"name":"Five hundred mathematical challenges  (MAA, 1995).djvu"», άρα το αρχείο υπάρχει.

## 15 — Σύνδεσμος box.com (403 στο www)
OLD:
```
http://www.box.com/s/dfd6nqiadhkybp974jqb
```
NEW:
```
https://app.box.com/s/dfd6nqiadhkybp974jqb
```
Evidence: curl -L -A eisatopon-image-research/1.0: το www.box.com/s/dfd6nqiadhkybp974jqb δίνει 403 (μπλοκάρισμα bot). Το https://app.box.com/s/dfd6nqiadhkybp974jqb δίνει 200 και η σελίδα περιέχει «"name":"Australian Mathematical Olympiads 1979-1995.djvu"», άρα το αρχείο υπάρχει.

## 16 — Σύνδεσμος box.com (403 στο www)
OLD:
```
http://www.box.com/s/0xrx3nb27urgd44jfagy
```
NEW:
```
https://app.box.com/s/0xrx3nb27urgd44jfagy
```
Evidence: curl -L -A eisatopon-image-research/1.0: το www.box.com/s/0xrx3nb27urgd44jfagy δίνει 403 (μπλοκάρισμα bot). Το https://app.box.com/s/0xrx3nb27urgd44jfagy δίνει 200 και η σελίδα περιέχει «"name":"IMO ShortList Problems 1959-2009 (xoris_1_sel).pdf"», άρα το αρχείο υπάρχει.

## 17 — Πηγή μετά την αλλαγή συνδέσμων
OLD:
```
Πηγή: <a href="http://telemath.gr/">telemath.gr</a>
```
NEW:
```
Εκφωνήσεις (αγγλικά): <a href="https://www.imo-official.org/problems/">imo-official.org</a>
```
Evidence: Το telemath.gr είναι πλέον σελίδα-πρότυπο: η αρχική (200) έχει μόνο href="https://www.domain.gr" και mailto:info@mydomain.com, και όλα τα 41 imo_exercises.php?year=… δίνουν 404. Η https://www.imo-official.org/problems/ → 200. Βλ. LINKS 17.

## 18 — Ακριβής πηγή του άρθρου
OLD:
```
<span style="color: #0b5394;">Περιοδικό Excalibur</span>
```
NEW:
```
<a href="https://www.math.ust.hk/excalibur/v14_n1.pdf" style="color: #0b5394;">Cao Minh Quang, «A Nice Identity», Mathematical Excalibur, τόμ. 14, αρ. 1 (Μάρτιος–Απρίλιος 2009)</a>
```
Evidence: curl https://www.math.ust.hk/excalibur/v14_n1.pdf → 200 application/pdf. pdftotext: «Volume 14, Number 1 … March - April, 2009 / A Nice Identity / Cao Minh Quang / Nguyen Binh Khiem High School, Vinh Long … There are many methods to prove inequalities.» Είναι το ίδιο κείμενο με τις εικόνες. Οι εικόνες σταματούν στο «Next, we will show some nice trigonometric inequalities…», οπότε το PDF δίνει και τη συνέχεια.

## 19 — Ακριβής πηγή
OLD:
```
BMO Round 1 - 2009
```
NEW:
```
BMO Round 1, 2008/09 (4 Δεκεμβρίου 2008), Πρόβλημα 2
```
Evidence: https://bmos.ukmt.org.uk/home/bmo1-2009.pdf (200), pdftotext: «2008/9 British Mathematical Olympiad Round 1: Thursday, 4 December 2008 … 2. Find all real values of x, y and z such that (x + 1)yz = 12, (y + 1)zx = 4 and (z + 1)xy = 4.» Με sympy (mo12AB_math.py) οι λύσεις είναι (1/3, 3, 3) και (2, −2, −2).

## 20 — Λατινικό K
OLD:
```
Kυριακή 29 Απριλίου 2012
```
NEW:
```
Κυριακή 29 Απριλίου 2012
```
Evidence: Το «K» είναι λατινικό (U+004B). Η 29/4/2012 ήταν όντως Κυριακή (python datetime: Sunday).

## 23 — Παλιό domain box.net
OLD:
```
http://www.box.net/shared/2mqq1rfjqd8lkre7m4u2
```
NEW:
```
https://app.box.com/s/2mqq1rfjqd8lkre7m4u2
```
Evidence: curl -L: ανακατευθύνει στο https://app.box.com/s/2mqq1rfjqd8lkre7m4u2 (200), «"name":"mosptests.pdf"». Η αλλαγή είναι προαιρετική.

## LINKS 17
The 41 telemath.gr links (imo_exercises.php?year=Y) give 404, and telemath.gr is now an empty template page. Replace each
`http://www.telemath.gr/mathematical_competitions/international_mathematical_olympiads/subjects/imo_exercises.php?year=Y`
with
`https://www.imo-official.org/assets/documents/problems/Y/Y_eng.pdf`
for Y = 1959–1979 and 1981–2000 (41 links, each appears once). curl -L: all 41 PDFs → 200 (application/pdf). There is no Greek version (_hel.pdf → 404). In the same post, replace the 41 «ΙΜΟ» written with Greek letters (Ι U+0399, Μ U+039C, Ο U+039F) with the Latin «IMO» (python count: 41, all in link texts). Apply after the #17 OLD/NEW fix above.

## LINKS (no change needed)
- #2 Drive 0B1wl0ZTW2zvOdmVmdWFuZnpIb2M → 200 (MedMO99.pdf).
- #4 Official_Results_Of_BMO2012.pdf → 200.
- #12 scribd 63961432 → 200 (redirect to /document/63961432/Bulgaria1995-2001).
- #8: the 123 images on www.math.mun.ca → 200 (http→https redirect).

## DEAD 10
http://www-ma3.upc.es/users/diaz/doc/proposals-imo-10.pdf: the host does not resolve (curl 000). I found no other copy (WebSearch «proposals-imo-10» / «Proposals IMO 2010 Díaz-Barrero»: only the official IMO 2010 problems and the shortlist came up). Without the file the post has no content (one title and an image «Problems»). Suggest deleting it or repointing to something the owner chooses.

## DEAD 24
The Drive link (docs viewer srcid=0Byhhmk4XvE-jNmU5OTBlZmYtZDIyZC00NTAyLWEwZTItZTQ1ZjBhZTU4ZDlj) → /file/d/<id>/view gives 401, and uc?export=download gives «Google Drive: Sign-in». The file is not public. The book is commercial (P. Boyvalenkov, E. Kolev, O. Mushkarov, N. Nikolov, GIL Publishing House, 2007: math.bas.bg pres_pmt_eng.pdf, ref. [3]; listing at https://librarie.net/p/462936/bulgarian-mathematical-competitions-2003-2006 → 200). I found no free copy. Options: delete the post, or turn it into a book-information post linking to the listing.

## DRAFT 22
The post (Mathematics and Youth, Issues 403–414) is AI-processed text with leftovers that cannot be fixed with small edits:
- AI artifacts: «as preserved in the supplied electronic text» (παρεχόμενο ηλεκτρονικό κείμενο), «in the supplied transcription», «Editorial note: … incomplete in the supplied text» (7 notes).
- Issue 406 is empty («Δεν περιλαμβάνονται εκφωνήσεις»).
- Incomplete or wrong statements:
  - 403.4 as written is false: a=0.01, b=c=d=0.33, x=1, y=z=t=0 gives LHS 0.01 < 54abcd ≈ 0.0194.
  - 407.8 («isosceles configuration»).
  - 408.9 (the operations are missing).
  - 408.10 («coefficients not clearly specified»).
  - 413.6 («using the intersection specified in the original construction»).
  - 414.1 (the right-hand side is unclear).
  - 414.9 (the construction of \(A_1B_1C_1\) is missing).
- The system of 407.6 is copied word for word as 411.7.

I found no original source to restore the text (WebSearch «"Mathematics and Youth" "Issue 403"» found nothing). Suggest DRAFT until the statements are restored from the magazine, or deleting the broken items, the notes and the Issue 406 section.

## DUP 9 21
Same problem (MOSP 2001: abc=1 ⇒ (a+b)(b+c)(c+a) ≥ 4(a+b+c−1)), and #9 has only the statement. KEEP 21 (clean LaTeX, source «MOSP 2001»), DELETE 9 (no source, Greek letters inside math, no image).

## DUP 4 5
#5 (Greek scores, medals, cutoffs) is fully contained in #4 (the full official table, which includes the HEL rows, and from which the cutoffs 39/30/20 can be read). KEEP 4 (official table plus a working link to the official PDF), DELETE 5. Optionally move #5's Greek summary to the top of #4. #1 is not a DUP: it is about selecting the IMO 2012 team (reserve team, final ranking).

## DUP 18 a15#19
a15#19 («Άλγεβρα: A Nice Identity», 2025) has one image that is only the first column of the same Excalibur article (Theorem 0, Corollaries 1–2, Example 1). #18 has both columns (Examples 1–5). KEEP 18 (more complete; with the source fix above it also has the author and a link to the full PDF), DELETE a15#19. Its only extra is the credit «Cao Minh Quang, Mathematical Excalibur, 2009», which the #18 fix covers.

## DUP 15 mo2#36
Both are link posts to the same book (Australian Mathematical Olympiads 1979–1995) with no text. #15 links to the full .djvu on box (alive at app.box.com, not viewable in the browser). mo2#36 (6477424362153474820) embeds Scribd «Book 1» (the embed → 200) and can be read on the page. KEEP mo2#36 (in-page viewer), DELETE 15. If the owner prefers the full file, keep 15 with the box fix and delete mo2#36.

Not DUP (checked): #2 vs mo9#31 (different year: the 1st competition in 1998 vs the 2nd in 1999). #20 (announcement) vs mo11#49 (the papers). #13 (Issues 367–378) and #22 (403–414) do not overlap with any lt1/mo* Mathematics and Youth post (the issue ranges differ). #16 has no 1959–2009 compendium elsewhere (the other posts are single-year shortlists). #14/#24 appear in books batches only inside reading lists. #17 has no equivalent.

## UNVERIFIED
- #6: the attribution «Πανενωσιακές Μαθηματικές Ολυμπιάδες Ε.Σ.Σ.Δ.» was not confirmed. WebSearch (All-Union olympiad, quadratic, roots in (0,1), least a) found only Putnam 1967 A3 (kalva). That is why I added «(επίσης 28th Putnam 1967, A3)» instead of replacing the source.
- #11: the source «Μαθηματικός Διαγωνισμός Βουλγαρίας (2000)» was not confirmed (WebSearch «2000 white balls … Bulgaria»: nothing). The math is correct (BFS). The rule «Αν η μία είναι άσπρη και η άλλη κόκκινη, δεν τις αντικαθιστούμε» is ambiguous (are they removed or returned?), but the claims hold under both readings because W=1, G=2, R=3 mod 4 stays invariant.
- #0: the original article (Espresso / trelokouneli) was not found. The personal details (tae-kwon-do, universities) are unverifiable, but they are interview content, not facts to correct.
- #3: the original publication of the problem was not found (it is only credited to Díaz-Barrero).
- #23: the year 2007 of «MOSP 2007» could not be confirmed from the file name (mosptests.pdf).

## NOTE
- No images from mathematica.gr/forum/download in 0–24.
- #20 contains bank account numbers and the fee of 2012 (stale information). Consider adding «(ανακοίνωση 2012)» or removing the accounts.
- #8: 123 hot-linked http images from math.mun.ca (redirect to https, working). There is also an empty `<a href="…/e10.jpg"></a>`. Suggest adding a credit line: «Πηγή: IMO95 Picture Gallery, B. Shawyer, Memorial University».
- #19: the animated gif from bestanimations.com returns text/html (200) to curl. It is probably a bot block or redirect, so check whether it still shows.
- #13: also «colinear» (×2) → «collinear» (minor; not listed).

## TITLE 0: 🏅 Ο 17χρονος Έλληνας "Αϊνστάιν" θα πάει στο Γέιλ για σπουδές
(the first letter is Latin O U+004F → Greek Ο U+039F; regex ^\W*[a-zA-Z]\b)
## TITLE 2: 2nd Mediterranean Mathematical Competition 1999
## TITLE 8: 🏅 IMO 1995: Φωτογραφίες από τη Διεθνή Μαθηματική Ολυμπιάδα
(Greek «ΙΜΟ» → Latin IMO, and the redundant «Μαθηματική Ολυμπιάδα Μαθηματικών (ΙΜΟ) 1995» removed)
## TITLE 13: Mathematics and Youth Magazine Problems 2008 (Issues 367–378)
(the magazine is «Mathematics and Youth»: #18 image, Excalibur v14 n1: «the Vietnamese magazine, Mathematics and Youth Magazine»)
## TITLE 14: 📚 Five Hundred Mathematical Challenges
(author names removed; the old title was also truncated at «Murray S»)
## TITLE 17: 🏅 Προβλήματα Διεθνών Μαθηματικών Ολυμπιάδων (IMO) 1959–2000
(after LINKS 17 the links are official problem statements, not «Λύσεις»; also Greek ΙΜΟ → IMO)

## IMG2TEX
- 18: Θεώρημα 0: για πραγματικούς \(a,b,c\) ισχύει \((a+b)(b+c)(c+a)=(a+b+c)(ab+bc+ca)-abc\)· Πόρισμα 1: αν \(abc=1\), τότε \((a+b)(b+c)(c+a)=(a+b+c)(ab+bc+ca)-1\)· Πόρισμα 2: αν \(ab+bc+ca=1\), τότε \((a+b)(b+c)(c+a)=a+b+c-abc\). Εφαρμογές: (1) για \(a,b,c\ge 0\): \((a+b)(b+c)(c+a)\ge \frac{8}{9}(a+b+c)(ab+bc+ca)\)· (2) (Cezar Lupu, Romania 2005· Croatia TST 2006) αν \(a,b,c>0\) και \((a+b)(b+c)(c+a)=1\), τότε \(ab+bc+ca\le \frac34\)· (3) (Tran Xuan Dang) αν \(a,b,c\ge 0\) και \(abc=1\), τότε \((a+b)(b+c)(c+a)\ge 2(1+a+b+c)\)· (4) (KMO Winter Program Test 2001) για \(a,b,c>0\): \(\sqrt{(a^2b+b^2c+c^2a)(ab^2+bc^2+ca^2)}\ge abc+\sqrt[3]{(a^3+abc)(b^3+abc)(c^3+abc)}\)· (5) (MOSP 2001) αν \(abc=1\), τότε \((a+b)(b+c)(c+a)\ge 4(a+b+c-1)\).

## DESC
- 0: Συνέντευξη του Αλέξανδρου Μουσάτοβ, χρυσού στη 29η Βαλκανική Μαθηματική Ολυμπιάδα 2012, για τις σπουδές του στο Γέιλ και την ελληνική αποστολή.
- 1: Οι βαθμολογίες της ελληνικής και της αναπληρωματικής ομάδας στη Βαλκανική 2012 και η τελική κατάταξη για τη Διεθνή Μαθηματική Ολυμπιάδα 2012.
- 2: Τα προβλήματα του 2ου Μεσογειακού Μαθηματικού Διαγωνισμού του 1999 σε αρχείο PDF, για ανάγνωση στη σελίδα ή σε νέα καρτέλα.
- 3: Ανισότητα με εκθετικά αθροίσματα για θετικούς a, b, c με άθροισμα 1, που συγκρίνεται με τον κύβο του αθροίσματος κυβικών ριζών.
- 4: Ο πλήρης επίσημος πίνακας αποτελεσμάτων της 29ης Βαλκανικής Μαθηματικής Ολυμπιάδας 2012, με βαθμούς ανά πρόβλημα και μετάλλια.
- 5: Οι βαθμοί και τα μετάλλια των Ελλήνων μαθητών στη 29η Βαλκανική Μαθηματική Ολυμπιάδα 2012 στην Αττάλεια, μαζί με τις βάσεις των μεταλλίων.
- 6: Ποια είναι η ελάχιστη τιμή του φυσικού a, ώστε το τριώνυμο με ακέραιους συντελεστές να έχει δύο διαφορετικές ρίζες στο (0,1);
- 7: Σύνδεσμος για το αρχείο «Geometric Inequalities Marathon – The First 100 Problems and Solutions» με γεωμετρικές ανισότητες και λύσεις.
- 8: Συλλογή φωτογραφιών από τη Διεθνή Μαθηματική Ολυμπιάδα του 1995, από το IMO95 Picture Gallery.
- 9: Ανισότητα για θετικούς πραγματικούς με γινόμενο 1: το γινόμενο των ανά δύο αθροισμάτων είναι τουλάχιστον 4(α+β+γ−1).
- 10: Σύνδεσμος για συλλογή προτεινόμενων προβλημάτων για Μαθηματικές Ολυμπιάδες.
- 11: Πρόβλημα αναλλοίωτου από διαγωνισμό της Βουλγαρίας: 2000 άσπρες μπάλες, κανόνες αντικατάστασης χρωμάτων και ποιες μπάλες μπορούν να μείνουν.
- 12: Σύνδεσμος για τα προβλήματα των Μαθηματικών Διαγωνισμών της Βουλγαρίας από το 1995 ως το 2001.
- 13: Οι εκφωνήσεις των προβλημάτων του περιοδικού Mathematics and Youth του 2008 (τεύχη 367–378) στα αγγλικά, χωρίς λύσεις.
- 14: Σύνδεσμος για το βιβλίο «Five Hundred Mathematical Challenges» των Barbeau, Klamkin και Moser, με 500 προβλήματα.
- 15: Σύνδεσμος για το βιβλίο «Australian Mathematical Olympiads 1979–1995» με τα θέματα των αυστραλιανών ολυμπιάδων.
- 16: Σύνδεσμος για συλλογή με τα προτεινόμενα προβλήματα (Shortlist) των Διεθνών Μαθηματικών Ολυμπιάδων από το 1959 ως το 2009.
- 17: Πίνακας με συνδέσμους στα προβλήματα κάθε Διεθνούς Μαθηματικής Ολυμπιάδας από την 1η (1959) ως την 41η (2000).
- 18: Το άρθρο «A Nice Identity» του Mathematical Excalibur: μια ταυτότητα για το (a+b)(b+c)(c+a) και πέντε ολυμπιακές ανισότητες που αποδεικνύονται με αυτήν.
- 19: Σύστημα τριών εξισώσεων με γινόμενα, (x+1)yz=12, (y+1)zx=4, (z+1)xy=4, από τον 1ο γύρο της Βρετανικής Μαθηματικής Ολυμπιάδας.
- 20: Ανακοίνωση της 13ης Κυπριακής Μαθηματικής Ολυμπιάδας (29 Απριλίου 2012) με τους όρους συμμετοχής και τις προθεσμίες δηλώσεων.
- 21: Ολυμπιακή ανισότητα από το MOSP 2001 για θετικούς a, b, c με abc=1: (a+b)(b+c)(c+a) ≥ 4(a+b+c−1).
- 22: Εκφωνήσεις προβλημάτων του περιοδικού Mathematics and Youth από τα τεύχη 403–414, στα αγγλικά και χωρίς λύσεις.
- 23: Σύνδεσμος για τα θέματα του θερινού προγράμματος προετοιμασίας Mathematical Olympiad Summer Program (MOSP) του 2007.
- 24: Το βιβλίο «Bulgarian Mathematical Competitions 2003–2006» με θέματα βουλγαρικών διαγωνισμών και κριτηρίων επιλογής.
