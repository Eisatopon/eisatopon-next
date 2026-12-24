# md16 — CD (25–49, skipped 31, 41, 44)

## 25 — A - B
OLD:
```
$Α - Β=?$
```
NEW:
```
$A - B=?$
```
Evidence: the unknowns are defined with Latin $A$, $B$ but this formula has Greek capitals (U+0391, U+0392). Computation: A-B = -722. The official AIME I 2015 #1 asks for the positive difference, 722 (live.poshenloh.com/past-contests/aime/2015I/problem/1), so data are correct.

## 34 — m=?
OLD:
```
1. Aν
```
NEW:
```
1. Αν
```
Evidence: Latin A (U+0041) before Greek ν; count = 1.

## 34 — m=? (2)
OLD:
```
2. Aν
```
NEW:
```
2. Αν
```
Evidence: Latin A (U+0041) before Greek ν; count = 1.

## 47 — xyzw
OLD:
```
24,375$
```
NEW:
```
24{,}375$
```
Evidence: decimal comma; MathJax typesets a bare comma with a gap, so it reads as a thousands separator or list. Computation: 24.375 = 2^4+2^3+2^-2+2^-3, product 72 (only value). The integer 24375 has 11 binary ones, so four powers of 2 cannot give it.

## 48 — question mark after a non-question
OLD:
```
σημείου $Δ$;
```
NEW:
```
σημείου $Δ$.
```
Evidence: the sentence is «να βρεθεί …», not a question. Computation: D=(7,3), sum 10, unique in the first quadrant (integer search 1..39, and AC=(2,-6) rotated gives BD=(6,2)).

## TITLE 25: 🏅 Διαγωνισμοί: Διαφορά δύο αθροισμάτων με γινόμενα διαδοχικών αριθμών
## TITLE 34: 🏅 Διαγωνισμοί: Εύρεση του εκθέτη σε ισότητες με δυνάμεις του 2 και του 4
## TITLE 35: 🏅 Διαγωνισμοί: Δύο κανονικά πολύγωνα με κοινή πλευρά
## TITLE 42: 🏅 Διαγωνισμοί: Τέσσερις μαθητές αγοράζουν βιβλία Μαθηματικών
## TITLE 43: United Kingdom Mathematics Trust - Junior Kangaroo Mathematical Challenge 2015
## TITLE 45: 🏅 Διαγωνισμοί: Άθροισμα των ψηφίων ενός αριθμού με 2002 ψηφία
## TITLE 46: Τα μαθηματικά στον διεθνή διαγωνισμό PISA
## TITLE 47: 🏅 Διαγωνισμοί: Άθροισμα τεσσάρων δυνάμεων του 2 και γινόμενο των εκθετών
## TITLE 48: 🏅 Διαγωνισμοί: Τετράπλευρο με μέσα πλευρών που σχηματίζουν τετράγωνο

