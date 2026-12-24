# md19 report, group AB (0-24; #1 skipped as decided)

## 4 — Είκοσι αριθμοί
OLD:
```
Είκοσι διαφορετικοί ακέραιοι
```
NEW:
```
Είκοσι διαφορετικοί θετικοί ακέραιοι
```
Evidence: official Kangaroo 2011 Student no. 29 (https://profved.com/wp-content/uploads/2024/12/2011_Student.pdf): "Twenty different positive whole numbers are written into a 4×5 table". Without "positive" there is no minimum (negative numbers). Computed: for n≤25 at most 19 usable numbers; n=26 has a valid table [7,21,3,9,18],[14,6,12,24,15],[2,4,8,10,5],[16,22,26,20,25]. Answer 26 (option C).

## 5 — SEEMOUS 2013
OLD:
```
συμμετάσχoυν
```
NEW:
```
συμμετάσχουν
```
Evidence: Latin "o" (U+006F) in a Greek word, detected with python.

## 6 — KANGAROO/GAME
OLD:
```
δυνατή ακέραια τιμή
```
NEW:
```
δυνατή θετική ακέραια τιμή
```
Evidence: official Kangaroo 2011 Student no. 19 (https://profved.com/wp-content/uploads/2024/12/2011_Student.pdf): "Which is the smallest possible positive, whole number value of the expression ...". Computed: 2 (K,A,N,R,O,M,E = 2,3,4,6,1,8,9; the 8 letters use 7 besides G, which cancels), option B.

## 6 — KANGAROO/GAME
OLD:
```
διαφορετικά ψηφία και
```
NEW:
```
διαφορετικά μη μηδενικά ψηφία και
```
Evidence: same source: "if different letters stand for different digits not equal to 0 and the same letters stand for the same digits". With zero allowed the value could be 0.

## 7 — Formula 1
OLD:
```
>Μichael <
```
NEW:
```
>Michael <
```
Evidence: Greek capital "Μ" followed by Latin "ichael", detected with python.

## 10 — Η ηλικία μου
OLD:
```
ηλικία των ξαδέλφου μου
```
NEW:
```
ηλικία του ξαδέλφου μου
```
Evidence: grammar (singular genitive). Problem = Kangaroo 2012 Student no. 10; computed 25 and 64, product 240 = option A.

## 15 — Ρητή ρίζα
OLD:
```
πολυώνυµο µε
```
NEW:
```
πολυώνυμο με
```
Evidence: micro signs U+00B5 instead of Greek μ, detected with python. Statement agrees with Putnam 1952 A1 (https://prase.cz/kalva/putnam/psoln/psol521.html): "The leading coefficient, the constant term, and p(1) are all odd. Show that p(x) has no rational roots."

## 16 — Πέντε αριθμοί
OLD:
```
των πέντε νέων αριθμών.
```
NEW:
```
των πέντε νέων αριθμών;
```
Evidence: direct question ending in a full stop. Computed: 18 + 15/5 = 21.

## 20 — Ημέρες της εβδομάδας
OLD:
```
στις 2 Μαρτίου;
```
NEW:
```
στις 2 Μαρτίου 2012;
```
Evidence: official paper https://cdn.b3web.xyz/web/cms/optimizedLiseisSkital2011.pdf1522310316.pdf (page 3): "(α) Σήμερα, 1η Φεβρουαρίου 2011 είναι μέρα Τρίτη. Τι μέρα θα είναι η 2η Μαρτίου 2012; (προσέξτε πως το έτος 2012 είναι δίσεκτο!)". Without the year the hint makes no sense. Computed: Friday; part ii) Thursday; both agree with the official solution (Παρασκευή, Πέμπτη).

## 20 — Ημέρες της εβδομάδας
OLD:
```
τι ημέρα ήταν την 100η ημέρα του έτους (Ν-1);
```
NEW:
```
τι ημέρα ήταν η 100η ημέρα του έτους (Ν-1).
```
Evidence: grammar; same official source: "Να βρείτε το όνομα της μέρας της εβδομάδας, που αντιστοιχεί στην 100η μέρα του έτους Ν-1."

## IMG 22
```
Ποιος αριθμός είναι μεγαλύτερος, ο \(63^{9}\) ή ο \(33^{11}\);
```
Answer: 33^11 (computed; also 63^9 < 64^9 = 2^54 < 2^55 = 32^11 < 33^11)

## DRAFT 0
List of pupils' names (Θαλής 2012-13, Ν. Πέλλας) with no source in the post. No official list was found, so no row could be checked. Searched: two web searches for the Pella list, the hms.gr site search and media library (only problem papers), http://www.hms.gr/node/636 and /637 (404; ?q=node/636 only opens the home page), dide.pel.sch.gr (only a redirect notice to didepellas.gr; its site search only returned a bot-check page, so the new site is unchecked). web.archive.org is not reachable from here. Only a list for another prefecture (Κορινθία) was found.

## DUP 2 md18#0
Same cover image and same PDF link (tot97-02.pdf); text identical ("Κάντε κλικ εδώ."). This title is also wrong: the cover and the PDF title page say "1997-2002, BOOK 5", and the series list inside the PDF gives "1993-1997 Book 4". md18#0 has already been corrected.
KEEP md18#0 (2477980981487697003), DELETE 2 (5425710210593238001). Kept post checked: https://www.eisatopon.gr/2013/05/international-mathematics-tournament-of.html -> 200, corrected title live.

## DUP 23 a54#44
Same problem, same two equations, same question (a-b). Computed: a=1, b=-1, a-b=2.
KEEP a54#44 (3457340392842054654), DELETE 23 (4016241645347767191). Kept post checked: https://www.eisatopon.gr/2013/04/b_6.html -> 200.

## TITLE 3: 🏅 Κύβος 3x3x3: Πόσους μικρούς κύβους τέμνει το επίπεδο;
## TITLE 4: 🏅 Είκοσι αριθμοί σε πίνακα 4x5 με κοινό διαιρέτη ανά δύο γειτονικούς
## TITLE 6: 🏅 Η μικρότερη θετική ακέραια τιμή του κλάσματος KANGAROO/GAME
## TITLE 7: 🏅 Formula 1: Με ποια σειρά τερμάτισαν οι τρεις οδηγοί;
## TITLE 8: 🏅 Τέσσερα ταξίδια στη Σικελία: Ποιο ποσοστό πήγε σε όλα;
## TITLE 10: 🏅 Δύο ηλικίες: δύναμη του 5 και δύναμη του 2
## TITLE 13: 🏅 Ακέραιες συντεταγμένες: Πόσα σημεία περιέχει το ευθύγραμμο τμήμα;
## TITLE 14: 🏅 Ποιος από τους αριθμούς α, β, γ, δ είναι ο μεγαλύτερος;
## TITLE 15: 🧮 Πολυώνυμο με ακέραιους συντελεστές χωρίς ρητή ρίζα (Putnam 1952)
## TITLE 16: 🏅 Πέντε αριθμοί με μέσο όρο 18: Ποιος είναι ο νέος μέσος όρος;
## TITLE 17: 🏅 Λόγοι ευθύγραμμων τμημάτων: Ποιος είναι ο λόγος ΑΓ προς ΓΔ;
## TITLE 18: 🏅 Τετραψήφιος αριθμός μείον το άθροισμα των τετραγώνων των ψηφίων του
## TITLE 19: 🧮 Γινόμενο πέντε συνημιτόνων ίσο με 1/32: Για ποιες τιμές του n;
## TITLE 20: 🏅 Ημέρες της εβδομάδας και δίσεκτα έτη: Δύο προβλήματα
## TITLE 21: 🏅 Δέκα τενίστες: Ίσα αθροίσματα τετραγώνων νικών και ηττών
## TITLE 24: 🏅 Ελάχιστο του μέγιστου αθροίσματος τριών διαδοχικών από επτά αριθμούς

## UNVERIFIED
- 5: the lesson programme (dates, speakers) was not found in an official source (web search; the eclass MATH206 page now shows the 2027 programme). The dates do fall on the stated weekdays (3-11-2012 and 26-1-2013 are Saturdays), and web search results show a selection paper dated 26-1-2013 in the eclass folder (I could not open the file). The post is an expired announcement; it says "πρώτο δεκαήμερο του Μαρτίου", while the contest was finally held on 21-25 March 2013 (posts of md17/md18). Left as is: it is the plan announced at the time. Both links return 200.
- 11, 12, 13, 14, 16, 17, 22, 24: no contest is named in the posts; solved, consistent.

## NOTES (checked, no error)
- 3: 19 cubes (Kangaroo 2011 Student no. 30, option C). 7: Fernando, Sebastian, Michael (no. 2, option B). Source https://profved.com/wp-content/uploads/2024/12/2011_Student.pdf
- 8: 20% (Kangaroo 2012 Student no. 13, option D). 9: girls twice the boys, γ (no. 15, option C); the "Slovakia" and grade-scale wording is not in the English copy; b135#1 is not a duplicate (only similar options).
- 11: 1/4 of the square, assuming the points in the figure are the centre and the midpoint of the base. 12: degree 4. 13: 2 other points (gcd(45,264)=3). 14: γ. 17: 5/6 = γ.
- 18: max 9763 (9950, 9951), min 927 (1009); equal to the official solution (https://cdn.b3web.xyz/web/cms/optimizedLiseisSKital2009.pdf1522310195.pdf).
- 19: n = 3, 11, 33, sum 47 (searched n up to 2999; for larger n the product is close to 1). Same statement as Math Prize for Girls 2012 no. 12 (https://mathprize.atfoundation.org/resources/past-tests/2012/mathprize2012problems.pdf).
- 21: same as the official paper (https://cdn.b3web.xyz/web/cms/optimizedLiseisSkitalodromias2012.pdf1522310492.pdf); true because x_i+y_i=9 and the total wins equal the total losses.
- 24: minimum 1/3 (three triples cover all variables; reached for a=d=g=1/3).

## DESC
- 3: Ένα επίπεδο κάθετο στη διαγώνιο κύβου 3x3x3 περνά από το κέντρο του. Πόσους από τους 27 μικρούς κύβους τέμνει;
- 4: Είκοσι διαφορετικοί θετικοί ακέραιοι σε πίνακα 4x5, με κοινό διαιρέτη κάθε δύο γειτονικών: ποια είναι η μικρότερη τιμή του μεγαλύτερου;
- 5: Πρόγραμμα των μαθημάτων προετοιμασίας της ΕΜΕ για τη φοιτητική Μαθηματική Ολυμπιάδα SEEMOUS 2013, με ημερομηνίες και ομιλητές.
- 6: Ποια είναι η μικρότερη θετική ακέραια τιμή του κλάσματος KANGAROO/GAME, όταν κάθε γράμμα αντιστοιχεί σε διαφορετικό μη μηδενικό ψηφίο;
- 7: Τρεις οδηγοί της Formula 1 προσπερνούν ο ένας τον άλλον 9, 10 και 11 φορές. Με ποια σειρά τερμάτισαν; Πρόβλημα Καγκουρό 2011.
- 8: Τέσσερα προαιρετικά ταξίδια στη Σικελία, με συμμετοχή 80% το καθένα: ποιο είναι το μικρότερο ποσοστό τουριστών που πήγαν και στα τέσσερα;
- 9: Ο μέσος βαθμός της τάξης είναι 4, των αγοριών 3,6 και των κοριτσιών 4,2. Ποια είναι η σχέση του πλήθους αγοριών και κοριτσιών;
- 10: Δύο διψήφιες ηλικίες, η μία δύναμη του 5 και η άλλη δύναμη του 2, με περιττό άθροισμα ψηφίων. Ποιο είναι το γινόμενο των ψηφίων τους;
- 11: Τι μέρος του τετραγώνου καταλαμβάνει η γραμμοσκιασμένη επιφάνεια του σχήματος; Ένα πρόβλημα γεωμετρίας με εμβαδά.
- 12: Μια μη σταθερή πολυωνυμική συνάρτηση παίρνει την τιμή 2012 για x = -4, -2, 1 και 3. Ποιος είναι ο μικρότερος δυνατός βαθμός της;
- 13: Πόσα άλλα σημεία με ακέραιες συντεταγμένες περιέχει το ευθύγραμμο τμήμα με άκρα τα σημεία Α(3, 17) και Β(48, 281);
- 14: Αν α - 1 = β + 2 = γ - 3 = δ + 4, ποιος από τους αριθμούς α, β, γ, δ είναι ο μεγαλύτερος;
- 15: Πολυώνυμο με ακέραιους συντελεστές έχει περιττούς τους αριθμούς aₙ, a₀ και f(1). Να αποδειχθεί ότι δεν έχει ρητή ρίζα (Putnam 1952).
- 16: Ο μέσος όρος πέντε αριθμών είναι 18. Ποιος γίνεται ο μέσος όρος, αν τους αυξήσουμε κατά 1, 2, 3, 4 και 5 αντίστοιχα;
- 17: Δίνονται οι λόγοι ΑΒ:ΒΓ = 1:3 και ΒΓ:ΓΔ = 5:8 διαδοχικών ευθύγραμμων τμημάτων. Ποιος είναι ο λόγος ΑΓ:ΓΔ;
- 18: Από τετραψήφιο αριθμό αφαιρούμε το άθροισμα των τετραγώνων των ψηφίων του. Ποια είναι η μεγαλύτερη και ποια η μικρότερη τιμή της διαφοράς;
- 19: Να βρεθεί το άθροισμα των θετικών ακεραίων n για τους οποίους ένα γινόμενο πέντε συνημιτόνων ισούται με 1/32. Math Prize for Girls 2012.
- 20: Δύο προβλήματα με ημέρες της εβδομάδας και δίσεκτα έτη, από τη Μαθηματική Σκυταλοδρομία της Κύπρου του 2011.
- 21: Δέκα τενίστες παίζουν όλοι με όλους. Να αποδειχθεί ότι τα τετράγωνα των νικών και των ηττών τους έχουν το ίδιο άθροισμα.
- 22: Ποιος από τους αριθμούς 63⁹ και 33¹¹ είναι μεγαλύτερος; Ένα πρόβλημα σύγκρισης δυνάμεων.
- 24: Επτά μη αρνητικοί αριθμοί έχουν άθροισμα 1. Ποιο είναι το ελάχιστο του μεγαλύτερου από τα αθροίσματα τριών διαδοχικών;
