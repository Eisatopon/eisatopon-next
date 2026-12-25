## 1 — Ο αριθμός 142857 επί 1, 2, 3, 4, 5, 6: Τα ίδια ψηφία σε
OLD:
```
<div class="separator" style="clear: both; text-align: left;">
```
NEW:
```
<div style="text-align: justify;">Αν πολλαπλασιάσουμε τον $142857$ με τους αριθμούς από το $1$ έως το $6$, παίρνουμε τα ίδια ψηφία με την ίδια κυκλική σειρά και διαφορετική αρχή. Με το $7$ προκύπτουν μόνο εννιάρια:</div>
<div>$$\begin{aligned}142857\times 1&=142857\\ 142857\times 2&=285714\\ 142857\times 3&=428571\\ 142857\times 4&=571428\\ 142857\times 5&=714285\\ 142857\times 6&=857142\\ 142857\times 7&=999999\end{aligned}$$</div>
<div style="text-align: left;">Περισσότερα (στα αγγλικά): 
```
Evidence: python (nu8A calc): [142857, 285714, 428571, 571428, 714285, 857142, 999999] = the 7 lines of the image; x1..x6 are rotations. Also takes the text out of div.separator.

## 2 — Palindromic Numbers
OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div>
<div style="text-align: justify;">Βίντεο για τους παλινδρομικούς αριθμούς, δηλαδή τους αριθμούς που διαβάζονται το ίδιο από αριστερά και από δεξιά, όπως ο $12321$.</div>
```
Evidence: YouTube oEmbed 7Hx7rUpVn9E (alive): "The Numbers That Read The Same Forward And Backward | The Magic Of Palindromic Numbers!", channel Matematickcom Official; str(12321)==str(12321)[::-1].

## 3 — Narcissistic Numbers
OLD:
```
alt="Narcissistic Numbers"
```
NEW:
```
alt="Ναρκισσιστικοί αριθμοί: ορισμός και παραδείγματα"
```
Evidence: English alt text.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">
```
NEW:
```
<div style="text-align: justify;">Ναρκισσιστικός λέγεται ένας θετικός ακέραιος που ισούται με το άθροισμα των ψηφίων του, όταν το καθένα υψωθεί σε δύναμη ίση με το πλήθος των ψηφίων του. Για παράδειγμα:</div>
<div>$$\begin{aligned}1&=1^1\\ 2&=2^1\\ 153&=1^3+5^3+3^3\end{aligned}$$</div>
<div style="text-align: left;">Περισσότερα (στα αγγλικά): 
```
Evidence: Translation of the image; 1+125+27=153. Also takes the text out of div.separator.

## 4 — Το άθροισμα των n πρώτων φυσικών αριθμών
OLD:
```
alt="Το άθροισμα των $n$ πρώτων φυσικών αριθμών"/></a></div>
```
NEW:
```
alt="Το άθροισμα των n πρώτων φυσικών αριθμών"/></a></div>
<div style="text-align: justify;">Στην κινούμενη εικόνα το άθροισμα $S$ γράφεται δύο φορές, τη δεύτερη με αντίστροφη σειρά, και οι δύο γραμμές προστίθενται κατά στήλες:</div>
<div>$$\begin{aligned}S&=1+2+\cdots+(n-1)+n\\ S&=n+(n-1)+\cdots+2+1\\ 2S&=\underbrace{(n+1)+\cdots+(n+1)}_{n}\\ 2S&=n(n+1)\\ S&=\frac{n(n+1)}{2}\end{aligned}$$</div>
```
Evidence: Frames of the 828-frame GIF (seen: S, S reversed, 2S=(n+1)+...+(n+1), 2S=n(n+1), S=n(n+1)/2); checked for n=1..999: True. Raw LaTeX in alt removed.

