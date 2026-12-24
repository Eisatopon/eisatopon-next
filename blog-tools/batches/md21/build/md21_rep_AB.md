## 1 — zero-width χαρακτήρας μέσα σε LaTeX
OLD:
```
$B_1​$
```
NEW:
```
$B_1$
```
Evidence: U+200B inside math delimiters; python repr check.

## 1 — zero-width χαρακτήρας μετά το LaTeX
OLD:
```
$B_2$​
```
NEW:
```
$B_2$
```
Evidence: U+200B after the formula.

## 3 — τριώνυμο σε LaTeX
OLD:
```
χ^2 &nbsp;+ 10χ + 20&nbsp;στον
```
NEW:
```
\(x^2+10x+20\) στον
```
Evidence: raw caret notation, no math delimiters. Same trinomial.

## 3 — συντελεστής του x
OLD:
```
από το συντελεστή του χ ή
```
NEW:
```
από τον συντελεστή του \(x\) ή
```
Evidence: variable now \(x\); article agrees with the parallel «από τον σταθερό όρο».

## 3 — δεύτερο τριώνυμο σε LaTeX
OLD:
```
&nbsp;χ^2 &nbsp;+ 20χ + 10.
```
NEW:
```
\(x^2+20x+10\).
```
Evidence: raw caret notation. Consistency of the problem: P(-1) goes from 11 to -9 and changes by exactly 1 each step, so P(-1)=0 at some point; the other root is then minus the constant term, an integer.

## 5 — διπλό «μόνο»
OLD:
```
μπορούμε μόνο να κάνουμε μόνο σύγκριση
```
NEW:
```
μπορούμε να κάνουμε μόνο σύγκριση
```
Evidence: duplicated word.

## 5 — κρυφό ενωτικό
OLD:
```
κά­νουμε
```
NEW:
```
κάνουμε
```
Evidence: soft hyphen U+00AD inside the word.

## 5 — κρυφό ενωτικό
OLD:
```
προσδιορί­σουμε
```
NEW:
```
προσδιορίσουμε
```
Evidence: soft hyphen U+00AD inside the word.

## 6 — παράσταση σε LaTeX
OLD:
```
{(x+1/x)<sup>6</sup>- (x<sup>6</sup>+1/x<sup>6</sup>) - 2}/{(x+1/x)<sup>3</sup>+(x<sup>3</sup>+1/x<sup>3</sup>)}
```
NEW:
```
\[\frac{\left(x+\frac{1}{x}\right)^6-\left(x^6+\frac{1}{x^6}\right)-2}{\left(x+\frac{1}{x}\right)^3+\left(x^3+\frac{1}{x^3}\right)}\]
```
Evidence: https://kskedlaya.org/putnam-archive/1998.tex, B--1: "Find the minimum value of \[\frac{(x+1/x)^6-(x^6+1/x^6)-2}{(x+1/x)^3+(x^3+1/x^3)}\] for $x>0$." Computed minimum 6 at x=1.

## 9 — σύνδεσμος 2011
OLD:
```
<a href="https://sites.google.com/site/wwwitymorg/problems/Problems-ITYM2011.pdf?attredirects=0"><span class="Apple-style-span" style="font-size: large;">2011</span></a>
```
NEW:
```
<a href="https://drive.google.com/open?id=1dmJQo06BFugSSpzS0hqgGqzeBPNaLf4y"><span class="Apple-style-span" style="font-size: large;">2011</span></a>
```
Evidence: official archive https://www.itym.org/archive, section PROBLEMS; downloaded PDF (312250 bytes) starts "PROBLEMS FOR THE 3rd INTERNATIONAL TOURNAMENT OF YOUNG MATHEMATICIANS 30TH JUNE - 7TH JULY 2011, MINSK (BELARUS)".

## 9 — σύνδεσμος 2010 (έδειχνε στα θέματα του 2011)
OLD:
```
<a href="https://sites.google.com/site/wwwitymorg/problems/Problems-ITYM2011.pdf?attredirects=0"><span class="Apple-style-span" style="font-size: large;">2010</span></a>
```
NEW:
```
<a href="https://drive.google.com/open?id=1oLG57gJ2SseDEewxLivckBvG5MEkuw3q"><span class="Apple-style-span" style="font-size: large;">2010</span></a>
```
Evidence: same archive; PDF (165709 bytes) starts "PROBLEMS FOR THE 2nd INTERNATIONAL TOURNAMENT OF YOUNG MATHEMATICIANS 24TH JUNE - 1ST JULY 2010, ORSAY (FRANCE)".