## DRAFT 30
The whole post is a table of 156 full names of primary-school pupils (Ε΄–ΣΤ΄ Δημοτικού) with class and school, with no source link (owner's rule: names of minors with no source).

## UNVERIFIED
- #34: the braces `{{4^4}^4}^2` can be read in two ways, and both give integers. As typed (left-nested): m=8 and m=3. As power towers 4^(4^(4^2)) = 2^(8^m) and 2^(2^(3^(2^2))) = 4^(4^m): m=11 and m=40. Two WebSearches for the original problem found nothing, so the formulas are left unchanged.
- #33: inequality is correct (300,000 random triples, min of LHS-5/2 >= 0; equality at a=b=c). The name "2015 Imisli Inequality Contest" was not found by WebSearch. The same inequality appears in a12/4734648820188371468 labelled «Ισπανική MO 2011» (an anthology, so not a duplicate).
- #42: statement solved, but the original ΕΜΕ 1999-2000 paper was not found by WebSearch.
- #47: the Berkeley attribution was not found by WebSearch.
- #39: AoPS wiki did not answer (error 1007), so the 2002 AMC 10B attribution was not checked against an official text.
- #49: all 3 depps.minedu.gov.gr links return 403, as does the home page (bot block per brief); PDF contents not seen.
- #43: ukmt.org.uk solutions link returns 403, as does the home page (bot block per brief). The Drive PDF opens and is the right paper (9 June 2015).

## Notes: checked and correct
- #27: unique solution, 180 boys, 240 girls, total 420.
- #32: 3.5x = 70, x = 20 €.
- #35: n = 10 (156+144+60 = 360); same answer in Math Kangaroo 2014 Grades 11-12 #26 video solution.
- #39: 4 circles, C(4,2)*2 = 12 (hand count).
- #40: the ΕΜΕ paper for Θαλής 2015 is dated «ΣΑΒΒΑΤΟ,14 ΝΟΕΜΒΡΙΟΥ 2015» and says «Ο «ΕΥΚΛΕΙΔΗΣ» θα διενεργηθεί στις 16 Ιανουαρίου 2016 και η Εθνική Ολυμπιάδα Μαθηματικών «ΑΡΧΙΜΗΔΗΣ» θα γίνει στις 27 Φεβρουαρίου 2016». All three are Saturdays.
- #42: exhaustive search: possible totals 6, 7, 9, so max 9, min 6.
- #45: digit sum 1999*9+1 = 17992 (the number has 2002 digits).
- #26, #28, #29: Drive files open; the first pages match the post titles (5ος, 14/11/2015; 4ος, 7/11/2015; 76ος).
- #36: all 37 distinct fourtounis.gr links return 200 (36 PDFs + source page). #37, #38, #46: links alive. #28 mathher.gr returns 202 with a tiny page, also on its home page (bot check, not dead).
- Images 27, 28, 32, 35, 37, 38, 39, 40, 42, 47, 48, 49: decorative or a timetable (#38); none holds a problem statement, so no IMG sections.
- No duplicates found in the other batches. No dead links.

## DESC
- 25: Πρόβλημα από τον διαγωνισμό AIME 2015: δίνονται δύο αθροίσματα με γινόμενα διαδοχικών αριθμών και ζητείται η διαφορά τους.
- 26: Τα θέματα του 5ου Μαθηματικού Διαγωνισμού «Ευάγγελος Σταμάτης» 2015 για την Α΄ Γυμνασίου, από το Παράρτημα Βοιωτίας της ΕΜΕ.
- 27: Πρόβλημα από διαγωνισμό της Κυπριακής Μαθηματικής Εταιρείας 2015: πόσα είναι τα αγόρια και τα κορίτσια ενός Γυμνασίου που οργανώνει φεστιβάλ χορού;
- 28: Τα θέματα και ενδεικτικές λύσεις του 4ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» 2015 για την Α΄ Γυμνασίου, από το Παράρτημα Ηρακλείου της ΕΜΕ.
- 29: Τα θέματα και οι λύσεις του 76ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Θαλής» 2015 σε αρχείο, με ξεχωριστό αρχείο μόνο για τα θέματα.
- 32: Ο Νίκος και η Σοφία άφησαν διαφορετικό ποσοστό φιλοδωρήματος και πλήρωσαν συνολικά 70 ευρώ. Πόσο κόστισε η παραγγελία της Σοφίας;
- 33: Μια ανισότητα με κλάσματα και τετραγωνική ρίζα για τρεις θετικούς πραγματικούς αριθμούς: ζητείται η απόδειξη και η περίπτωση της ισότητας.
- 34: Δύο ασκήσεις με διαδοχικές δυνάμεις του 2 και του 4, στις οποίες ζητείται να βρεθεί ο άγνωστος αριθμός στον εκθέτη.
- 35: Ένα κανονικό 15-γωνο και ένα κανονικό n-γωνο έχουν κοινή πλευρά: ζητείται το πλήθος των πλευρών του δεύτερου, από το Καγκουρό Καναδά 2014.
- 36: Θέματα και ενδεικτικές απαντήσεις του διαγωνισμού «Παιχνίδι και Μαθηματικά» για την Ε΄ και τη ΣΤ΄ Δημοτικού, από το 2007 έως το 2015.
- 37: Συλλογή με τα θέματα του διαγωνισμού «Θαλής» για την Α΄ Λυκείου από το 1990 έως το 2014, ταξινομημένα ανά ενότητα.
- 38: Το πρόγραμμα των δωρεάν μαθημάτων του παραρτήματος της ΕΜΕ Φθιώτιδας για την προετοιμασία των μαθητών στον διαγωνισμό «Θαλής» 2015.
- 39: Πρόβλημα από τον διαγωνισμό AMC 10B του 2002: σε πόσα το πολύ σημεία μπορούν να τέμνονται τέσσερις διαφορετικοί κύκλοι του επιπέδου;
- 40: Οι ημερομηνίες των διαγωνισμών Θαλής, Ευκλείδης και Αρχιμήδης της Ελληνικής Μαθηματικής Εταιρείας για τη σχολική χρονιά 2015-16.
- 42: Τέσσερις μαθητές αγοράζουν από τρία βιβλία και ανά δύο έχουν ένα μόνο κοινό: ζητείται ο μέγιστος και ο ελάχιστος αριθμός διαφορετικών βιβλίων.
- 43: Τα θέματα του διαγωνισμού Junior Kangaroo 2015 του United Kingdom Mathematics Trust σε αρχείο, με σύνδεσμο για τις λύσεις.
- 45: Μια άσκηση με μεγάλες δυνάμεις του 10: ζητείται να βρεθεί το άθροισμα των ψηφίων ενός πολύ μεγάλου αριθμού.
- 46: Αρχείο του Γιώργου Ρίζου για τα μαθηματικά στον διεθνή διαγωνισμό PISA, διαθέσιμο για ανάγνωση μέσα από την ανάρτηση.
- 47: Το άθροισμα τεσσάρων δυνάμεων του 2 με ακέραιους εκθέτες είναι 24,375 και ζητείται το γινόμενο των τεσσάρων εκθετών.
- 48: Τα μέσα των πλευρών ενός τετραπλεύρου σχηματίζουν τετράγωνο: ζητείται το άθροισμα των συντεταγμένων της τέταρτης κορυφής του.
- 49: Τα θέματα των Μαθηματικών για την εισαγωγή στα Πρότυπα Γυμνάσια το 2015, με απαντήσεις και επισημάνσεις για τη διόρθωση των γραπτών.