## 5 — Πυραμίδα παλινδρομικών πρώτων αριθμών
OLD:
```
Ο μαθηματικός  <b><span style="color: #990000;">G. L. Honaker Jr.</span></b>, το  2000, ανακάλυψε μια πυραμίδα παλινδρομικών πρώτων αριθμών:
```
NEW:
```
Ο <b><span style="color: #990000;">G. L. Honaker Jr.</span></b> κατέγραψε το 2000, στην Εγκυκλοπαίδεια Ακέραιων Ακολουθιών (OEIS), μια πυραμίδα παλινδρομικών πρώτων αριθμών:
```
Evidence: OEIS A047076 (https://oeis.org/A047076): "2,30203,133020331,1713302033171,12171330203317121,..." / author line "_G. L. Honaker, Jr._, Jan 26 2000".

OLD:
```
<div style="text-align: center;"><span style="font-size: medium;">$2$</span></div><div style="text-align: center;"><span style="font-size: medium;">$30203$</span></div><div style="text-align: center;"><span style="font-size: medium;">$133020331$</span></div><div style="text-align: center;"><span style="font-size: medium;">$1713302033171$</span></div><div style="text-align: center;"><span style="font-size: medium;">$12171330203317121$</span></div>
```
NEW:
```

```
Evidence: The pyramid was cut in two by the decorative picture; its rows are gathered in one block below it (next edit).

OLD:
```
<div style="text-align: center;"><span style="font-size: medium;">$151217133020331712151$</span></div><div style="text-align: center;"><span style="font-size: medium;">$1815121713302033171215181$</span></div><div style="text-align: center;"><span style="font-size: medium;">$16181512171330203317121518161$</span></div><div style="text-align: center;"><span style="font-size: medium;">$331618151217133020331712151816133$</span></div><div style="text-align: center;"><span style="font-size: medium;">$9333161815121713302033171215181613339$</span></div><div style="text-align: center;"><span style="font-size: medium;">$11933316181512171330203317121518161333911$</span></div>
```
NEW:
```
<div style="overflow-x: auto; margin: 14px 0;"><div style="min-width: max-content; text-align: center; font-family: monospace; font-size: 12px; line-height: 1.7;">2<br/>30203<br/>133020331<br/>1713302033171<br/>12171330203317121<br/>151217133020331712151<br/>1815121713302033171215181<br/>16181512171330203317121518161<br/>331618151217133020331712151816133<br/>9333161815121713302033171215181613339<br/>11933316181512171330203317121518161333911</div></div>
```
Evidence: Rows copied by script from the post; same block as nu7 #49, so that the 41-digit row fits a phone. sympy isprime: all 11 rows prime and palindromic, each contains the previous one.

OLD:
```
Κάθε αριθμός  συνδέεται με το προηγούμενο του αρκεί να διαγράψουμε δυο ψηφία από την αρχή και το τέλος.
```
NEW:
```
Αν από κάθε αριθμό διαγράψουμε δύο ψηφία από την αρχή και δύο από το τέλος, προκύπτει ο προηγούμενός του. Κάθε γραμμή είναι ο μικρότερος παλινδρομικός πρώτος που σχηματίζεται με αυτόν τον τρόπο από την προηγούμενη, και η πυραμίδα σταματά εδώ: με άλλα δύο ψηφία σε κάθε άκρη του τελευταίου αριθμού δεν προκύπτει πρώτος.
```
Evidence: OEIS A047076: "a(n+1) is the smallest palindromic prime containing exactly 2 more digits on each end than the previous term"; sympy rebuild over prefixes 10..99 gives exactly the 11 rows, then "none after 11933316181512171330203317121518161333911".

## 6 — Ο αριθμός 2023 σε διάφορες γραφές
OLD:
```
<td class="tr-caption" style="text-align: center;"></td></tr></tbody></table>
```
NEW:
```
<td class="tr-caption" style="text-align: center;"></td></tr></tbody></table>
<div style="text-align: justify;">Η εικόνα δείχνει τον αριθμό $2023$ γραμμένο με διάφορους τρόπους. Μερικοί από αυτούς:</div>
<ul>
<li>Ανάλυση σε πρώτους παράγοντες: $2023=7\cdot 17\cdot 17$</li>
<li>Πυθαγόρειες τριάδες: $952^2+1785^2=2023^2$ και $1127^2+1680^2=2023^2$</li>
<li>Ιωνικό σύστημα: ͵βκγ΄</li>
<li>Ακροφωνικό σύστημα: ΧΧΔΔΙΙΙ</li>
<li>Λατινικοί αριθμοί: MMXXIII</li>
<li>Σφηνοειδής γραφή (βάση $60$): $33\cdot 60+43$</li>
<li>Μάγια (βάση $20$): $5\cdot 20^2+1\cdot 20+3$</li>
<li>Δυαδικό: $11111100111$</li>
<li>Δωδεκαδικό: $1207$</li>
<li>Δεκαεξαδικό: $7E7$</li>
</ul>
<div style="text-align: justify;">Σημείωση: η Γραμμική Β, που στην εικόνα αποδίδεται στον μινωικό πολιτισμό, είναι η γραφή της μυκηναϊκής ελληνικής.</div>
```
Evidence: python: 952^2+1785^2=4092529, 1127^2+1680^2=4092529, 2023^2=4092529; bin=0b11111100111, hex=0x7e7, 0o12 1207 -> 2023, 33*60+43=2023, 5*400+20+3=2023, 7*17*17=2023. Wikipedia "Linear B" (raw): "a syllabic script that was used for writing in Mycenaean Greek".

OLD:
```
Θ Copyλght: 2023, Καγκουρό Ελλάς
```
NEW:
```
© Copyright: 2023, Καγκουρό Ελλάς
```
Evidence: Corrupted text (Greek letters inside the Latin word).

## 7 — Cullen prime numbers
OLD:
```
The $n$-th <b><span style="color: #990000;">Cullen number</span></b> is equal to $n \times 2^n +1$.
```
NEW:
```
Ο $n$-οστός <b><span style="color: #990000;">αριθμός Cullen</span></b> είναι ο $C_n=n\cdot 2^n+1$. Οι αριθμοί αυτοί πήραν το όνομά τους από τον Ιρλανδό μαθηματικό James Cullen, που τους μελέτησε πρώτος το 1905.
```
Evidence: Wikipedia "Cullen number" (raw): "Cullen numbers were first studied by Irish mathematician James Cullen in 1905."

OLD:
```
<b><span style="color: #990000;">Cullen numbers</span></b> have been studied because they are seldom prime. They are prime for n&nbsp;= 1, 
```
NEW:
```
Οι <b><span style="color: #990000;">αριθμοί Cullen</span></b> είναι σπάνια πρώτοι. Είναι γνωστοί μόνο δεκαέξι πρώτοι αριθμοί Cullen, για $n=1$, 
```
Evidence: OEIS A005849 (revised Nov 01 2026): 16 terms "1,141,4713,5795,6611,18496,32292,32469,59656,90825,262419,361275,481899,1354828,6328548,6679881"; Wikipedia: "The only known Cullen primes, sixteen in all".

OLD:
```
262419</a>,...</div>
```
NEW:
```
262419</a>, 361275, 481899, 1354828, 6328548 και 6679881.</div>
```
Evidence: Same OEIS A005849 line; the 11 terms already in the post agree with it.

OLD:
```
alt="Cullen prime numbers"/>
```
NEW:
```
alt="Κατανομή των υπολοίπων των αριθμών Cullen modulo 2 έως 11"/>
```
Evidence: Translation of alt.

OLD:
```
The first <b><span style="color: #990000;">Cullen numbers</span></b> are 
```
NEW:
```
Οι πρώτοι <b><span style="color: #990000;">αριθμοί Cullen</span></b>, για $n=0,1,2,\dots,16$, είναι οι 
```
Evidence: python (nu8A calc): [1, 3, 9, 25, 65, 161, 385, 897, 2049, 4609, 10241, 22529, 49153, 106497, 229377, 491521, 1048577] = the 17 numbers of the post.

OLD:
```
more terms<span><!--more--></span></a>
```
NEW:
```
περισσότεροι όροι<span><!--more--></span></a>
```
Evidence: Translation.

OLD:
```
Pictorial representation of remainders (mod 2, 3, ...,11) frequency. For a table of values and more details 
```
NEW:
```
Η πρώτη εικόνα δείχνει πόσο συχνά εμφανίζεται κάθε υπόλοιπο στη διαίρεση των αριθμών Cullen με το $2, 3, \dots, 11$. Για πίνακα τιμών και περισσότερες λεπτομέρειες 
```
Evidence: Translation; recomputed frequencies agree with the picture (mod 4: only remainder 1; mod 6: 1,3,5 with 1/3 each; mod 10: odd remainders 1/5 each; mod 3,5,7,9,11 uniform).

OLD:
```
#moduli">click here</a>
```
NEW:
```
#moduli">δείτε εδώ</a>.
```
Evidence: Translation.

OLD:
```
A graph displaying how many <b><span style="color: #990000;">Cullen numbers</span></b> are multiples of the primes p from 2 to 71. In black the ideal line 1/p.
```
NEW:
```
Το διάγραμμα δείχνει τι ποσοστό των <b><span style="color: #990000;">αριθμών Cullen</span></b> είναι πολλαπλάσια κάθε πρώτου $p$ από το $2$ έως το $71$. Με μαύρο σημειώνεται η ιδανική καμπύλη $1/p$.
```
Evidence: Translation (the y axis of the picture is a fraction, 0.02-0.50).

OLD:
```
alt="Cullen prime numbers - Εικόνα 2"
```
NEW:
```
alt="Ποσοστό των αριθμών Cullen που διαιρούνται με τους πρώτους από το 2 έως το 71"
```
Evidence: Translation of alt.

## 8 — Math And The Rise Of Civilization - The Beginning of Nu
OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div>
<div style="text-align: justify;">Το πρώτο επεισόδιο της σειράς «Math And The Rise Of Civilization» του καναλιού MatemáticasTV, με θέμα τις απαρχές των αριθμών.</div>
```
Evidence: YouTube oEmbed DVngFvtZwAU (alive): "Math And The Rise Of Civilization. Ep.01 - The Beginning of Numbers", author MatemáticasTV.

## 9 — Πέντε και έξι έβδομα
OLD:
```
alt="Πέντε και έξι έβδομα"/></a></div>
```
NEW:
```
alt="Τα δεκαδικά ψηφία των 5/7 και 6/7"/></a></div>
<div style="text-align: justify;">Τα κλάσματα $\frac57$ και $\frac67$ έχουν στην περίοδό τους τα ίδια έξι ψηφία, με την ίδια κυκλική σειρά. Τα δύο τελευταία ψηφία της πρώτης περιόδου ($85$) γίνονται τα δύο πρώτα της δεύτερης:</div>
<div>$$\begin{aligned}\frac57&=0{,}\overline{714285}\\[4pt] \frac67&=0{,}\overline{857142}\end{aligned}$$</div>
```
Evidence: python: 5*(10^6-1)/7=714285, 6*(10^6-1)/7=857142; "714285"[-2:]+"714285"[:-2] = 857142.

## 10 — Τελευταίο ψηφίο του n⁵
OLD:
```
Το τελευταίο ψηφίο οποιουδήποτε ακέραιου αριθμού $n^5$ είναι ίσο με το τελευταίο ψηφίο του $n$.
```
NEW:
```
Για κάθε ακέραιο $n$, το τελευταίο ψηφίο του $n^5$ είναι ίσο με το τελευταίο ψηφίο του $n$.
```
Evidence: Clearer wording; (n^5-n)%10==0 for n=-50..49: True

OLD:
```
alt="Τελευταίο ψηφίο του  $n^5$"
```
NEW:
```
alt="Τελευταίο ψηφίο του n⁵"
```
Evidence: Raw LaTeX in alt.

OLD:
```
&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; $9^5=59048$
```
NEW:
```
$9^5=59049$
```
Evidence: python: 9**5 = 59049 (59048 even contradicts the statement); the 20 non-breaking spaces of false indentation removed.

## 11 — Το «τίποτα» έγινε αριθμός
OLD:
```
H έννοια του μηδενός $0$ επισημοποιήθηκε
```
NEW:
```
Η έννοια του μηδενός $0$ ως αριθμού διατυπώθηκε με σαφείς κανόνες
```
Evidence: First letter was Latin H (U+0048). Wikipedia "Brahmagupta" (raw): the BSS "is the earliest known text to treat zero as a number in its own right, rather than as simply a placeholder digit".

OLD:
```
(628 μ.Χ)</b> όρισε το μηδέν και καθιέρωσε αριθμητικούς κανόνες - πρόσθεση, αφαίρεση, πολλαπλασιασμό και διαίρεση με το μηδέν.
```
NEW:
```
(628 μ.Χ.)</b> έδωσε κανόνες για πράξεις με το μηδέν: πρόσθεση, αφαίρεση, πολλαπλασιασμό και διαίρεση. Οι κανόνες του για τη διαίρεση διαφέρουν από τους σημερινούς: έγραφε ότι $0:0=0$, ενώ σήμερα η διαίρεση με το μηδέν δεν ορίζεται.
```
Evidence: Wikipedia "Brahmagupta" (raw): "18.34 ... a zero divided by zero is zero"; "his description of division by zero differs from our modern understanding"; "in modern mathematics division by zero is left undefined"; BSS "dated 628".

## 12 — Γινόμενο τεσσάρων διαδοχικών ακεραίων συν 1: Είναι πάντ
OLD:
```
alt="Ενδιαφέρον μοτίβο"/></a></div>
```
NEW:
```
alt="Γινόμενα τεσσάρων διαδοχικών ακεραίων συν 1"/></a></div>
<div>$$\begin{aligned}1\cdot2\cdot3\cdot4+1&=25=5^2\\ 2\cdot3\cdot4\cdot5+1&=121=11^2\\ 3\cdot4\cdot5\cdot6+1&=361=19^2\end{aligned}$$</div>
```
Evidence: Transcription of the image; python: [25, 121, 361] = [5^2, 11^2, 19^2].

## 13 — Ένας μηχανικός δυαδικός μετρητής. Όμορφη ιδέα!
OLD:
```
alt="Ένας μηχανικός δυαδικός μετρητής. Όμορφη ιδέα!"/></div>
```
NEW:
```
alt="Ξύλινος μηχανικός δυαδικός μετρητής με έξι ψηφία"/></div>
<div style="text-align: justify;">Στην κινούμενη εικόνα, έξι ξύλινα πλακίδια με τα ψηφία $0$ και $1$ μετρούν στο δυαδικό σύστημα: $000000$, $000001$, $000010$, δηλαδή $0$, $1$, $2$. Όταν ένα πλακίδιο γυρίζει από το $1$ στο $0$, παρασύρει και το διπλανό του στα αριστερά (το «κρατούμενο»).</div>
```
Evidence: Frames of the 50-frame GIF: 000000 (0), 000001 (1), 000010 (2); between 1 and 2 the two right-hand tiles turn together.

## 14 — Αριθμοί Taxicab: Ta(1) = 2, Ta(2) = 1729, Ta(3) = 87539
OLD:
```
alt="Taxicab Numbers"/></a></div>
```
NEW:
```
alt="Αριθμοί Taxicab: Ta(1), Ta(2), Ta(3)"/></a></div>
<div style="text-align: justify;">Ο $n$-οστός αριθμός Taxicab, $\text{Ta}(n)$, είναι ο μικρότερος αριθμός που γράφεται ως άθροισμα δύο θετικών κύβων με $n$ διαφορετικούς τρόπους. Οι τρεις πρώτοι είναι:</div>
<div>$$\begin{aligned}\text{Ta}(1)&=2=1^3+1^3\\[4pt] \text{Ta}(2)&=1729\\ &=1^3+12^3\\ &=9^3+10^3\\[4pt] \text{Ta}(3)&=87539319\\ &=167^3+436^3\\ &=228^3+423^3\\ &=255^3+414^3\end{aligned}$$</div>
```
Evidence: python: exhaustive search a,b<450: least sums with 1, 2, 3 representations = [2, 1729, 87539319]; [87539319, 87539319, 87539319]

## 15 — Short articles in Recreational Mathematics
OLD:
```
alt="Short articles in Recreational Mathematics"
```
NEW:
```
alt="Σύντομα άρθρα για τα ψυχαγωγικά μαθηματικά"
```
Evidence: English alt text.

OLD:
```
These short articles are intended for quick reading and enjoyment.&nbsp;
```
NEW:
```
Δέκα σύντομα άρθρα του Santanu Bandyopadhyay (Indian Institute of Technology Bombay) για τα ψυχαγωγικά μαθηματικά, γραμμένα για γρήγορη και ευχάριστη ανάγνωση. Είναι στα αγγλικά, σε μορφή PDF:
```
Evidence: First page of RM1.pdf-RM10.pdf (all HTTP 200): "Santanu Bandyopadhyay / Department of Energy Science and Engineering / Indian Institute of Technology Bombay"; the 10 PDF titles agree with the 10 link texts.


## DUP 1 5739978694168192918
KEEP 5739978694168192918 (nu2, https://www.eisatopon.gr/2026/08/142857.html, live) / DELETE 1 (2499108147414555670). The nu2 post has the same table x1 to x6 as text plus the explanation with 1/7 (also in nu1 2676980219108750872); #1 is one picture and a Wikipedia link, its only extra is x7 = 999999. The edits above are for the case that you keep it.
## DUP 9 3541808009882591622
KEEP 3541808009882591622 (nu7 #35, https://www.eisatopon.gr/2024/09/7.html, live) / DELETE 9 (4896363628484530401). nu7 #35 lists all six fractions 1/7 to 6/7 with the same remark; #9 is only a picture with 5/7 and 6/7. Edits given for the case that you keep it.
## DUP 10 3048618275023018716
KEEP 3048618275023018716 (ta1, https://www.eisatopon.gr/2026/10/blog-post_817.html, live) / DELETE 10 (7653940195445012826). Same statement, there with proof and examples; also in ta4 4603042335000573255 (https://www.eisatopon.gr/2025/05/n5.html) and nu7 #24 8799331043654773151. If you keep #10, the 59048 edit is necessary.
## DUP 16 2437432656837430417
KEEP 2437432656837430417 (b228, https://www.eisatopon.gr/2025/01/189.html, live) / DELETE 16 (5389037839051415801). Same puzzle with the same example 46, 47, 48; the b228 post also has hint and proof. #16 has no answer and only a decorative picture. No errors in #16.
## DUP 5 5114915512947101033
KEEP 5 (7689323020205498543) / DELETE 5114915512947101033 (https://www.eisatopon.gr/2011/03/blog-post_1999.html, live, outside this batch). The 2011 post is the same list of 11 numbers with only the name of Honaker, no explanation.


## TITLE 1: Ο αριθμός 142857 επί 1, 2, 3, 4, 5, 6: Τα ίδια ψηφία σε κυκλική σειρά
## TITLE 2: Παλινδρομικοί αριθμοί: Τι είναι οι αριθμοί που διαβάζονται ίδια και ανάποδα (βίντεο)
## TITLE 3: Ναρκισσιστικοί αριθμοί: Ορισμός και το παράδειγμα 153 = 1³ + 5³ + 3³
## TITLE 4: Το άθροισμα 1 + 2 + 3 + … + n: Πώς αποδεικνύεται ο τύπος σε κινούμενη εικόνα
## TITLE 5: Πυραμίδα με 11 παλινδρομικούς πρώτους αριθμούς: Από το 2 έως έναν 41ψήφιο
## TITLE 6: Ο αριθμός 2023 σε αρχαία συστήματα αρίθμησης, Braille, Μορς και άλλες βάσεις
## TITLE 7: Αριθμοί Cullen n·2ⁿ + 1: Για ποιες τιμές του n είναι πρώτοι;
## TITLE 8: Οι απαρχές των αριθμών: Τα μαθηματικά και η άνοδος του πολιτισμού (βίντεο)
## TITLE 9: Κλάσματα 5/7 και 6/7: Τα ίδια δεκαδικά ψηφία σε κυκλική μετατόπιση
## TITLE 10: Τελευταίο ψηφίο του n⁵: Είναι ίδιο με του n; Παραδείγματα από το 1⁵ έως το 9⁵
## TITLE 11: Πώς το μηδέν έγινε αριθμός: Οι κανόνες του Brahmagupta το 628 μ.Χ.
## TITLE 12: Γινόμενο τεσσάρων διαδοχικών ακεραίων συν 1: Είναι πάντα τέλειο τετράγωνο;
## TITLE 13: Ξύλινος μηχανικός μετρητής που μετρά στο δυαδικό σύστημα (κινούμενη εικόνα)
## TITLE 14: Αριθμοί Taxicab: Ta(1) = 2, Ta(2) = 1729, Ta(3) = 87539319 ως αθροίσματα δύο κύβων
## TITLE 15: Ψυχαγωγικά μαθηματικά: Δέκα σύντομα άρθρα σε PDF για κυκλικούς, τέλειους αριθμούς κ.ά.
## TITLE 16: Κύβοι τριών διαδοχικών αριθμών: Γιατί τα ψηφία τους δίνουν πάντα 189;

## UNVERIFIED
None.

## NOTES
- #0 skipped as instructed. No DRAFT.
- #6 image: everything recomputed and right (Pythagorean triples, 7·17·17, cuneiform 33·60+43, Maya 5-1-3, binary, 1207 in base 12, 7E7, Braille, Morse) except the caption "Γραμμική Β (Μινωικός πολιτισμός)": Linear B writes Mycenaean Greek. A note under the image says so. The Chinese form leaves out the zero (零) between thousands and tens; Wikipedia "Chinese numerals" calls it there "optional, but preferred", so it is not an error.
- #14 (picture with Ta(1), Ta(2), Ta(3)) is contained in nu7 #33 155055618494833372, which has Ta(1) to Ta(6). Kept because its title answers a different search and the transcription makes it a usable short note; delete it if you want one taxicab post only. #17 is about the Hardy–Ramanujan story (agent B).
- #13 and nu7 #5 3986535036611357990 show similar wooden counters, but different GIFs (six tiles counting 0–2, eight tiles counting 0–15): both kept.
- #12 and ta12 7986742656157472082 (2014) treat the same theorem; #12 also asks about squares of primes: both kept. For your information, the prime pattern breaks at n=6: 6·7·8·9+1 = 3025 = 55². The post asks this as a question, so the answer was not added.
- #3: nu2 posts 643373371518351147 and 2474054819488383237 are about particular narcissistic numbers; #3 is the definition: kept.
- #7: numbersaplenty.com answers 403 to curl (bot block, not dead). The whole English text is translated.
- #2, #8: the videos exist (oEmbed), their content was not watched; the sentences use only the YouTube titles.
- #11 image: decorative collage of formulas with meaningless or misplaced formulas (e.g. the quadratic formula has the exponent 2 outside its place); not essential.
- All links of #1, #3, #6, #15 answer 200.

## DESC
- 1: Τα γινόμενα του 142857 με τους αριθμούς από το 1 έως το 7: έξι κυκλικές μεταθέσεις των ίδιων ψηφίων και στο τέλος μόνο εννιάρια.
- 2: Βίντεο για τους παλινδρομικούς αριθμούς, που διαβάζονται το ίδιο από αριστερά και από δεξιά.
- 3: Τι είναι οι ναρκισσιστικοί αριθμοί: ο ορισμός τους με παραδείγματα τους αριθμούς 1, 2 και 153.
- 4: Κινούμενη εικόνα που δείχνει πώς βρίσκουμε το άθροισμα 1 + 2 + … + n γράφοντάς το δύο φορές, τη δεύτερη με αντίστροφη σειρά.
- 5: Η πυραμίδα του Honaker με 11 παλινδρομικούς πρώτους αριθμούς, όπου κάθε γραμμή έχει δύο ψηφία περισσότερα σε κάθε άκρη.
- 6: Ο αριθμός 2023 σε αρχαία ελληνικά και άλλα συστήματα γραφής, σε Braille και κώδικα Μορς, και στις βάσεις 2, 12 και 16.
- 7: Οι αριθμοί Cullen n·2ⁿ + 1, οι τιμές του n για τις οποίες είναι πρώτοι και η κατανομή των υπολοίπων τους.
- 8: Βίντεο για τις απαρχές των αριθμών, το πρώτο επεισόδιο της σειράς «Math And The Rise Of Civilization».
- 9: Τα κλάσματα 5/7 και 6/7 έχουν τα ίδια έξι ψηφία στην περίοδό τους, με την ίδια κυκλική σειρά.
- 10: Για κάθε ακέραιο n το τελευταίο ψηφίο του n⁵ είναι ίδιο με του n, με παραδείγματα από το 1 έως το 9.
- 11: Ο Ινδός μαθηματικός Brahmagupta έδωσε το 628 μ.Χ. κανόνες για τις πράξεις με το μηδέν στο έργο Brahmasphutasiddhanta.
- 12: Το γινόμενο τεσσάρων διαδοχικών θετικών ακεραίων συν 1: είναι πάντα τέλειο τετράγωνο και μάλιστα τετράγωνο πρώτου αριθμού;
- 13: Κινούμενη εικόνα ενός ξύλινου μηχανικού μετρητή με έξι πλακίδια που μετρά στο δυαδικό σύστημα.
- 14: Οι τρεις πρώτοι αριθμοί Taxicab, 2, 1729 και 87539319, γραμμένοι ως αθροίσματα δύο κύβων.
- 15: Δέκα σύντομα άρθρα σε PDF, στα αγγλικά, για ψυχαγωγικά μαθηματικά: κυκλικοί αριθμοί, αρμονική σειρά, μαγικό εξάγωνο και άλλα.
- 16: Υψώνουμε τρεις διαδοχικούς ακεραίους στον κύβο και προσθέτουμε τα ψηφία: τα τρία τελικά ψηφία είναι πάντα 1, 8 και 9. Γιατί;