## 9 — σύνδεσμος 2009 (έδειχνε στα θέματα του 2011)
OLD:
```
<a href="https://sites.google.com/site/wwwitymorg/problems/Problems-ITYM2011.pdf?attredirects=0"><span class="Apple-style-span" style="font-size: large;">2009</span></a>
```
NEW:
```
<a href="https://drive.google.com/open?id=1qNhEJ3n9HwbJPBNeyUoAIBJT3EMQ5iGF"><span class="Apple-style-span" style="font-size: large;">2009</span></a>
```
Evidence: same archive; PDF (144442 bytes) starts "PROBLEMS FOR THE 1st INTERNATIONAL TOURNAMENT OF YOUNG MATHEMATICIANS ORSAY, FRANCE", file name Problems-ITYM2009.pdf.

## 9 — νεκρή εικόνα λογοτύπου
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,600px);" alt="Logo" src="https://sites.google.com/site/wwwitymorg/_/rsrc/1294543273470/config/customLogo.gif?revision=16" />
```
NEW:
```

```
Evidence: the image URL redirects to a Google sign-in HTML page (text/html), not an image; no file was downloaded for the batch either.

## 11 — κεφαλαίο στο «τρίτη»
OLD:
```
την Τρίτη  14 Άγγλοι
```
NEW:
```
την τρίτη 14 Άγγλοι
```
Evidence: ordinal (third day), as «τη δεύτερη», «την τέταρτη»; double space.

## 11 — διπλό κενό
OLD:
```
την πέμπτη  23
```
NEW:
```
την πέμπτη 23
```
Evidence: double space.

## 13 — διπλό «τους»
OLD:
```
έναν έναν τους τους 30
```
NEW:
```
έναν έναν τους 30
```
Evidence: duplicated word.

## 13 — διπλό κενό
OLD:
```
ότι &nbsp;διαιρείται με το 2
```
NEW:
```
ότι διαιρείται με το 2
```
Evidence: double space.

## 21 — ελληνικό ερωτηματικό
OLD:
```
αριθμός των ακολουθιών?
```
NEW:
```
αριθμός των ακολουθιών;
```
Evidence: Greek question mark.

## 23 — ελληνικό ερωτηματικό
OLD:
```
τέσσερα διαφορετικά ψηφία?
```
NEW:
```
τέσσερα διαφορετικά ψηφία;
```
Evidence: Greek question mark.

## 25 — λατινικό A στο «Αν»
OLD:
```
<span lang="EN-US" style="color: black; font-family: 'Segoe UI', sans-serif;">A</span>
```
NEW:
```
<span style="color: black; font-family: 'Segoe UI', sans-serif;">Α</span>
```
Evidence: Latin A (U+0041) before Greek «ν». Only needed if the post is kept (see DRAFT 25).

## 25 — ελληνικό ερωτηματικό
OLD:
```
<span style="color: black; font-family: 'Segoe UI', sans-serif;">?</span>
```
NEW:
```
<span style="color: black; font-family: 'Segoe UI', sans-serif;">;</span>
```
Evidence: Greek question mark. Only needed if the post is kept.

## IMG 0
```
\[\left(\frac{2009}{1}-1\right)\cdot\left(\frac{2009}{3}-1\right)\cdot\left(\frac{2009}{5}-1\right)\cdot\ldots\cdot\left(\frac{2009}{2k-1}-1\right)\cdot\ldots\cdot\left(\frac{2009}{1003}-1\right)\]
```
Answer: 2^{1004}
Placement: under the second image (00_01, mathcentral jan10.1.gif). The first image (00_00, blog logo) needs no text.
Evidence: exact rational product over odd m=1..1003 equals 2**1004 (python: True).

## DUP 10 c33#46
Same problem and same graph (2002 AMC 12A, problem 19); the c33 post is already reviewed and names its source. Both graphs compared by eye: points (-7,-4), (-2,6), (0,0), (1,6), (5,-6). Answer 6.
KEEP c33#46 (5273076041505124500), DELETE 10 (7296487092363255562)
Kept post is live: https://www.eisatopon.gr/2016/12/blog-post_7.html -> 200.

## DUP 20 ta14#14
Same problem (six-digit number whose multiples by 2-6 use the same digits; answer 142857). The ta14 post states it in full text; post 20 also gives the letter pattern of each product, so if the owner prefers the richer version the two can be swapped.
KEEP ta14#14 (4142124145521326669), DELETE 20 (1910954363443036329)
Kept post is live: https://www.eisatopon.gr/2012/11/blog-post_2698.html -> 200.

## DUP 23 sy3#43
Same problem (AIME 1993, problem 1; answer 728). The sy3 post is reviewed and names its source.
KEEP sy3#43 (2523243453070057792), DELETE 23 (9209537604313685447)
Kept post is live: https://www.eisatopon.gr/2025/05/aime-1993.html -> 200.

## DRAFT 25
The puzzle has two solutions with different answers, so «με πόσο ισούται το T+E+N» is not well defined. Exhaustive search over all digit assignments (non-zero leading digits):
- 8769 + 721 + 45911 + 45911 = 101312, T+E+N = 4+1+2 = 7
- 9824 + 871 + 60411 + 60411 = 131517, T+E+N = 6+1+7 = 14
Two web searches (one extended) for the original statement or a missing condition found only the different puzzles THREE+THREE+FOUR=ELEVEN and THREE+THREE+TWO+TWO+ONE=ELEVEN. No condition added by guess.

## UNVERIFIED
- 1: attribution to the mathematica.gr forum; one web search found nothing. The problem itself is consistent: x = 17972/49 ≈ 366,78 kg (less than 456).
- 3: «Θαλής» Α Λυκείου 1997; two web searches found no 1997 paper. The mathematics is correct.
- 4: «Ευκλείδης» 2003-2004 Β Γυμνασίου; one web search found nothing. The numbers work out exactly.
- 5: «Αρχιμήδης» 2000-2001 (μικροί); one web search found nothing. The mathematics is sound.

## CHECKED (no error in the statement)
- 2: triangle 6, square 8, hexagon 7, circle 4; all given sums agree; missing number 21.
- 4: 820 €/day and 1148 €/day; 48216 € and 36900 €.
- 5: 7 weighings, then 2 more in the worst case with a knockout (known result, not enumerated by program).
- 7: 75/75 links return real PDFs (HTTP 200, application/pdf, %PDF header): the German Känguru problem papers 1998-2011, by class; 2003 has parts I and II. First pages identified for every file: 43 by extracted text, 32 (2000-2004, 1998) by rendering the first page. The 2003 sheets «I und II» are the two halves (pages 4/1 and 2/3) of the same paper, not two papers; the 2003 sheets for classes 5-13 are rotated and only partly visible in the render, consistent with their file names. Row/column labels match the links.
- 8: each cut adds 2 heads, so the count stays odd; 2006 is impossible.
- 11: day 9 (41 and 41), with English increments +5,+4 alternating and French +1,+2,+3,...
- 13: statements 16 and 17 (only pair).
- 20: 142857 (only solution).
- 21: 1995.
- 22: only solution A=1, B=3, C=7, D=9: 1171+1999+3793+3917 = 10880.
- 23: 728.
- 24: 185.

## NOTE 9
The post has 3 anchors but only one distinct URL (the 2011 PDF, now a Google sign-in page), so it was handled as a single dead link, as the brief says. All three replacements come from the official archive.

## TITLE 0: Να αποδειχθεί ότι το γινόμενο (2009/1 − 1)(2009/3 − 1)…(2009/1003 − 1) είναι δύναμη του 2
## TITLE 1: Δύο βαρέλια κρασί: Πόσα κιλά ανταλλάσσουμε για να έχουν ίση αξία;
## TITLE 2: Σχήματα και αριθμοί: Ποιο άθροισμα λείπει από τον πίνακα;
## TITLE 3: Τριώνυμο στον πίνακα: Κάποιο από τα τριώνυμα είχε ακέραιες ρίζες
## TITLE 4: Αμοιβή έρευνας: Πόσα θα εισπράξουν ο επιστήμονας και ο βοηθός του;
## TITLE 5: Οκτώ σώματα και μία ζυγαριά: Πόσες ζυγίσεις για το βαρύτερο και το δεύτερο;
## TITLE 6: Ελάχιστη τιμή παράστασης με x + 1/x για x > 0 (Putnam 1998)
## TITLE 7: Känguru der Mathematik: Θέματα του γερμανικού Καγκουρό 1998–2011 (PDF)
## TITLE 8: Ο γενναίος ιππότης και ο τρικέφαλος δράκος: Μέτρησε σωστά 2006 κεφάλια;
## TITLE 9: Διεθνές Τουρνουά Νέων Μαθηματικών (ITYM): Θέματα 2009–2011 (PDF)
## TITLE 11: Άγγλοι και Γάλλοι στο πολυκατάστημα: Ποια μέρα θα είναι ίσοι;
## TITLE 13: Τριάντα μαθητές και διαιρέτες: Ποιες δύο διαδοχικές δηλώσεις είναι λάθος;
## TITLE 20: Εξαψήφιος ABCDEF με πολλαπλάσια που έχουν τα ίδια ψηφία
## TITLE 21: Κόκκινη και μπλε ακολουθία: Ποιος είναι ο επόμενος κοινός αριθμός μετά το 95;
## TITLE 22: Τέσσερις τετραψήφιοι πρώτοι: Άθροισμα AACA + ADDD + BCDB + BDAC
## TITLE 23: Πόσοι άρτιοι μεταξύ 4000 και 7000 έχουν τέσσερα διαφορετικά ψηφία;
## TITLE 24: Διαδοχικές δυνάμεις του 6: Να βρεθεί ο αριθμός α
## TITLE 25: Κρυπτάριθμος FOUR + ONE + THREE + THREE = ELEVEN: Πόσο είναι το T+E+N;

## DESC
- 0: Ζητείται να αποδειχθεί ότι το γινόμενο των παραγόντων 2009/(2k−1) − 1, με παρονομαστές τους περιττούς από 1 έως 1003, είναι δύναμη του 2.
- 1: Από δύο βαρέλια με κρασί διαφορετικής τιμής ανταλλάσσουμε ίση ποσότητα x, ώστε να αποκτήσουν ίδια συνολική αξία. Ζητείται το x.
- 2: Κάθε σχήμα ενός πίνακα 4×4 αντιστοιχεί σε έναν αριθμό και δίνονται αθροίσματα γραμμών και στηλών. Ζητείται το άθροισμα που λείπει.
- 3: Μαθητές αλλάζουν κατά 1 τους συντελεστές του x²+10x+20 μέχρι να γίνει x²+20x+10. Να αποδειχθεί ότι κάποιο τριώνυμο είχε ακέραιες ρίζες.
- 4: Επιστήμονας και βοηθός μοιράζονται 85116 € για 42 και 45 μέρες εργασίας, με ημερήσιες αμοιβές που διαφέρουν κατά 40%. Πόσα παίρνει ο καθένας;
- 5: Πόσες ζυγίσεις χρειάζονται για να βρούμε το βαρύτερο από 8 σώματα με ζυγαριά χωρίς σταθμά και πόσες επιπλέον για το δεύτερο σε βάρος;
- 6: Πρόβλημα του διαγωνισμού Putnam 1998: να βρεθεί η ελάχιστη τιμή ενός κλάσματος με δυνάμεις του x + 1/x, για x > 0.
- 7: Σύνδεσμοι για τα θέματα του γερμανικού διαγωνισμού Känguru der Mathematik σε PDF, ανά έτος από το 1998 έως το 2011 και ανά τάξη.
- 8: Κάθε φορά που ο ιππότης κόβει ένα κεφάλι του τρικέφαλου δράκου φυτρώνουν τρία νέα. Μπορεί στο τέλος να μέτρησε σωστά 2006 κεφάλια;
- 9: Τα θέματα του Διεθνούς Τουρνουά Νέων Μαθηματικών (ITYM) για τα έτη 2009, 2010 και 2011, με συνδέσμους σε αρχεία PDF.
- 10: Δίνεται η γραφική παράσταση μιας συνάρτησης f και ζητείται το πλήθος των λύσεων της εξίσωσης f(f(x)) = 6.
- 11: Δίνεται πόσοι Άγγλοι και Γάλλοι επισκέφθηκαν ένα πολυκατάστημα τις πέντε πρώτες μέρες. Ποια μέρα θα είναι ίσοι αν συνεχιστεί ο ρυθμός;
- 13: Τριάντα μαθητές λένε ότι ένας ακέραιος διαιρείται με το 1, το 2, έως το 30. Δύο διαδοχικές δηλώσεις είναι λάθος: ποιες είναι;
- 20: Να βρεθεί ο εξαψήφιος αριθμός με διαφορετικά ψηφία που, όταν πολλαπλασιαστεί με 1 έως 6, δίνει αριθμούς με τα ίδια ψηφία αναδιατεταγμένα.
- 21: Δίνονται δύο ακολουθίες αριθμών, η μπλε και η κόκκινη, με κοινό αριθμό το 95. Ζητείται ο επόμενος κοινός αριθμός τους.
- 22: Τα γράμματα A, B, C, D είναι διαφορετικά ψηφία και σχηματίζουν τέσσερις τετραψήφιους πρώτους αριθμούς. Ζητείται το άθροισμά τους.
- 23: Πρόβλημα απαρίθμησης: πόσοι άρτιοι ακέραιοι μεταξύ του 4000 και του 7000 έχουν τέσσερα διαφορετικά ψηφία;
- 24: Μια παράσταση με τέσσερις διαδοχικές δυνάμεις του 6 γράφεται ως α επί τη μικρότερη δύναμη. Ζητείται ο αριθμός α.
- 25: Στην ισότητα FOUR + ONE + THREE + THREE = ELEVEN κάθε γράμμα είναι διαφορετικό ψηφίο. Ζητείται το άθροισμα T+E+N.
