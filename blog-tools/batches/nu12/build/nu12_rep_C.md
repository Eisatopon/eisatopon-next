## 35 — 5464643455634171029
OLD:
```
Πόσο βρήκατε;&nbsp;</div>
```
NEW:
```
Πόσο βρήκατε;&nbsp;Συγκρίνετε τα δύο γινόμενα και τα ψηφία των παραγόντων τους.</div>
```
Evidence: python: 24*63 = 1512, 42*36 = 1512 (the question is correct; the factors have reversed digits 24/42, 63/36). Optional clarification, does not give the answer away.
OLD:
```
42x36 = ?
```
NEW:
```
42x36 = ;
```
Evidence: Greek question mark; no change of the maths.
## 36 — 3651840455748907042
OLD:
```
438 : 1538513910643171164352422155748227974837429086108551543793440860359478161737710269882076744
```
NEW:
```
438 : 15385139106431711643524221557482279748374290861085515437934408603594478161737710269882076744
```
Evidence: sympy fibonacci(438) = 15385139106431711643524221557482279748374290861085515437934408603594478161737710269882076744 (92 digits); the post has 91 digits (one digit is missing). All other 499 rows and all "Prime" marks agree with sympy (primes at n = 3, 4, 5, 7, 11, 13, 17, 23, 29, 43, 47, 83, 131, 137, 359, 431, 433, 449).
OLD:
```
<pre style="text-align: -webkit-auto;">
```
NEW:
```
<div style="text-align: left;">Κάθε γραμμή έχει τη μορφή «n : F(n)», με F(1) = F(2) = 1. Η ένδειξη Prime σημαίνει ότι ο αριθμός είναι πρώτος. Στην εικόνα, οι αριθμοί Fibonacci προκύπτουν ως αθροίσματα στις λοξές διαγωνίους του τριγώνου του Pascal, π.χ. 1 + 5 + 6 + 1 = 13.</div><pre style="text-align: left; white-space: pre-wrap; overflow-wrap: anywhere;">
```
Evidence: The list starts without a word of text and uses the English "Prime". Image: 1+1=2, 1+2=3, 1+3+1=5, 1+4+3=8, 1+5+6+1=13, 1+6+10+4=21, all correct. Terms have up to 105 digits: wrapping is needed at 390 px.
OLD:
```
20 : 6765 <!--more-->21 : 10946
```
NEW:
```
20 : 6765<!--more-->
21 : 10946
```
Evidence: Rows 20 and 21 are printed on the same line of the pre block.
## 37 — 3557982004129426450
OLD:
```
<span style="background-color: #ffe599;">o</span>
```
NEW:
```
<span style="background-color: #ffe599;">ο</span>
```
Evidence: ascii(): the article is the Latin letter U+006F; replaced by the Greek omicron.
OLD:
```
και είναι το μικρότερο τετράγωνο με πέντε ή περισσότερα ψηφία που σχηματίζεται από τρεις πρώτους αριθμούς (7, 67 και 29)
```
NEW:
```
και σχηματίζεται αν γράψουμε στη σειρά τρεις πρώτους αριθμούς (7, 67 και 29)
```
Evidence: python search over all squares: smaller five-digit squares that split into three primes exist: 153² = 23409 = 2|3|409, 159² = 25281 = 2|5|281, 171² = 29241 = 29|2|41, 177² = 31329 = 3|13|29, 269² = 72361 = 7|23|61. So "smallest" is false; 277² = 76729 = 7|67|29 itself is right.
## 38 — 7993338509006206026
OLD:
```
Lucas-Carmichael number</a>
```
NEW:
```
Lucas–Carmichael</a> (σύνθετος, χωρίς τετράγωνο πρώτου ως διαιρέτη, όπου για κάθε πρώτο διαιρέτη του p ο p + 1 διαιρεί τον 935 + 1 = 936: πράγματι 936 = 6 x 156 = 12 x 78 = 18 x 52)
```
Evidence: Leftover English word. OEIS A006972 https://oeis.org/A006972 "Lucas-Carmichael numbers: squarefree composite numbers k such that p | k => p+1 | k+1." with terms 399,935,2015,2915. python: 936 = 6*156 = 12*78 = 18*52.
## 39 — 5456308386501593939
OLD:
```
Ποιοι είναι οι δύο ακέραιοι αριθμοί που έχουν γινόμενο
```
NEW:
```
Με βάση το ίδιο μοτίβο, ποιοι δύο ακέραιοι αριθμοί έχουν γινόμενο
```
Evidence: python: 77762223 = 3²·7·11²·101² has 27 factorizations into two positive integers (e.g. 3·25920741, 63·1234321), so "the two integers" is only determined by the pattern.
OLD:
```
77.762.223?
```
NEW:
```
77.762.223;
```
Evidence: Greek question mark.
## 40 — 8203083459514637695
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο </span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">3/7
```
NEW:
```
<div style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο </span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">3/7
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο&nbsp;</span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">4/7
```
NEW:
```
<div style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο&nbsp;</span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">4/7
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο&nbsp;</span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">5/7
```
NEW:
```
<div style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο&nbsp;</span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">5/7
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο&nbsp;</span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">6/7
```
NEW:
```
<div style="clear: both; text-align: left;">Και τ<span style="text-align: justify;">ο πηλίκο&nbsp;</span><span style="font-size: large; text-align: justify;"><b><span style="color: #990000;">6/7
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Μέχρι εδώ.....</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Μέχρι εδώ: και στα έξι κλάσματα επαναλαμβάνονται τα ίδια έξι ψηφία, με την ίδια κυκλική σειρά και διαφορετική αρχή:</div><div style="text-align: center; margin: 1em 0;">\(\begin{aligned}\tfrac{1}{7}&=0{,}\overline{142857}\\ \tfrac{2}{7}&=0{,}\overline{285714}\\ \tfrac{3}{7}&=0{,}\overline{428571}\\ \tfrac{4}{7}&=0{,}\overline{571428}\\ \tfrac{5}{7}&=0{,}\overline{714285}\\ \tfrac{6}{7}&=0{,}\overline{857142}\end{aligned}\)</div>
```
Evidence: python: k*10**6//7 = 142857, 285714, 428571, 571428, 714285, 857142. Every digit row of the six pictures was compared: correct. Transcription of the pictures + layout.
## 41 — 1121795169031462594
OLD:
```
το γινόμενο του&nbsp;
```
NEW:
```
το γινόμενό τους,&nbsp;
```
Evidence: Broken syntax ("the product of 285714"); 2*142857 = 285714.
OLD:
```
<b>285714</b></span> περιλαμβάνει
```
NEW:
```
<b>285714</b></span>, περιλαμβάνει
```
Evidence: Same sentence (comma).
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Και με το 5!!!</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Και με το 5!!!</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Και με το 6!!!!</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Και με το 6!!!!</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Με το 7 όμως το χαλάει.</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Με το 7 όμως το μοτίβο χαλάει: 142857 x 7 = 999999.</div>
```
Evidence: python: 7*142857 = 999999, as in the last picture. ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
</div></div></div>
</article>
```
NEW:
```
</div></div><div style="text-align: center; margin: 1em 0;">\(\begin{aligned}142857\times 2&=285714\\ 142857\times 3&=428571\\ 142857\times 4&=571428\\ 142857\times 5&=714285\\ 142857\times 6&=857142\\ 142857\times 7&=999999\end{aligned}\)</div></div>
</article>
```
Evidence: Transcription of the six pictures; products computed by script: 285714, 428571, 571428, 714285, 857142, 999999. All pictures correct.
## 42 — 7699364654281345502
OLD:
```
Παλίνδροµοι αριθµοί</span></b> ονοµάζονται
```
NEW:
```
Παλίνδρομοι αριθμοί</span></b> ονομάζονται
```
Evidence: The three words contain the micro sign U+00B5 instead of Greek μ (breaks search).
OLD:
```
όλα τα ψηφία από μία μόνο φορά, από δύο μόνο φορές ή από τρεις μόνο φορές κ.τ.λ. π.χ. 1423056987.
```
NEW:
```
όλα τα ψηφία από το 0 έως το 9 (ή, χωρίς το 0, από το 1 έως το 9) ίσες φορές το καθένα: από μία, από δύο, από τρεις κ.τ.λ., π.χ. 1423056987.
```
Evidence: python digit counts of the 21 squares: the 18-digit squares (381999183², 962494269²) have two of each digit 1–9 and no 0; the eleven 27-digit ones have three of each 1–9 and no 0; the 10-, 20- and 30-digit ones contain 0. The definition "all digits" did not cover the zeroless ones. All 21 squares and palindromes are correct.
## 43 — 5961271347932852439
OLD:
```
<div dir="ltr" style="text-align: left;" trbidi="on">
```
NEW:
```
<div dir="ltr" style="text-align: left; overflow-x: auto;" trbidi="on"><div style="margin-bottom: 1em;">Αν διαγράψουμε τα κόκκινα ψηφία από τον αριθμητή και τον παρονομαστή, η «απλοποίηση» είναι λανθασμένη ως μέθοδος, όμως το αποτέλεσμα βγαίνει σωστό:</div>
```
Evidence: The post has no sentence at all. python Fractions: 49999/99998 = 4999/9998 = 499/998 = 49/98 = 4/8 = 1/2; 3544/7531 = 344/731 = 8/17; 143185/17018560 = 1435/170560 = 7/832. The red digits (9, 5, 18) are those removed. The table is 460 px wide: scroll on phones.
## 44 — 923398996502430975
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Τετραγωνικοί αριθμοί.</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Τετραγωνικοί αριθμοί.</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Πενταγωνικοί αριθμοί.</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Πενταγωνικοί αριθμοί.</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Εξαγωνικοί αριθμοί.</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Εξαγωνικοί αριθμοί.</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Επταγωνικοί αριθμοί.</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Επταγωνικοί αριθμοί.</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Οκταγωνικοί αριθμοί.</div>
```
NEW:
```
<div style="clear: both; text-align: left;">Οκταγωνικοί αριθμοί.</div>
```
Evidence: ΔΙΑΤΑΞΗ rule of the brief: visible text must not sit inside a div.separator; only the class is dropped.
OLD:
```
<div class="separator" style="clear: both; text-align: left;"></div></div>
</article>
```
NEW:
```
<div style="clear: both; text-align: left; margin-top: 1em;">Οι τέσσερις πρώτοι αριθμοί κάθε είδους, όπως φαίνονται στα σχήματα:<br />Τριγωνικοί: 1, 3, 6, 10, …<br />Τετραγωνικοί: 1, 4, 9, 16, …<br />Πενταγωνικοί: 1, 5, 12, 22, …<br />Εξαγωνικοί: 1, 6, 15, 28, …<br />Επταγωνικοί: 1, 7, 18, 34, …<br />Οκταγωνικοί: 1, 8, 21, 40, …<br />Ο n-οστός k-γωνικός αριθμός δίνεται από τον τύπο \(\dfrac{(k-2)n^2-(k-4)n}{2}\).</div></div>
</article>
```
Evidence: python with P(k,n) = ((k-2)n²-(k-4)n)/2 gives [[1, 3, 6, 10], [1, 4, 9, 16], [1, 5, 12, 22], [1, 6, 15, 28], [1, 7, 18, 34], [1, 8, 21, 40]] = the captions of the six pictures; the yellow dots were counted by image labelling and agree with the captions.
## 45 — 7238419504157580614
OLD:
```
</span></div></div>
</article>
```
NEW:
```
</span></div><div style="text-align: justify; margin-top: 1em;">Τα έξι γινόμενα έχουν τα ίδια ψηφία με την ίδια κυκλική σειρά. Με τη σειρά πολλαπλασιαστών 1, 5, 4, 6, 2, 3 το ψηφίο 1 μετακινείται κάθε φορά μία θέση δεξιότερα.</div></div>
</article>
```
Evidence: python: 142857*k for k = 1,5,4,6,2,3 = 142857, 714285, 571428, 857142, 285714, 428571; position of the digit 1 = [1, 2, 3, 4, 5, 6]. The post had no sentence.
## 46 — 8860462660219335943
OLD:
```
γλώσσες του κόσμου.</div>
```
NEW:
```
γλώσσες του κόσμου, σε κατάλογο του Mark Rosenfelder (στα αγγλικά).</div>
```
Evidence: https://www.zompist.com/numbers.shtml: "Numbers from 1 to 10 in over 5000 languages / Compiled by Mark Rosenfelder". Link and picture answer 200.
OLD:
```
<div style="text-align: left;">Κάντε κλικ
```
NEW:
```
<div style="text-align: left;">Ο χάρτης δείχνει πού μιλιούνται οι μη ινδοευρωπαϊκές οικογένειες γλωσσών: με γκρι οι περιοχές με άγνωστες ή αταξινόμητες γλώσσες και οι ακατοίκητες.</div><div style="text-align: left;">Κάντε κλικ
```
Evidence: Legend of the picture: "Unknown, unclassified, or uninhabited" (grey); file name nonielng.gif; the legend lists only non-Indo-European families (Eskimo-Aleut … Basque, Burushaski), while the Indo-European area (most of Europe, Iran, N. India) is also grey.
## 47 — 3315688199198045541
OLD:
```
είναι ο μικρότερος αριθμός που μπορεί να γραφεί κατά τον ακόλουθο τρόπο:
```
NEW:
```
γράφεται με τα ψηφία του και με παραγοντικά:
```
Evidence: python: 7 + 3! + (3!)! = 7 + 6 + 720 = 733 is correct. "Smallest number that can be written in this way" is undefined/unsupported: 145 = 1! + 4! + 5! is a smaller number written with factorials of its digits. Prime Curios (https://t5k.org/curios/page.php?short=733) says only "733 = 7 + 3! + 3!! is prime."
OLD:
```
text-align: -webkit-auto;">77</span>
```
NEW:
```
text-align: -webkit-auto;">73</span>
```
Evidence: python: 733² = 537289 = 108² + 725² (True); 773² = 597529 (typo 773 for 733).
## 49 — 1312593222188154629
OLD:
```
 style="margin-left: -10em; margin-right: -10em;"
```
NEW:
```

```
Evidence: Negative margins of -10em on the image link (overflow risk on phones).
OLD:
```
<div style="text-align: center;">Πηγή:
```
NEW:
```
<div style="text-align: justify; margin: 1em 0;">Τα βασικά σημεία του κειμένου της εικόνας: τέλειος λέγεται ο αριθμός που ισούται με το άθροισμα των γνήσιων διαιρετών του, π.χ. \(6=1+2+3\) και \(28=1+2+4+7+14\). Ο Ευκλείδης έδειξε ότι, αν ο \(2^n-1\) είναι πρώτος, τότε ο \(2^{n-1}(2^n-1)\) είναι άρτιος τέλειος· ο Euler απέδειξε ότι έτσι προκύπτουν όλοι οι άρτιοι τέλειοι. Οι πρώτοι της μορφής \(2^p-1\) λέγονται πρώτοι του Mersenne.</div><div style="text-align: justify; margin: 1em 0;"><b>Διόρθωση στην εικόνα:</b> ο \(M_{127}=2^{127}-1\) (39 ψηφία, Lucas, 1876) είναι ο μεγαλύτερος, όχι ο τελευταίος, πρώτος του Mersenne που βρέθηκε χωρίς υπολογιστή. Ακολούθησαν οι \(M_{61}\) (1883), \(M_{89}\) (1911) και \(M_{107}\) (1914). Σήμερα είναι γνωστοί 52 πρώτοι του Mersenne, με μεγαλύτερο τον \(2^{136279841}-1\), που ανακοινώθηκε τον Οκτώβριο του 2024.</div><div style="text-align: center;">Πηγή:
```
Evidence: https://www.mersenne.org/primes/: "2 61 -1 19 1883 Ivan Mikheevich Pervushin", "2 89 -1 27 1911 Jun R. E. Powers", "2 107 -1 33 1914 Jun 11 R. E. Powers", "2 127 -1 39 1876 Jan 10 Édouard Lucas", "2 521 -1 157 1952 Jan 30 Raphael M. Robinson L-L / SWAC". Wikipedia Mersenne_prime raw: "52 Mersenne primes are known. The largest known prime number, 2^136279841 − 1, is a Mersenne prime" (GIMPS, 21 October 2024). sympy: 2^127-1 prime, 39 digits. Current table of mersenne.org fetched 25 Dec 2026 ends with M136279841.
## DUP 34 b36
KEEP 1541321387367124493 (https://www.eisatopon.gr/2023/05/blog-post_837.html, live 200, «Άθροισμα διαδοχικών ακεραίων με ακριβώς 10 τρόπους») / DELETE 3962865009527305587 (#34). Same example (30 = 9+10+11 = 6+7+8+9 = 4+5+6+7+8) and same question; the 2023 post has also a hint and an answer. Difference: the 2023 post additionally asks that the number be a sum of exactly 10 consecutive integers.

## DUP 40 nu7#35
KEEP 3541808009882591622 (https://www.eisatopon.gr/2024/09/7.html, live 200, «Κλάσματα με παρονομαστή 7…») / DELETE 8203083459514637695 (#40). Exactly the same content (1/7 to 6/7); here only as six pictures without the values in text. If you prefer to keep it, the edits above make it correct and readable.

## DUP 41 nu1
KEEP 2676980219108750872 (https://www.eisatopon.gr/2026/10/142857.html, live 200) / DELETE 1121795169031462594 (#41). The nu1 post has all the products ×1 to ×6, the case ×7 and the explanation through 1/7 (also nu2 5739978694168192918, live 200). #41 is only the pictures. If kept, the edits above apply.

## DUP 4 43
KEEP 5041921692112224602 (#4) / DELETE 5961271347932852439 (#43). The picture of #4 contains all three chains of #43 (49999/99998 … 1/2, 3544/7531 = 344/731, 143185/17018560 = 1435/170560) plus 16/64 = 166/664 = … = 0,25, so #4 is a superset. Condition: #4 must get a transcription of its picture (agent A). If agent A prefers #43 (HTML table, readable text), the edit above applies.

## DUP 48 (older post outside this batch)
KEEP 9035693695248217504 (#48) / DELETE 6327401115306543568 (https://www.eisatopon.gr/2011/02/blog-post_4952.html, live 200): its only content is the line 9⁵+17⁵+26⁵+43⁵+58⁵ = 816725493, which is the last line of #48. It belongs to a later batch (2/2011).
## TITLE 35: Γινόμενα 24 × 63 και 42 × 36: Τι συμβαίνει όταν αντιστρέψουμε τα ψηφία;
## TITLE 37: Ο αριθμός 277: Πρώτος, άθροισμα δύο τετραγώνων και υποτείνουσα τριάδας
## TITLE 39: Γινόμενα 7 × 9, 77 × 99, 777 × 999: Ποιοι δύο αριθμοί δίνουν 77.762.223;
## TITLE 44: Πολυγωνικοί αριθμοί σε σχήματα: Από τους τριγωνικούς έως τους οκταγωνικούς
## TITLE 45: Πολλαπλάσια του 142857 επί 1, 5, 4, 6, 2 και 3: Πώς μετακινείται το ψηφίο 1
## TITLE 46: Οι αριθμοί από το 1 έως το 10 σε πάνω από 5000 γλώσσες του κόσμου
## TITLE 47: Ο αριθμός 733: Πρώτος, με παραγοντικά των ψηφίων του και άθροισμα δυνάμεων
## TITLE 49: Τέλειοι αριθμοί και πρώτοι του Mersenne: Ο τύπος του Ευκλείδη και το GIMPS
## UNVERIFIED
none

## NOTES
- Posts for which no TITLE line is given (#34, 36, 38, 40, 41, 42, 43, 48): the present title is correct, descriptive and at most 95 characters, keep it. The present title of #45 is wrong (the post has no «42857 × 5, 4285 × 4»): replaced.
- #34: 30 has exactly 3 representations (odd divisors minus 1); the smallest number with exactly 10 is 59049 = 3^10. No error, no edit.
- #42: all 21 lines correct. The list is not complete: python (all palindromes up to 14 digits) finds also 35853² = 1285437609 and 84648² = 7165283904. The post says «μία λίστα», not all, so no edit.
- #44 / nu1 8885532147378042752 (general formula): different content (dot pictures up to octagonal), keep both.
- #45 has the same six products as #41, but it shows the shifting of the digit 1: keep.
- #48: all sums recomputed, bases and sums use 1–9 exactly once: correct, no edit.
- #49: the text in the picture has one error («Ο τελευταίος αριθμός του Mersenne που ανακαλύφθηκε χωρίς τη βοήθεια υπολογιστή ήταν ο M127»: it is the largest, not the last); the correction is given under the picture. The references [4], [6] in the picture point to nothing.
- Links/pictures checked, all 200: zompist.com/numbers.shtml, zompist nonielng.gif, apeironews.blogspot.com, Wikipedia Lucas-Carmichael, pedagonet balloons, gstatic picture of #36, worldofnumbers bg-044.jpg. No dead link.
- All images 34–49 viewed; #35, 37, 38, 39, 47 are decorative.

## DESC
- 34: Ο 30 γράφεται ως άθροισμα διαδοχικών θετικών ακεραίων με τρεις τρόπους. Ζητείται ένας αριθμός που γράφεται έτσι με δέκα ακριβώς τρόπους.
- 35: Το γινόμενο 24 × 63 είναι 1512. Κάντε και τον πολλαπλασιασμό 42 × 36, με αντεστραμμένα ψηφία, και συγκρίνετε τα δύο αποτελέσματα.
- 36: Κατάλογος με τους πρώτους 500 αριθμούς Fibonacci, από το F(1) έως το F(500), όπου σημειώνονται όσοι είναι πρώτοι αριθμοί.
- 37: Ιδιότητες του αριθμού 277: είναι πρώτος, άθροισμα των τετραγώνων 9² + 14² και υποτείνουσα της πυθαγόρειας τριάδας (115, 252, 277).
- 38: Ιδιότητες του 935: αριθμός Lucas–Carmichael, άθροισμα δυνάμεων των ψηφίων του και άθροισμα διαιρετών 1296, που είναι τέταρτη δύναμη του 6.
- 39: Υπολογίστε τα γινόμενα 7 × 9, 77 × 99 και 777 × 999 και, με βάση το μοτίβο, βρείτε δύο ακέραιους με γινόμενο 77.762.223.
- 40: Τα κλάσματα 1/7 έως 6/7 έχουν στο δεκαδικό τους ανάπτυγμα τα ίδια έξι επαναλαμβανόμενα ψηφία, εκείνα του αριθμού 142857.
- 41: Ο 142857 πολλαπλασιασμένος με 2, 3, 4, 5 και 6 δίνει αριθμούς με τα ίδια ψηφία σε άλλη σειρά, ενώ με το 7 το μοτίβο χαλάει.
- 42: Κατάλογος παλίνδρομων αριθμών που το τετράγωνό τους είναι pandigital, δηλαδή περιέχει όλα τα ψηφία ίσες φορές, όπως ο 97779.
- 43: Κλάσματα όπως το 49/98 όπου η διαγραφή κοινών ψηφίων, αν και λανθασμένη ως μέθοδος, δίνει σωστό αποτέλεσμα.
- 44: Σχήματα με κουκκίδες για τους τέσσερις πρώτους τριγωνικούς, τετραγωνικούς, πενταγωνικούς, εξαγωνικούς, επταγωνικούς και οκταγωνικούς αριθμούς.
- 45: Τα γινόμενα του 142857 με τους αριθμούς 1, 5, 4, 6, 2 και 3, σε σειρά που δείχνει το ψηφίο 1 να αλλάζει θέση κάθε φορά.
- 46: Οι ονομασίες των αριθμών από το 1 έως το 10 σε πάνω από 5000 γλώσσες του κόσμου, με σύνδεσμο προς τον πλήρη κατάλογο.
- 47: Ιδιότητες του αριθμού 733: είναι πρώτος, γράφεται ως 7 + 3! + (3!)! και ως 2² + 27² και είναι υποτείνουσα της τριάδας (108, 725, 733).
- 48: Αθροίσματα δυνάμεων όπου οι βάσεις έχουν όλα τα ψηφία από το 1 έως το 9 και το αποτέλεσμα είναι επίσης αριθμός pandigital.
- 49: Τι είναι οι τέλειοι αριθμοί, πώς συνδέονται με τους πρώτους του Mersenne μέσω του Ευκλείδη και του Euler και τι κάνει το GIMPS.
