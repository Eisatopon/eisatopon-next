# pd5 group B: posts 18–33 (17 skipped)

## 18 — De Méré
OLD:
```
O Chevalier de Meré (1607-1684), γάλλος ευγενής και διάσημος παίκτης τυχερών παιχνιδιών στα μέσα του 17ου αιώνα, 
```
NEW:
```
Ο Antoine Gombaud, γνωστός ως Chevalier de Méré (1607–1684), Γάλλος συγγραφέας που δεν ήταν ευγενής αλλά υιοθέτησε τον τίτλο του ιππότη, και παίκτης τυχερών παιχνιδιών, 
```
Evidence: https://en.wikipedia.org/wiki/Antoine_Gombaud : «Antoine Gombaud, alias Chevalier de Méré, (1607 – 29 December 1684) was a French writer … Although he was not a nobleman, he adopted the title chevalier (knight)».

OLD:
```
alt="Τα παράδοξα του Chevαlier de Mere"
```
NEW:
```
alt="Δύο ζεύγη ζαριών με την επιγραφή The Paradox of the Chevalier de Mere"
```
Evidence: Greek α inside «Chevalier»; picture viewed.

OLD:
```
ότι θα φέρει τουλάχιστον δύο εξάρια $(6,6)$ σε $24$ ζαριές
```
NEW:
```
ότι θα φέρει τουλάχιστον μία φορά διπλό εξάρι $(6,6)$ σε $24$ ζαριές
```
Evidence: The bet is «at least one sonnez (i.e., double-six) with 24 throws of a pair of dice»: https://www.columbia.edu/~pg2113/index_files/Gorroochurn-Errors%20of%20Probability.pdf (Gorroochurn, The American Statistician 65, 2011)

OLD:
```
Το κακό είναι ότι στη δεύτερη περίπτωση έχανε. Τότε έσπευσε να συμβουλευτεί τον Pascal.</div>
```
NEW:
```
Το κακό είναι ότι στη δεύτερη περίπτωση έχανε. Τότε έσπευσε να συμβουλευτεί τον Pascal, ο οποίος έγραψε για το πρόβλημα στον Fermat στις 29 Ιουλίου 1654.</div>
<div style="text-align: justify;">Η εξήγηση: η πιθανότητα να μη φέρουμε κανένα $6$ σε τέσσερις ζαριές είναι $\left(\tfrac56\right)^4$ και να μη φέρουμε κανένα διπλό εξάρι σε $24$ ζαριές είναι $\left(\tfrac{35}{36}\right)^{24}$. Άρα τα δύο στοιχήματα κερδίζονται με πιθανότητα</div>
<div style="text-align: center;">$$\begin{aligned}1-\left(\tfrac56\right)^4&amp;=\tfrac{671}{1296}\approx 0{,}5177\\ 1-\left(\tfrac{35}{36}\right)^{24}&amp;\approx 0{,}4914\end{aligned}$$</div>
<div style="text-align: justify;">Το πρώτο είναι ευνοϊκό, το δεύτερο όχι. Με $25$ ζαριές η πιθανότητα γίνεται περίπου $0{,}5055$. Οι πιθανότητες δεν πολλαπλασιάζονται απλώς με το πλήθος των δοκιμών.</div>
```
Evidence: The post never explained the first paradox. mpmath: 1-(5/6)^4 = 0.517746913…, 1-(35/36)^24 = 0.491403876…, 1-(35/36)^25 = 0.505531546…; 1296-625 = 671. Letter: «In a letter Pascal addressed to Fermat, dated July 29, 1654», «24 is to 36 … as 4 is to 6»: https://www.columbia.edu/~pg2113/index_files/Gorroochurn-Errors%20of%20Probability.pdf (Gorroochurn, The American Statistician 65, 2011)

OLD:
```
<a href="https://users.auth.gr/~cmoi/e-book%20on%20Probability-I/Docs/Section01/old_gamers_law.pdf">παλιός νόμος των παικτών</a>
```
NEW:
```
παλιός νόμος των παικτών: ο αριθμός των δοκιμών που χρειάζονται για πιθανότητα τουλάχιστον $\tfrac12$ θεωρείται αντιστρόφως ανάλογος της πιθανότητας επιτυχίας σε μία δοκιμή. Από $4\cdot\tfrac16=n\cdot\tfrac1{36}$ βγαίνει $n=24$, ενώ το σωστό είναι $n=25$
```
Evidence: Dead link: HTTP 404 with plain curl. Definition: «the Old Gambler’s Rule states that the critical values of two games are in inverse proportion as their respective probabilities of winning. Using C1 = 4 … we get C2 = 24 … the correct critical value is … 25»: https://www.columbia.edu/~pg2113/index_files/Gorroochurn-Errors%20of%20Probability.pdf (Gorroochurn, The American Statistician 65, 2011)

OLD:
```
Doubleday &amp; Combany, Inc.
```
NEW:
```
Doubleday &amp; Company, Inc.
```
Evidence: Typo.

OLD:
```
και άλλοι έξι για εμφάνιση του $12$. οι:
```
NEW:
```
και άλλοι έξι για εμφάνιση του $12$, οι:
```
Evidence: Typo.

OLD:
```
$6-5-1. 6-4-2, 6, -3-3, 5-5-2, 5-4-3, 4-4-4$
```
NEW:
```
6-5-1, 6-4-2, 6-3-3, 5-5-2, 5-4-3, 4-4-4
```
Evidence: Broken list, and hyphens rendered as minus signs in a line too wide for a phone; enumeration gives exactly these 6 unordered triples with sum 12 (and 6 with sum 11).

OLD:
```
$6-4-1, 6-3-2, 5-5-1, 5-4-2, 5-3-3, 4-4-3$
```
NEW:
```
6-4-1, 6-3-2, 5-5-1, 5-4-2, 5-3-3, 4-4-3
```
Evidence: Hyphens rendered as minus signs in one unbreakable line (538 px wide at a 390 px screen). Enumeration confirms the 6 triples.

OLD:
```
(6,4,1), (6,1,4), (4,6,1), (4,1,6), (1,6,4), 
```
NEW:
```
(6,4,1)$, $(6,1,4)$, $(4,6,1)$, $(4,1,6)$, $(1,6,4)$, $
```
Evidence: Line too wide for a phone: one formula split into six.

OLD:
```
Έθεσε το πρόβλημα στον Pascal. ο οποίος έλυσε σωστά το πρόβλημα καθορίζοντας
```
NEW:
```
Λέγεται ότι έθεσε το πρόβλημα στον Pascal, ο οποίος το έλυσε σωστά καθορίζοντας
```
Evidence: Punctuation; the attribution to Pascal has no source that I could find (see UNVERIFIED), so it is softened.

OLD:
```
το σύνολο των 63=216 διατεταγμένων τριάδων
```
NEW:
```
το σύνολο των $6^3=216$ διατεταγμένων τριάδων
```
Evidence: Lost exponent: 6^3 = 216.

OLD:
```
$(α, β, γ), α, β, γ = 1, 2, 3, 4, 5$ ή $6$,
```
NEW:
```
$(\alpha,\beta,\gamma)$ με $\alpha,\beta,\gamma\in\{1,2,3,4,5,6\}$,
```
Evidence: LaTeX clean-up. Number of unordered triples computed: 56.

OLD:
```
(1.4,6)$.
```
NEW:
```
(1,4,6)$.
```
Evidence: Typo (1.4,6).

OLD:
```
θέτοντας $Ρ(11)$ ή $Ρ(12)$ την
```
NEW:
```
θέτοντας $P(11)$ ή $P(12)$ την
```
Evidence: Greek capital rho inside math.

OLD:
```
$Ρ(11) =27/216$ και $Ρ(12) = 25/216$.
```
NEW:
```
$P(11)=27/216$ και $P(12)=25/216$.
```
Evidence: Greek capital rho inside math. Enumeration of 216 throws: sum 11 → 27, sum 12 → 25.

OLD:
```
Άρα $Ρ(11): Ρ(12) = 27: 25$ που σημαίνει ότι το $11$ εμφανίζεται συχνότερα από το $12$, όπως σωστά παρατήρησε ο de Mere.</div>
```
NEW:
```
Άρα $P(11):P(12)=27:25$, που σημαίνει ότι το $11$ εμφανίζεται συχνότερα από το $12$, όπως σωστά παρατήρησε ο de Méré. Το ίδιο ερώτημα για τα αθροίσματα από $9$ έως $12$ το είχε λύσει ήδη ο Γαλιλαίος, γύρω στο $1620$.</div>
```
Evidence: Gorroochurn, Some Laws (https://www.columbia.edu/~pg2113/index_files/Gorroochurn-Some%20Laws.pdf): «the total number of ways for the scores 9, 10, 11 and 12 are 25, 27, 27, and 25 respectively … Galileo gave the solution in his 1620 probability paper».

## 19 — Logical paradox (English)
OLD:
```
A paradox is a statement that, despite apparently sound reasoning from true premises, leads to a self-contradictory or a logically unacceptable conclusion. As an example we can use the egg and chicken paradox.The paradoxes concerning the notion of a set are called logical paradoxes.
```
NEW:
```
Το <b>παράδοξο της κάρτας</b> το πρότεινε το 1913 ο Άγγλος μαθηματικός Philip Jourdain. Σε μια κάρτα είναι τυπωμένες δύο προτάσεις:</div>
<div style="text-align: center;"><b>Μπροστά:</b> Η πρόταση στην άλλη πλευρά της κάρτας είναι ΑΛΗΘΗΣ.<br /><b>Πίσω:</b> Η πρόταση στην άλλη πλευρά της κάρτας είναι ΨΕΥΔΗΣ.</div>
<div style="text-align: justify;">Ποια από τις δύο λέει την αλήθεια;<span><!--more--></span></div>
<div style="text-align: justify;">
```
Evidence: English text replaced by a Greek one (see NOTES 19). https://mathshistory.st-andrews.ac.uk/Biographies/Jourdain/ : «In 1913 Jourdain proposed the card paradox. This was a card on one side of which was printed: The sentence on the other side of this card is TRUE. On the other side … FALSE.»

OLD:
```
alt="What is Logical Paradox?"
```
NEW:
```
alt="Σκίτσο: η κότα ή το αβγό, ποιο έγινε πρώτο;"
```
Evidence: Picture viewed: «Which came first, [chicken] or the [egg]».

OLD:
```
Paradoxes have been in Mathematics since a long time. The earliest one, which I know is “Parallel Postulate by Euclid”. For two thousand years, many attempts were made to prove the parallel postulate using Euclid’s first four postulates. <span><!--more--></span>Many of them being accepted as proofs for long periods until the mistake was found. Invariably the mistake was assuming some ‘obvious’ property which turned out to be equivalent to the fifth postulate! For more information check <a href="https://www.youtube.com/watch?v=nsZsd5qtbo4">https://www.youtube.com/watch?v=nsZsd5qtbo4</a></div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">In this blog post , I will be specifically looking at three paradoxes :</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">1 — Barber Paradox</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">The barber is the “one who shaves all those, and those only, who do not shave themselves.” The question is, does the barber shave himself?</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Answering this question results in a contradiction. The barber cannot shave himself as he only shaves those who do not shave themselves. As such, if he shaves himself he ceases to be a barber. Conversely, if the barber does not shave himself, then he fits into the group of people who would be shaved by the barber, and thus, as the barber, he must shave himself.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">This Paradox is actually derived from Russell’s paradox — “Consider the set A of all those sets X such that X is not a member of X. Clearly, by definition, A is a member of A if and only if A is not a member of A. So, if A is a member of A, the A is also not a member of A; and if A is not a member of A, then A is a member of A. In any case, A is a member of A and A is not a member of A.” <a href="https://www.youtube.com/watch?v=FK3kifY-geM">Check this out</a> for a better understanding.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">2 — Jourdain’s Card Paradox</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Suppose there is a card with statements printed on both sides:</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Front:The sentence on the other side of this card is TRUE.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Back:The sentence on the other side of this card is FALSE.If the first statement is true, then so is the second. But if the second statement is true, then the first statement is false. It follows that if the first statement is true, then the first statement is false.</div><div style="text-align: justify;">If the first statement is false, then the second is false, too. But if the second statement is false, then the first statement is true. It follows that if the first statement is false, then the first statement is true.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Hence trying to assign a truth value to either of them leads to a paradox!</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">3— The Paradox of Epimenides the Cretan</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">According to Thomas Fowler (1869) the paradox is as follows: “Epimenides the Cretan says, ‘that all the Cretans are liars,’ but Epimenides is himself a Cretan; therefore he is himself a liar. But if he be a liar, what he says is untrue, and consequently the Cretans are veracious; but Epimenides is a Cretan, and therefore what he says is true; saying the Cretans are liars, Epimenides is himself a liar, and what he says is untrue. Thus we may go on alternately proving that Epimenides and the Cretans are truthful and untruthful.”</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">This paradox can actually be solved just by adjusting our assumptions! In the above paradox, we are assuming that a liar will always tell a lie which may not be true in all the cases. If we suspend it, then the Epimenides will tell the truth at some point.</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">But actually there is an ambiguity with the paradox. Those of you who are familiar with Propositional Logic would have noticed it. The mistake made by Thomas Fowler above is to think that the negation of “all Cretans are liars” is “all Cretans are honest” (a paradox) when in fact the negation is “there exists a Cretan who is honest”, or “not all Cretans are liars”!</div><div style="text-align: justify;"><br /></div><div style="text-align: justify;">Lastly, I would like to point out one important observation/property about these paradoxes. All of these either have a sense of self-reference or circular definitions which actually make it undecidable!</div><div style="text-align: justify;">Πηγή:&nbsp;<a href="https://medium.com/@nikhil07prakash/logical-paradoxes-in-mathematics-2b41f2e3c292">medium</a>
```
NEW:
```
Ας δοκιμάσουμε και τις δύο περιπτώσεις:</div>
<ul>
<li>Αν η μπροστινή πρόταση είναι αληθής, τότε είναι αληθής και η πίσω. Η πίσω όμως λέει ότι η μπροστινή είναι ψευδής.</li>
<li>Αν η μπροστινή είναι ψευδής, τότε και η πίσω είναι ψευδής. Άρα δεν ισχύει ότι η μπροστινή είναι ψευδής, δηλαδή η μπροστινή είναι αληθής.</li>
</ul>
<div style="text-align: justify;">Και στις δύο περιπτώσεις καταλήγουμε σε αντίφαση: δεν μπορούμε να δώσουμε τιμή αλήθειας σε καμία από τις δύο προτάσεις. Καμία δεν μιλά άμεσα για τον εαυτό της, όπως συμβαίνει στο «αυτή η πρόταση είναι ψευδής». Η καθεμία παραπέμπει στην άλλη, και έτσι σχηματίζεται ένας <b>κύκλος αναφορών</b>. Ένα είδος κύκλου υπάρχει και στο γνωστό ερώτημα «η κότα ή το αβγό;».</div>
<div style="text-align: justify;">Η κυκλική αναφορά δεν δίνει πάντα παράδοξο. Αν και οι δύο πλευρές έγραφαν «η άλλη πρόταση είναι ΨΕΥΔΗΣ», θα υπήρχαν δύο συνεπείς λύσεις: η μία πρόταση αληθής και η άλλη ψευδής.</div>
<div style="text-align: justify;">Συγγενικά παράδοξα στο ιστολόγιο: <a href="https://www.eisatopon.gr/2026/09/russell_01678553126.html">ο κουρέας του Russell</a> και <a href="https://www.eisatopon.gr/2026/08/blog-post_22.html">ο Επιμενίδης ο Κρητικός</a>.
```
Evidence: https://en.wikipedia.org/wiki/Card_paradox : «variant of the liar paradox constructed by Philip Jourdain»; «Neither of the sentences employs (direct) self-reference, instead this is a case of circular reference». Truth table by script: (F=B, B=¬F) has 0 solutions; (F=¬B, B=¬F) has 2 solutions. Both internal links checked: HTTP 200.

## 20 — Τροχός του Αριστοτέλη (GIF)
OLD:
```
alt="Aristotle’s Wheel Paradox"
```
NEW:
```
alt="Τέσσερις ομόκεντροι κύκλοι ξετυλίγονται σε ίσα ευθύγραμμα τμήματα"
```
Evidence: GIF of 301 frames viewed at 0, 60, 120, 180, 240, 300.

OLD:
```
 <a href="http://www.malinc.se/math/geogebra/measurementen.php">GeoGebra - Measurement</a>.
```
NEW:
```

<p>Τέσσερις ομόκεντροι κύκλοι είναι κολλημένοι μεταξύ τους και κυλούν μαζί. Σε μία πλήρη στροφή ο καθένας αφήνει πίσω του ένα ευθύγραμμο τμήμα, και τα τέσσερα τμήματα βγαίνουν ίσα. Έχουν λοιπόν όλοι οι κύκλοι την ίδια περιφέρεια;</p>
<p>Όχι. Αυτό είναι το <b>παράδοξο του τροχού του Αριστοτέλη</b>. Μόνο ο εξωτερικός κύκλος, με ακτίνα \(R\), κυλά χωρίς να γλιστρά, και το κέντρο προχωρά κατά \(2\pi R\). Ένας εσωτερικός κύκλος με ακτίνα \(r\) έχει περιφέρεια μόνο \(2\pi r\). Το υπόλοιπο της διαδρομής, \(2\pi(R-r)\), το καλύπτει γλιστρώντας πάνω στη δική του ευθεία.</p>
<p>Παράδειγμα: στην εικόνα οι ακτίνες είναι περίπου ανάλογες των 1, 2, 3, 4. Για τον μικρότερο κύκλο, με \(r=\tfrac{R}{4}\), η κύλιση δίνει μόνο το \(\tfrac14\) της διαδρομής και η ολίσθηση τα άλλα \(\tfrac34\).</p>
<p>Μπορείτε να δοκιμάσετε και την <a href="https://www.eisatopon.gr/2026/08/blog-post_134.html">διαδραστική εφαρμογή για τον τροχό του Αριστοτέλη</a>.</p>
```
Evidence: The post had no text. The link redirects (meta refresh) to dynamictextandlatexen.php, a GeoGebra tutorial on text and measurement that has no word «wheel», «concentric» or «circumference»: removed. Pixels of the GIF: radii about 16, 31, 47, 63 (1:2:3:4), distance 457−66 = 391 ≈ 2π·62.5 = 392.7. (2πR−2πr)/(2πR) = 3/4 for r = R/4. Internal link: HTTP 200.

## 21 — 1 = 1/2 = 0, Grandi
OLD:
```
alt="$1 = \dfrac{1}{2} = 0$"
```
NEW:
```
alt="1 = 1/2 = 0"
```
Evidence: Raw LaTeX in alt.

OLD:
```
μια άπειρη ακολουθία αριθμών και να καταλήξετε σε κάτι πεπερασμένο
```
NEW:
```
άπειρους αριθμούς και να καταλήξετε σε κάτι πεπερασμένο
```
Evidence: Machine translation.

OLD:
```
Με άλλο τρόπο, $\dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8}...$ απλώνεται στο άπειρο και ισούται με ένα.
```
NEW:
```
Με άλλα λόγια, το άπειρο άθροισμα $\dfrac{1}{2}+\dfrac{1}{4}+\dfrac{1}{8}+\cdots$ ισούται με $1$.
```
Evidence: Machine translation; geometric series (1/2)/(1−1/2) = 1.

OLD:
```
$1-1+1-1+1-1...$
```
NEW:
```
$1-1+1-1+1-1+\cdots$
```
Evidence: Notation.

OLD:
```
Παίρνοντας τους αριθμούς με τη σειρά δείχνει ότι δεν αθροίζουν τίποτα.
```
NEW:
```
Αν προσθέτουμε τους αριθμούς με τη σειρά, βλέπουμε ότι δεν καταλήγουν σε κανένα συγκεκριμένο άθροισμα.
```
Evidence: Original: «Taking the numbers in sequence shows they don't add up to anything» (https://engines.egr.uh.edu/episode/2928).

OLD:
```
Ας ξεκινήσουμε προσθέτοντας τους δύο πρώτους όρους$- 1$ μείον $1$ - αυτό είναι 0.
```
NEW:
```
Ας ξεκινήσουμε προσθέτοντας τους δύο πρώτους όρους: $1$ μείον $1$ κάνει $0$.
```
Evidence: Dash read as a minus sign («−1 μείον 1» is −2). Original: «adding the first two terms — 1 minus 1 — that's 0».

OLD:
```
Και με λίγη ακόμα δουλειά μπορούμε να υποστηρίξουμε ότι είναι $\dfrac{1}{2}$. Σωστά $-\dfrac{1}{2}$. Η αλγεβρική μας διαίσθηση μας οδηγεί σε λάθος δρόμο.
```
NEW:
```
Αρκεί να αφήσουμε έξω τον πρώτο όρο: $1+(-1+1)+(-1+1)+\cdots=1$. Και με λίγη ακόμα δουλειά μπορούμε να υποστηρίξουμε ότι είναι $\dfrac{1}{2}$: βάζουμε $x=1$ στη σειρά $\dfrac{1}{1+x}=1-x+x^2-x^3+\cdots$, που όμως ισχύει μόνο για $|x|\lt 1$. Η αλγεβρική μας διαίσθηση μας οδηγεί σε λάθος δρόμο.
```
Evidence: Wrong value: the text says «Σωστά −1/2»; original: «it's 1/2. That's right — 1/2.» The two derivations are in the notes of the same page (episode/2928); MacTutor gives the substitution x=1 as Grandi's: https://mathshistory.st-andrews.ac.uk/Biographies/Grandi/

OLD:
```
Ο Grandi ήταν ένας καταξιωμένος μαθηματικός, αλλά ήταν επίσης Ιησουίτης. Όταν απέδειξε ότι το άθροισμα ήταν και $04 και $\dfrac{1}{2}$, διακήρυξε ότι αυτό έδειχνε ότι ο Θεός μπορούσε να δημιουργήσει κάτι από το τίποτα.
```
NEW:
```
Ο Grandi ήταν ένας καταξιωμένος μαθηματικός, αλλά ήταν επίσης μοναχός, του τάγματος των Καμαλδολιτών. Αφού το άθροισμα έβγαινε και $0$ και $\dfrac{1}{2}$, ισχυρίστηκε ότι αυτό έδειχνε πώς ο Θεός μπορούσε να δημιουργήσει τον κόσμο από το τίποτα. Η λογοκρισία αφαίρεσε το σχόλιο από το βιβλίο του $1703$, αλλά μπήκε στη δεύτερη έκδοση, το $1710$.
```
Evidence: Not a Jesuit (he only studied at the Jesuit college of Cremona). https://mathshistory.st-andrews.ac.uk/Biographies/Grandi/ : «Guido Grandi was a Camaldolese monk»; «In the first draft of the work, Grandi claimed that since the sum of infinitely many 0s equaled 1/2 he had proved that God could create the word out of nothing. The censor … required the removal of the comment»; «Grandi published a second edition in 1710 and this time he was allowed to include the comment». Also broken math «$04».

OLD:
```
Μιλώντας χαλαρά, όταν μια άπειρη ακολουθία αριθμών προσθέτει κάτι πεπερασμένο, συνήθως δεν αντιμετωπίζουμε προβλήματα. Όταν δεν αθροίζεται, όπως το άλμα από το $1$ στο $0$ ή το σύνολο που τρέχει στο άπειρο, τα φαινομενικά σωστά επιχειρήματα δεν είναι.
```
NEW:
```
Μιλώντας χαλαρά, όταν ένα άπειρο άθροισμα συγκλίνει σε έναν πεπερασμένο αριθμό, μπορούμε να ομαδοποιούμε τους όρους του χωρίς πρόβλημα. Όταν δεν συγκλίνει, όπως το άθροισμα που πηδά από το $1$ στο $0$ ή εκείνο που τρέχει στο άπειρο, επιχειρήματα που μοιάζουν σωστά δεν είναι. Με τον συνηθισμένο ορισμό, λοιπόν, η σειρά του Grandi δεν έχει άθροισμα. Το $\dfrac{1}{2}$ της αποδίδεται μόνο με γενικευμένες μεθόδους άθροισης, όπως του Cesàro, που παίρνει τον μέσο όρο των μερικών αθροισμάτων (<a href="https://www.eisatopon.gr/2026/12/grandi-1-1-1-1.html">δείτε εδώ αναλυτικά</a>).
```
Evidence: Resolution was vague. Grouping keeps the sum of a convergent series (a subsequence of partial sums). Partial sums 1,0,1,0,…; their means tend to 1/2 (https://en.wikipedia.org/wiki/Grandi%27s_series). Internal link: HTTP 200, treats Cesàro and Abel.

OLD:
```
Όμως με λίγη άλγεβρα γυμνασίου μπορούμε να δείξουμε ότι ισούται με $-\dfrac{1}{12}$.
```
NEW:
```
Όμως με λίγη σχολική άλγεβρα μπορούμε να «δείξουμε» ότι ισούται με $-\dfrac{1}{12}$, με πράξεις που δεν επιτρέπονται σε σειρές που αποκλίνουν.
```
Evidence: Original notes (episode/2928): «the 'proofs' given below are fallacious since arithmetic rules are applied in ways that, while perfectly valid for finite sums, are unacceptable for many infinite sums».

OLD:
```
<span style="color: #990000;"><u>H μετάφραση έγινε από το Google Translate.</u></span>
```
NEW:
```
Μετάφραση και επιμέλεια κειμένου του Andy Boyd (University of Houston).
```
Evidence: Author named on the source page; the text has now been corrected.

## 22 — Άρθρο για τον Simpson
OLD:
```
alt="ΠΙΘΑΝΟΚΡΑΤΙΚΗ ΑΙΤΙΟΤΗΤΑ: Πλαισιακή ομοφωνία και τα παράδοξα του Simpson (pdf)"
```
NEW:
```
alt="Η πρώτη σελίδα του άρθρου των Μπισκετζή και Ψύλλου για τα παράδοξα του Simpson"
```
Evidence: Alt describes the picture.

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Κάντε κλικ στην εικόνα.</div>
```
NEW:
```
<p>Κάντε κλικ στην εικόνα για να διαβάσετε το άρθρο των Νίκου Μπισκετζή και Στάθη Ψύλλου από το περιοδικό <i>Νεύσις</i> (PDF, σαρωμένες σελίδες).</p>
<p>Το ερώτημα είναι πότε μπορούμε να πούμε ότι το Α είναι αιτία του Ε, αν το μόνο που βλέπουμε είναι ότι το Α αυξάνει την πιθανότητα του Ε. Τα <b>παράδοξα του Simpson</b> δείχνουν τη δυσκολία: μια σχέση που ισχύει σε κάθε υποομάδα μπορεί να αντιστραφεί στο σύνολο.</p>
<p>Ένα παράδειγμα του άρθρου με υποψηφίους δύο πανεπιστημιακών τμημάτων:</p>
<ul>
<li>Πρώτο τμήμα: πέτυχαν 8 από τις 33 γυναίκες (24%) και 4 από τους 21 άνδρες (19%).</li>
<li>Δεύτερο τμήμα: πέτυχαν 20 από τις 24 γυναίκες (83%) και 28 από τους 36 άνδρες (78%).</li>
<li>Σύνολο: πέτυχαν 28 από τις 57 γυναίκες (49%) και 32 από τους 57 άνδρες (56%).</li>
</ul>
<p>Οι γυναίκες έχουν καλύτερο ποσοστό σε κάθε τμήμα αλλά χειρότερο συνολικά, γιατί οι περισσότερες διάλεξαν το δύσκολο τμήμα. Η θεωρία της <b>πλαισιακής ομοφωνίας</b> ζητά το Α να αυξάνει την πιθανότητα του Ε σε κάθε ομοιογενές δείγμα χωριστά, όχι απλώς στο σύνολο. Οι συγγραφείς εξετάζουν πού αυτό αρκεί και πού όχι.</p>
```
Evidence: The post had no text (and the sentence stood inside div.separator). PDF opened: HTTP 200, %PDF-1.5, 9 scanned spreads, pp. 16–33; first page: authors and «αποδέκτες του περιοδικού ΝΕΥΣΙΣ»; p. 22 table 2 with 4/21, 28/36, 32/57 and 8/33, 20/24, 28/57; p. 24 «ΘΠΟ: Ο παράγων Α είναι αιτία του Ε αν και μόνο αν P(Ε/Α&K_j)>P(Ε/K_j) για κάθε K_j». Computed: 8/33=0.242, 4/21=0.190, 20/24=0.833, 28/36=0.778, 28/57=0.491, 32/57=0.561.

## 23 — Arrow
OLD:
```
<div style="text-align: justify;">Παίρνοντας αφορμή από τις προσεχείς βουλευτικές εκλογές στην Κύπρο, επιστρέφω μετά από περισσότερο από ένα χρόνο απραξίας με ένα καινούργιο άρθρο.</div>
```
NEW:
```
<div style="text-align: justify;"><i>Του Δημήτρη Χριστοφίδη (Μάιος 2011)</i></div><div style="text-align: justify;">Αφορμή για το άρθρο ήταν οι βουλευτικές εκλογές στην Κύπρο.</div>
```
Evidence: Outdated sentence without an author («προσεχείς», «επιστρέφω»). Source page: «Άρθρο δημοσιεύτηκε στις 17 Μαΐου, 2011 από Δημήτρης Χριστοφίδης».

OLD:
```
alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow"/>
```
NEW:
```
alt="Βέλος σχηματισμένο από λέξεις, με την επιγραφή Arrow Paradox"/>
```
Evidence: Picture viewed: wordplay arrow, English inscription only.

OLD:
```
Θα παρουσιάσω λοιπόν ένα εκλογικό παράδοξο το οποίο ανακαλύφθηκε από τον οικονομολόγο
```
NEW:
```
Θα παρουσιάσω λοιπόν ένα εκλογικό παράδοξο το οποίο ανακάλυψε ο οικονομολόγος
```
Evidence: Grammar, together with the next edit.

OLD:
```
Kenneth Arrow</a> ο οποίος το 1972 τιμήθηκε και με το βραβείο Νόμπελ.
```
NEW:
```
Kenneth Arrow</a>, ο οποίος το 1972 τιμήθηκε και με το βραβείο Νόμπελ Οικονομικών (μαζί με τον John Hicks).
```
Evidence: https://en.wikipedia.org/wiki/Kenneth_Arrow : Nobel Memorial Prize in Economic Sciences with John Hicks in 1972.

OLD:
```
να ληφθεί πρόνοια για οποιοδήποτε αριθμό υποψηφίων.
```
NEW:
```
να ληφθεί πρόνοια για οποιοδήποτε αριθμό υποψηφίων (από τρεις και πάνω: με δύο αρκεί η απλή πλειοψηφία).
```
Evidence: With two candidates majority satisfies (3)–(5), so the impossibility needs at least 3. Brute force, 3 candidates: 2 voters, 64 rules with (3)+(4), transitive only 2 (the dictators); 3 voters, 262144 rules, transitive only 3 (the dictators).

OLD:
```
Να κατατάσσονται οι υποψήφιοι αλφαβητικα!
```
NEW:
```
Να κατατάσσονται οι υποψήφιοι αλφαβητικά!
```
Evidence: Typo.

OLD:
```
Ο μαθηματικός προτείνει να μπει ο ακόλουθος όρος</div>
```
NEW:
```
Ο μαθηματικός προτείνει να μπει ο ακόλουθος όρος:</div>
```
Evidence: Punctuation.

OLD:
```
Η τελική κατάταξη να είναι ότι ψηφίσει ο ίδιος!
```
NEW:
```
Η τελική κατάταξη να είναι ό,τι ψηφίσει ο ίδιος!
```
Evidence: Spelling ό,τι.

OLD:
```
μπαίνει και ένας πέμπτος όρος</div>
```
NEW:
```
μπαίνει και ένας πέμπτος όρος:</div>
```
Evidence: Punctuation.

OLD:
```
Θα ονομάζουμε μια ομάδα ατόμων «κλίκα» αν υπάρχουν δύο υποψήφιοι Α και Β ώστε όταν όλα τα μέλη της κλίκας προτιμούν τον Α από τον Β, τότε στην τελική κατάταξη ο Α παίρνει πιο ψηλή θέση από τον Β. Για παράδειγμα, το σύνολο όλων των ψηφοφόρων είναι μια κλίκα. Αν μια κλίκα αποτελείται από μόνο ένα άτομο τότε θα ονομάζουμε αυτό το άτομο «ημιδικτάτορα». Η απόδειξη βασίζεται στους ακόλουθους δυο ισχυρισμούς:
```
NEW:
```
Θα ονομάζουμε μια ομάδα ατόμων «κλίκα» αν υπάρχουν δύο υποψήφιοι Α και Β ώστε όταν όλα τα μέλη της κλίκας προτιμούν τον Α από τον Β και όλοι οι άλλοι τον Β από τον Α, τότε στην τελική κατάταξη ο Α παίρνει πιο ψηλή θέση από τον Β. Για παράδειγμα, το σύνολο όλων των ψηφοφόρων είναι μια κλίκα. Αν μια κλίκα αποτελείται από μόνο ένα άτομο τότε θα ονομάζουμε αυτό το άτομο «ημιδικτάτορα». Η απόδειξη βασίζεται στους ακόλουθους δυο ισχυρισμούς:
```
Evidence: Definition gap in the proof: it is only shown that x wins when all others vote the opposite, but «κλίκα»/«δικτάτορας» were defined for every vote of the others. With this (standard) definition step (α) is complete: in its profile everybody outside X prefers Β to Α, everybody except x prefers Β to Γ, and everybody outside X∖{x} prefers Γ to Α.

OLD:
```
Για να αποδείξουμε το (α), παίρνουμε μια κλίκα <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=X&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 2"/> με τον μικρότερο αριθμό ατόμων. Θα αποδείξουμε πως η κλίκα αποτελείται από ένα μόνο άτομο. Ας υποθέσουμε πως δεν ισχύει αυτό. Έστω Α,Β υποψήφιοι ώστε όποτε η κλίκα <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=X&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 3"/> προτιμά τον Α από τον Β, τότε στην τελική κατάταξη ο Α είναι πάνω από τον Β, και έστω Γ ένας τρίτος υποψήφιος. Έστω <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 4"/> ένα μέλος της κλίκας. Έστω λοιπόν ότι σε μια εκλογική διαδικασία έχουμε τις εξής προτιμήσεις:
```
NEW:
```
Για να αποδείξουμε το (α), παίρνουμε μια κλίκα $X$ με τον μικρότερο αριθμό ατόμων. Θα αποδείξουμε πως η κλίκα αποτελείται από ένα μόνο άτομο. Ας υποθέσουμε πως δεν ισχύει αυτό. Έστω Α,Β υποψήφιοι ώστε όποτε η κλίκα $X$ προτιμά τον Α από τον Β και όλοι οι άλλοι τον Β από τον Α, τότε στην τελική κατάταξη ο Α είναι πάνω από τον Β, και έστω Γ ένας τρίτος υποψήφιος. Έστω $x$ ένα μέλος της κλίκας. Έστω λοιπόν ότι σε μια εκλογική διαδικασία έχουμε τις εξής προτιμήσεις:
```
Evidence: Same definition; 24 small remote pictures of the letters X, x replaced by LaTeX.

OLD:
```
– Ο x προτιμά τον Α από τον Β και τον Γ από τον Α. (Δηλαδή ψηφίζει Β&lt;Α&lt;Γ.)
```
NEW:
```
– Ο $x$ προτιμά τον Α από τον Β και τον Γ από τον Α. (Δηλαδή ψηφίζει Β&lt;Α&lt;Γ.)
```
Evidence: Notation.

OLD:
```
– Κάθε μέλος του <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=X&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 5"/> εκτός από τον <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 6"/> ψηφίζει Γ&lt;Β&lt;Α.
```
NEW:
```
– Κάθε μέλος του $X$ εκτός από τον $x$ ψηφίζει Γ&lt;Β&lt;Α.
```
Evidence: Formula pictures to LaTeX.

OLD:
```
Ποια είναι λοιπόν η σχετική κατάταξη των Α,Β,Γ; Σίγουρα θα έχουμε Β&lt;Α αφού κάθε μέλος του <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=X&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 7"/> προτιμά τον Α από τον Β. Αν Β&lt;Γ τότε ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 8"/> είναι ημιδικτάτορας αφού όλοι οι άλλοι προτιμάνε τον Β από τον Γ. Άρα μπορούμε να υποθέσουμε ότι στην τελική κατάταξη έχουμε Γ&lt;Β&lt;Α και άρα Γ&lt;Α. Αλλά τότε το <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=X+%5Csetminus+%5C%7Bx%5C%7D&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 9"/> αποτελεί κλίκα αφού όποτε προτιμάει τον Α από τον Γ τότε στην τελική κατάταξη ο Α είναι πιο πάνω από τον Γ. Αυτό όμως είναι άτοπο αφού ήδη βρήκαμε κλίκα με λιγότερα άτομα από την <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=X&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 10"/>.
```
NEW:
```
Ποια είναι λοιπόν η σχετική κατάταξη των Α,Β,Γ; Σίγουρα θα έχουμε Β&lt;Α αφού κάθε μέλος του $X$ προτιμά τον Α από τον Β και όλοι οι άλλοι το αντίθετο. Αν Β&lt;Γ τότε ο $x$ είναι ημιδικτάτορας αφού όλοι οι άλλοι προτιμάνε τον Β από τον Γ. Άρα μπορούμε να υποθέσουμε ότι στην τελική κατάταξη έχουμε Γ&lt;Β&lt;Α και άρα Γ&lt;Α. Αλλά τότε το $X\setminus\{x\}$ αποτελεί κλίκα αφού τα μέλη του προτιμούν τον Α από τον Γ, όλοι οι άλλοι τον Γ από τον Α, και στην τελική κατάταξη ο Α είναι πιο πάνω από τον Γ. Αυτό όμως είναι άτοπο αφού ήδη βρήκαμε κλίκα με λιγότερα άτομα από την $X$.
```
Evidence: Formula pictures to LaTeX; the sentences follow the definition above.

OLD:
```
Μένει να δείξουμε το (β). Έστω λοιπόν ένας ημιδικτάτορας <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 11"/> και δυο υποψήφιοι Α και Β ώστε όταν ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 12"/> προτιμάει τον Α από τον Β τότε και στην τελική κατάταξη ο Α είναι πάνω από τον Β. Θα γράφουμε ότι ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 13"/> είναι (Α,Β)-δικτάτορας. Αρκεί (από το (4)) να δείξουμε ότι για κάθε δυο υποψηφίους Γ και Δ ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 14"/> είναι (Γ,Δ)-δικτάτορας.
```
NEW:
```
Μένει να δείξουμε το (β). Έστω λοιπόν ένας ημιδικτάτορας $x$ και δυο υποψήφιοι Α και Β ώστε όταν ο $x$ προτιμάει τον Α από τον Β και όλοι οι άλλοι τον Β από τον Α, τότε στην τελική κατάταξη ο Α είναι πάνω από τον Β. Θα γράφουμε ότι ο $x$ είναι (Γ,Δ)-δικτάτορας αν ο Γ βγαίνει πάνω από τον Δ κάθε φορά που ο $x$ τον προτιμά, όπως και αν ψηφίσουν οι άλλοι. Αρκεί (από το (4)) να δείξουμε ότι για κάθε δυο υποψηφίους Γ και Δ ο $x$ είναι (Γ,Δ)-δικτάτορας.
```
Evidence: Definition gap in the proof: it is only shown that x wins when all others vote the opposite, but «κλίκα»/«δικτάτορας» were defined for every vote of the others. Now a dictator is one for every vote of the others.

OLD:
```
(β1) Για κάθε υποψήφιο Γ (διαφορετικό από τον Α), ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 15"/> είναι (Α,Γ)-δικτάτορας: Πράγματι αν ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 16"/> ψηφίσει Α&gt;Β&gt;Γ και όλοι οι άλλοι ψηφοφόροι ψηφίσουν Β&gt;Γ&gt;Α στην τελική κατάταξη πρέπει να έχουμε Α&gt;Β (αφού ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 17"/> είναι (Α,Β)-δικτάτορας) και Β&gt;Γ (από το (3)) άρα και Α&gt;Γ.
```
NEW:
```
(β1) Για κάθε υποψήφιο Γ (διαφορετικό από τον Α), ο $x$ είναι (Α,Γ)-δικτάτορας: Πράγματι αν ο $x$ ψηφίσει Α&gt;Β&gt;Γ και όλοι οι άλλοι ψηφοφόροι βάλουν πρώτο τον Β (και τους Α, Γ με όποια σειρά θέλουν), στην τελική κατάταξη πρέπει να έχουμε Α&gt;Β (αφού ο $x$ είναι ημιδικτάτορας για τους Α, Β) και Β&gt;Γ (από το (3)), άρα και Α&gt;Γ. Η σχετική σειρά των Α, Γ στις ψήφους των άλλων ήταν ελεύθερη, οπότε από το (4) ο $x$ είναι (Α,Γ)-δικτάτορας. Για Γ=Β επαναλαμβάνουμε το ίδιο με τους Β, Γ σε εναλλαγμένους ρόλους.
```
Evidence: Definition gap in the proof: it is only shown that x wins when all others vote the opposite, but «κλίκα»/«δικτάτορας» were defined for every vote of the others. Others: Β>Α, Β>Γ, order of Α,Γ free. A>Β (semi-dictator), Β>Γ (3) ⇒ Α>Γ for any order of the others; for Β: x votes Α>Γ>Β, others Γ first ⇒ Α>Β.

OLD:
```
(β2) Για κάθε δυο υποψηφίους Γ και Δ (διαφορετικούς από τον Α), ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 18"/> είναι (Γ,Δ)-δικτάτορας: Πράγματι αν ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 19"/> ψηφίσει Γ&gt;Α&gt;Δ και όλοι οι άλλοι ψηφοφόροι ψηφίσουν Δ&gt;Γ&gt;Α στην τελική κατάταξη πρέπει να έχουμε Α&gt;Δ (αφού ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 20"/> είναι (Α,Δ)-δικτάτορας) και Γ&gt;Α (από το (3)) άρα και Γ&gt;Δ.
```
NEW:
```
(β2) Για κάθε δυο υποψηφίους Γ και Δ (διαφορετικούς από τον Α), ο $x$ είναι (Γ,Δ)-δικτάτορας: Πράγματι αν ο $x$ ψηφίσει Γ&gt;Α&gt;Δ και όλοι οι άλλοι ψηφοφόροι ψηφίσουν Γ&gt;Α (με τον Δ όπου θέλουν), στην τελική κατάταξη πρέπει να έχουμε Α&gt;Δ (αφού ο $x$ είναι (Α,Δ)-δικτάτορας) και Γ&gt;Α (από το (3)), άρα και Γ&gt;Δ.
```
Evidence: Definition gap in the proof: it is only shown that x wins when all others vote the opposite, but «κλίκα»/«δικτάτορας» were defined for every vote of the others. Α>Δ by (β1), Γ>Α by (3) ⇒ Γ>Δ, with Γ,Δ free among the others.

OLD:
```
(β3) Δουλεύοντας με παρόμοιο τρόπο, βρίσκουμε ότι για κάθε δυο υποψηφίους Γ και Δ (διαφορετικούς από τον Β), ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 21"/> είναι (Γ,Δ)-δικτάτορας.
```
NEW:
```
(β3) Για κάθε δυο υποψηφίους Γ και Δ (διαφορετικούς από τον Β), ο $x$ είναι (Γ,Δ)-δικτάτορας: Αν ο $x$ ψηφίσει Γ&gt;Β&gt;Δ και όλοι οι άλλοι Β&gt;Δ (με τον Γ όπου θέλουν), τότε Γ&gt;Β (από τα (β1) και (β2)) και Β&gt;Δ (από το (3)), άρα Γ&gt;Δ.
```
Evidence: The omitted step written out: Γ>Β from (β1) if Γ=Α, from (β2) otherwise; Β>Δ by (3).

OLD:
```
(β4) Μένει να δείξουμε ότι ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 22"/> είναι (Β,Α)-δικτάτορας. Πράγματι αν Γ ένας άλλος υποψήφιος, ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 23"/> ψηφίσει Β&gt;Γ&gt;Α και όλοι οι άλλοι ψηφίσουν Γ&gt;Α&gt;Β τότε αφού ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 24"/> είναι (Β,Γ)-δικτάτορας η τελική κατάταξη θα είναι Β&gt;Γ&gt;Α και άρα ο <img style="display:inline-block;vertical-align:middle;margin:0 2px;height:auto;width:auto;max-width:100%;" src="https://s0.wp.com/latex.php?latex=x&amp;bg=ffffff&amp;fg=333333&amp;s=0&amp;c=20201002" alt="Δημοκρατία ή … δικτατορία; – Το παράδοξο του Arrow - Εικόνα 25"/> είναι (Β,Α)-δικτάτορας.
```
NEW:
```
(β4) Μένει να δείξουμε ότι ο $x$ είναι (Β,Α)-δικτάτορας. Πράγματι αν Γ ένας άλλος υποψήφιος, ο $x$ ψηφίσει Β&gt;Γ&gt;Α και όλοι οι άλλοι ψηφίσουν Γ&gt;Α (με τον Β όπου θέλουν), τότε, αφού ο $x$ είναι (Β,Γ)-δικτάτορας από το (β2) και όλοι προτιμούν τον Γ από τον Α, η τελική κατάταξη θα είναι Β&gt;Γ&gt;Α, και άρα ο $x$ είναι (Β,Α)-δικτάτορας.
```
Evidence: Definition gap in the proof: it is only shown that x wins when all others vote the opposite, but «κλίκα»/«δικτάτορας» were defined for every vote of the others. Β>Γ by (β2), Γ>Α by (3) ⇒ Β>Α, with Α,Β free among the others.

OLD:
```
christofides</a></div>
```
NEW:
```
«Αποδείξεις από το βιβλίο», το ιστολόγιο του Δ. Χριστοφίδη</a>. Στον ορισμό της κλίκας και στα βήματα (β1)–(β4) έχουν γίνει μικρές συμπληρώσεις.</div>
```
Evidence: Blog name from the source page (HTTP 200); the reader is told that the proof was completed.

## 24 — Banach–Tarski
OLD:
```
Το παράδοξο Banach-Tarski"/></a></div></div>
```
NEW:
```
Μια πράσινη μπάλα χωρίζεται σε κομμάτια που σχηματίζουν δύο ίδιες μπάλες"/></a></div></div>
```
Evidence: Alt text; picture viewed.

OLD:
```
παράδοξο Μπάναχ-Τάρσκι  είναι εύκολο
```
NEW:
```
παράδοξο Μπάναχ-Τάρσκι είναι εύκολο
```
Evidence: Double space.

OLD:
```
alt="Το παράδοξο Banach-Tarski - Εικόνα 2"
```
NEW:
```
alt="Φωτογραφία του Stefan Banach"
```
Evidence: Alt.

OLD:
```
>Stephan Banach</span>
```
NEW:
```
>Stefan Banach</span>
```
Evidence: https://en.wikipedia.org/wiki/Banach–Tarski_paradox links to Stefan Banach.

OLD:
```
Σου δίνω ένα μαχαίρι και σου ζητώ να το κόψεις σε πέντε κομμάτια.
```
NEW:
```
Σας δίνω ένα μαχαίρι και σας ζητώ να την κόψετε σε πέντε κομμάτια.
```
Evidence: Singular/plural mix; the ball is feminine.

OLD:
```
πώς θα επαναφέρετε τα κομμάτια μαζί. Τώρα σας προκαλώ με την παρακάτω εργασία.<span><!--more--></span>
```
NEW:
```
πώς θα ενώσετε ξανά τα κομμάτια. Τώρα σας προκαλώ με το παρακάτω πρόβλημα.
```
Evidence: Machine translation; second jump-break marker.

OLD:
```
alt="Το παράδοξο Banach-Tarski - Εικόνα 3"
```
NEW:
```
alt="Φωτογραφία του Alfred Tarski"
```
Evidence: Alt.

OLD:
```
Και δεν μπορείς να τεντώσεις τίποτα. Απλώς κόψτε και αναδιατάξτε.
```
NEW:
```
Και δεν μπορείτε να τεντώσετε τίποτα. Απλώς κόψτε και αναδιατάξτε.
```
Evidence: Singular/plural mix.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjG0TAEM6TqsJ6lJVTKC9TFbFMMfaZm99mSwRXxrC6TQiVNM8DbyLi11qmZ2uu6xKxEq2B2RdxOKWNL88BnPvs9FPMFTPT3dsMhKqOLx8o-hbr_4te1POl-zBiESpTaYG_4vpAXg6LN0LuDpOqc0sdZVdDlxu8C_FJvO4E9QTBbz7krVi5iWtQ9msgPIe8Q/s1600/3200-Banach-Tarski%20paradox.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="352" data-original-width="1600" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjG0TAEM6TqsJ6lJVTKC9TFbFMMfaZm99mSwRXxrC6TQiVNM8DbyLi11qmZ2uu6xKxEq2B2RdxOKWNL88BnPvs9FPMFTPT3dsMhKqOLx8o-hbr_4te1POl-zBiESpTaYG_4vpAXg6LN0LuDpOqc0sdZVdDlxu8C_FJvO4E9QTBbz7krVi5iWtQ9msgPIe8Q/s1600/3200-Banach-Tarski%20paradox.png" alt="Το παράδοξο Banach-Tarski - Εικόνα 4"/></a></div>
```
NEW:
```

```
Evidence: The same picture a second time (md5 of the two files identical: 89abcd4244d08910e4d9ae6949236557).

OLD:
```
Σε αυτό το σημείο μάλλον νομίζεις ότι δεν με έχεις καταλάβει. Αλλά έχεις. Κόψτε, αναδιατάξτε τα κομμάτια και voila - δύο μπάλες
```
NEW:
```
Σε αυτό το σημείο μάλλον νομίζετε ότι δεν με έχετε καταλάβει. Αλλά με έχετε. Κόψτε, αναδιατάξτε τα κομμάτια και ορίστε: δύο μπάλες
```
Evidence: Singular/plural mix.

OLD:
```
τα πέντε κομμάτια, ή σετ, που χρειαζόμαστε
```
NEW:
```
τα πέντε κομμάτια, ή σύνολα, που χρειαζόμαστε
```
Evidence: Original «pieces, or sets».

OLD:
```
που μπορούν να κατασκευαστούν μόνο μαθηματικά.
```
NEW:
```
που ορίζονται μόνο με μαθηματικό τρόπο, με τη βοήθεια του αξιώματος της επιλογής. Τα κομμάτια είναι τόσο ακανόνιστα σύνολα σημείων που δεν ορίζεται ο όγκος για όλα. Γι’ αυτό δεν υπάρχει αντίφαση με τη διατήρηση του όγκου. Το πέντε είναι και ο ελάχιστος αριθμός κομματιών, όπως απέδειξε ο Raphael Robinson το 1947.
```
Evidence: The sentence requested from pd2_rep_A «DUP 16», made precise: https://en.wikipedia.org/wiki/Banach–Tarski_paradox : «some of the pieces used in the paradoxical decomposition are non-measurable sets, so the notion of volume … is not defined»; «It can be proven using the axiom of choice»; «1947: Raphael M. Robinson proved that five pieces suffice, and that fewer than five do not».

OLD:
```
με άπειρο αριθμό δωματίων με την ένδειξη 1, 2, 3 και ούτω καθεξής. Σαφώς, εάν όλα
```
NEW:
```
με άπειρα δωμάτια, αριθμημένα 1, 2, 3 και ούτω καθεξής. Φαίνεται πως, εάν όλα
```
Evidence: Machine translation; «σαφώς» contradicts the next sentence.

OLD:
```
να μετακινηθούν στο δωμάτιο έναν αριθμό υψηλότερο από το δωμάτιο στο οποίο βρίσκονται
```
NEW:
```
να μετακινηθούν στο δωμάτιο με τον αμέσως επόμενο αριθμό
```
Evidence: Machine translation; original «the room one number higher».

OLD:
```
όταν τα χωρίζουμε σε δύο ομάδες, δίνουμε στα κομμάτια της κάθε ομάδας μια μικρή περιστροφή με τον σωστό τρόπο, τα κομμάτια
```
NEW:
```
όταν τα χωρίσουμε σε δύο ομάδες και στρίψουμε τα κομμάτια της κάθε ομάδας με τον σωστό τρόπο, τα κομμάτια
```
Evidence: Machine translation; original «give the pieces in each group a little twist in just the right way».

OLD:
```
προέρχεται από τους κανόνες που αποδέχονται και εργάζονται οι περισσότεροι μαθηματικοί.
```
NEW:
```
προκύπτει από τους κανόνες που αποδέχονται και με τους οποίους εργάζονται οι περισσότεροι μαθηματικοί.
```
Evidence: Grammar.

OLD:
```
<span style="color: #990000;"><u>H μετάφραση έγινε από το Google Translate.</u></span>
```
NEW:
```
Μετάφραση και επιμέλεια κειμένου του Andy Boyd (University of Houston).
```
Evidence: Author on the source page; text corrected.

OLD:
```
<a href="https://engines.egr.uh.edu/episode/3200">εδώ</a>.</div>
```
NEW:
```
<a href="https://engines.egr.uh.edu/episode/3200">εδώ</a>.<br />Για την απόδειξη: <a href="http://www.math.ntua.gr/~sofia/dissertations/Kiouvrekis.pdf">Γ. Κιουβρέκης, Το παράδοξο του Banach–Tarski: προεκτάσεις και συνέπειες</a> (2008, 33 σελίδες, PDF).</div>
```
Evidence: Link line requested from pd3_rep_B «DUP 28»; checked again: HTTP 200.

## 26 — Αλβέρτος της Σαξονίας (βίντεο)
OLD:
```
<div style="text-align: center;">&lt;<div style="margin:18px auto;
```
NEW:
```
<div style="text-align: center;"><div style="margin:18px auto;
```
Evidence: Stray «<».

OLD:
```
width:100%;"></iframe></div></div>
```
NEW:
```
width:100%;"></iframe></div></div>
<p>Φανταστείτε ένα ξύλινο δοκάρι με τετράγωνη διατομή 1 × 1, που αρχίζει κάπου και δεν τελειώνει ποτέ. Το κόβουμε σε κύβους με ακμή 1. Παίρνουμε έναν κύβο, τον περιβάλλουμε με άλλους ώστε να γίνει κύβος 3 × 3 × 3, μετά 5 × 5 × 5 και ούτω καθεξής. Κάθε στάδιο χρειάζεται πεπερασμένο πλήθος κύβων (1, 27, 125, …) και το δοκάρι δίνει πάντα όσους λείπουν.</p>
<p>Έτσι το ίδιο ξύλο, χωρίς να προστεθεί τίποτα, φτάνει για να γεμίσει ολόκληρο τον χώρο. Αυτό είναι το παράδοξο που αποδίδεται στον <b>Αλβέρτο της Σαξονίας</b>, φιλόσοφο του 14ου αιώνα. Με σημερινούς όρους, οι κύβοι του δοκαριού και οι κύβοι του χώρου είναι και οι δύο αριθμήσιμα άπειροι, άρα αντιστοιχίζονται ένας προς έναν.</p>
<p>Το βίντεο είναι στα ελληνικά, από το κανάλι MaTh Me Up (παρουσίαση, σκίτσα και κείμενο: Φώτης Καραμπουτάκης).</p>
```
Evidence: Bare video. oembed: alive, «Άπειρο: Το παράδοξο του Αλβέρτου της Σαξονίας», MaTh Me Up; description: «Παρουσίαση/Σκίτσα/Κείμενο: Καραμπουτάκης Φώτης». Paradox: J. Burkardt, https://people.math.sc.edu/Burkardt/presentations/infinity_2011_upg.pdf p. 14: «Albert of Saxony considered a wooden beam that was infinitely long … if we start with one cube, then pack … around that … we gradually build a cube that fills up the whole world!». Cubes: 1, 27, 125 = 1³, 3³, 5³ (own computation; the slide’s layer numbers 8, 18 are wrong and were not used). 14th century: https://plato.stanford.edu/entries/albert-saxony/

## 28 — 2 = √2
OLD:
```
<blockquote class="twitter-tweet"><p lang="en"
```
NEW:
```
<p>Σε ένα τετράγωνο με πλευρά 1, η διαδρομή πάνω στις δύο πλευρές έχει μήκος 2. Τη σπάμε σε σκαλοπάτια γύρω από τη διαγώνιο: τα οριζόντια κομμάτια έχουν πάντα άθροισμα 1 και τα κατακόρυφα 1, άρα το μήκος μένει 2, όσα σκαλοπάτια κι αν κάνουμε. Τα σκαλοπάτια όμως πλησιάζουν όλο και περισσότερο τη διαγώνιο, που έχει μήκος \(\sqrt2\approx 1{,}414\). Μήπως λοιπόν \(2=\sqrt2\);</p>
<blockquote class="twitter-tweet"><p lang="en"
```
Evidence: Only an English tweet; statement in Greek added. n steps of 1/n: n·(1/n)+n·(1/n)=2 for every n; √2 = 1.41421….

OLD:
```
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>
```
NEW:
```
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>
<p><b>Πού είναι το λάθος;</b> Με \(n\) σκαλοπάτια η μέγιστη απόσταση από τη διαγώνιο είναι \(\frac{1}{n\sqrt2}\) και τείνει στο 0. Οι τεθλασμένες γραμμές συγκλίνουν πράγματι στη διαγώνιο, τα μήκη τους όμως όχι: η ακολουθία των μηκών είναι 2, 2, 2, … και έχει όριο το 2. Το ότι δύο γραμμές είναι κοντά δεν σημαίνει ότι έχουν παραπλήσιο μήκος, γιατί το μήκος εξαρτάται και από την κατεύθυνση. Τα σκαλοπάτια δεν γίνονται ποτέ παράλληλα στη διαγώνιο.</p>
<p>Με το ίδιο τέχνασμα «αποδεικνύεται» ότι <a href="https://www.eisatopon.gr/2026/01/is-equal-to-4-visual-paradox-that.html">π = 4</a>.</p>
```
Evidence: Resolution was missing. https://en.wikipedia.org/wiki/Staircase_paradox : «these staircases converge uniformly to the diagonal … each staircase has length two … for curves under uniform convergence, the length of a curve is not a continuous function of the curve». Distance of a corner of a 1/n step from its hypotenuse: (1/n)/√2. Tweet alive (publish.twitter.com oembed 200). Internal link 200.

## 29 — Δίπλωμα χαρτιού
OLD:
```
alt="Το Παράδοξο του διπλώματος χαρτιού"
```
NEW:
```
alt="Σκίτσο: ένα κεφάλι σαν ανοιχτό κουτί με μηχανισμούς"
```
Evidence: Decorative picture.

OLD:
```
μια κανονική σελίδα χαρτιού μπορεί να διπλωθεί μόνο περίπου $5$ φορές και γίνεται πολύ μικρή
```
NEW:
```
μια κανονική σελίδα χαρτιού μπορεί να διπλωθεί μόνο περίπου $6$ ή $7$ φορές και γίνεται πολύ μικρή και πολύ χοντρή
```
Evidence: The usual figure is 7 (blog post https://www.eisatopon.gr/2025/12/how-many-times-can-you-fold-paper.html, live: «Για χρόνια λεγόταν ότι κανείς δεν μπορεί να διπλώσει ένα χαρτί πάνω από 7 φορές»).

OLD:
```
πόσο πάχος θα έχει το τελικό διπλωμένο χαρτί;&nbsp;</div>
```
NEW:
```
πόσο πάχος θα έχει το τελικό διπλωμένο χαρτί;&nbsp;</div>
<details style="margin-top:18px;"><summary><b>Δείτε την απάντηση</b></summary>
<p>Κάθε δίπλωμα διπλασιάζει το πάχος, άρα μετά από $50$ διπλώματα αυτό γίνεται</p>
<p>$$\begin{aligned}0{,}25\cdot 2^{50}\ \text{mm}&amp;\approx 2{,}81\cdot 10^{14}\ \text{mm}\\ &amp;\approx 281\ \text{εκατ. km}\end{aligned}$$</p>
<p>Είναι σχεδόν διπλάσιο από την απόσταση Γης–Ήλιου, που είναι περίπου $150$ εκατομμύρια χιλιόμετρα. Για τη Σελήνη, σε απόσταση περίπου $384\,000$ km, αρκούν $41$ διπλώματα. Το «παράδοξο» είναι απλώς ότι η διαίσθησή μας υποτιμά πολύ την εκθετική αύξηση.</p>
</details>
```
Evidence: No answer in the post. mpmath: 0.25·2^50 mm = 281474976710656 mm = 281474976.71 km = 1.8815 au (au = 149597870.7 km); 0.25·2^40 mm = 274877.9 km, 0.25·2^41 mm = 549755.8 km, so 41 folds pass 384400 km.

## 31 — 110 = 109
OLD:
```
της Ελληνική Μαθηματικής Εταιρείας
```
NEW:
```
της Ελληνικής Μαθηματικής Εταιρείας
```
Evidence: Typo.

OLD:
```
alt="$110=109$"
```
NEW:
```
alt="Δύο σχήματα από τα ίδια κομμάτια: τρίγωνο 20 × 11 και το ίδιο με ένα τετραγωνάκι λιγότερο"
```
Evidence: Raw LaTeX in alt; picture viewed and counted on the grid.

OLD:
```
να "αποδείξει" οτι 110=109.
```
NEW:
```
να "αποδείξει" ότι 110=109.
```
Evidence: Typo.

OLD:
```
παραδόξου που παρουσίασε το 1953 ο Paul Curry (1917-1986).</div>
```
NEW:
```
παραδόξου που παρουσίασε το 1953 ο Paul Curry (1917-1986).</div>
<div style="text-align: justify;"><b>Πού είναι το λάθος;</b> Το μεγάλο «τρίγωνο» φαίνεται να έχει κάθετες $20$ και $11$, άρα εμβαδόν $110$. Τα κομμάτια του όμως είναι δύο ορθογώνια τρίγωνα με κάθετες $11,\,6$ και $9,\,5$ και τρία ορθογώνια $9\times5$, $5\times1$ και $4\times1$:</div>
<div style="text-align: center;">$$33+22{,}5+45+5+4=109{,}5$$</div>
<div style="text-align: justify;">Οι δύο «υποτείνουσες» δεν έχουν την ίδια κλίση: $\tfrac{6}{11}\approx0{,}545$ και $\tfrac59\approx0{,}556$. Η πλάγια γραμμή είναι λοιπόν τεθλασμένη. Στη μία διάταξη μπαίνει ελάχιστα προς τα μέσα και χάνεται μισό τετραγωνάκι, στην άλλη βγαίνει ελάχιστα προς τα έξω και κερδίζεται μισό. Η διαφορά είναι ακριβώς το ένα τετραγωνάκι που λείπει.</div>
```
Evidence: The post gave no explanation. Grid read from the picture (cell ≈ 22.1 px): width 20, height 11; orange 11×6, red 9×5, cyan 9×5, purple 5×1, grey 4×1. Fractions in python: sum 219/2; shoelace area of the lower figure (0,0),(20,0),(20,11),(11,6) = 219/2 = 110 − 1/2; of the upper (0,0),(19,0),(19,1),(20,1),(20,11),(9,5) = 219/2 = 109 + 1/2; slopes 6/11 = 0.5454…, 5/9 = 0.5555…. Curry 1953: https://en.wikipedia.org/wiki/Missing_square_puzzle ; 1917–1986: https://en.wikipedia.org/wiki/Paul_Curry_(magician). GeoGebra link alive («Curry’s Paradox 3!», T. Brzezinski).

## 32 — Σάλπιγγα του Torricelli
OLD:
```
από την περιστροφή της περιστροφή της γραφικής παράστασης
```
NEW:
```
από την περιστροφή της γραφικής παράστασης
```
Evidence: Repeated words.

OLD:
```
(για $x&gt;1)$, μοιάζει
```
NEW:
```
(για $x\ge 1$) μοιάζει
```
Evidence: Misplaced delimiter; the horn starts at x = 1.

OLD:
```
<span style="color: #0b5394;">σάλπιγγα του Torricelli</span> ή <span style="color: #990000;">κέρας του Γαβριήλ</span> ή <span style="color: #38761d;">κέρας του απείρου</span>.</b>
```
NEW:
```
<span style="color: #0b5394;">σάλπιγγα του Torricelli</span> ή <span style="color: #990000;">κέρας του Γαβριήλ</span>.</b>
```
Evidence: «κέρας του απείρου»: no source found (search in Greek; https://en.wikipedia.org/wiki/Gabriel%27s_horn has only «Gabriel's horn» and «Torricelli's trumpet»).

OLD:
```
alt="Σάλπιγγα του Torricelli"
```
NEW:
```
alt="Η καμπύλη y = 1/x που περιστρέφεται γύρω από τον άξονα x"
```
Evidence: Alt.

OLD:
```
alt="Σάλπιγγα του Torricelli - Εικόνα 2"
```
NEW:
```
alt="Τρισδιάστατο σχέδιο της σάλπιγγας του Torricelli"
```
Evidence: Alt.

OLD:
```
Υπολογίστε τον όγκο και την επιφάνεια του στερεού που σχηματίζεται.</div>
```
NEW:
```
Υπολογίστε τον όγκο και την επιφάνεια του στερεού που σχηματίζεται.</div>
<details style="margin:14px 0;"><summary><b>Δείτε την απάντηση</b></summary>
<p>Ο όγκος είναι πεπερασμένος:</p>
<p>$$V=\pi\int_1^{\infty}\frac{dx}{x^2}=\pi$$</p>
<p>Η επιφάνεια όμως είναι άπειρη:</p>
<p>$$\begin{aligned}S&amp;=2\pi\int_1^{\infty}\frac1x\sqrt{1+\frac1{x^4}}\,dx\\ &amp;\ge 2\pi\int_1^{\infty}\frac{dx}{x}=\infty\end{aligned}$$</p>
<p>Για το <a href="https://www.eisatopon.gr/2026/12/blog-post_990.html">παράδοξο του ζωγράφου</a>, που γεννιέται από αυτή τη διαφορά, δείτε την άλλη ανάρτηση.</p>
</details>
```
Evidence: The post only asks. sympy: ∫₁^∞ x⁻² dx = 1, ∫₁^∞ dx/x = ∞; (1/x)′ = −1/x², so the factor is √(1+1/x⁴) ≥ 1. https://en.wikipedia.org/wiki/Gabriel%27s_horn. Internal link (pd1#5): 200.

OLD:
```
<a href="http://eisatopon.blogspot.com/2012/03/blog-post_3582.html">κ. Κώστας Δόρτσιος</a>
```
NEW:
```
κ. Κώστας Δόρτσιος
```
Evidence: Dead link: 404 on our own blog.

OLD:
```
alt="Σάλπιγγα του Torricelli - Εικόνα 3"
```
NEW:
```
alt="Εφαρμογή GeoGebra για τη σάλπιγγα του Torricelli"
```
Evidence: Alt; app alive (author kdortsi).

## 33 — 0 = 1
OLD:
```
$0 = 0 + 0 + 0 + · · · =$<br />$(1 − 1) + (1 − 1) + (1 − 1) + · · · =$<br />$1 + (−1) + 1 + (−1) + 1 + (−1) + · · · =$<div>$1 + ((−1) + 1) + ((−1) + 1) + ((−1) + 1) + · · · =$<br />$1 + 0 + 0 + 0 + · · · = 1$</div>
```
NEW:
```

<div>$$\begin{aligned}0&amp;=0+0+0+\cdots\\ &amp;=(1-1)+(1-1)+(1-1)+\cdots\\ &amp;=1+(-1)+1+(-1)+1+(-1)+\cdots\\ &amp;=1+((-1)+1)+((-1)+1)+\cdots\\ &amp;=1+0+0+0+\cdots=1\end{aligned}$$</div>

```
Evidence: Same chain in LaTeX (middle dots and raw minus signs before), aligned for narrow screens; the last-but-one line shows two groups instead of three.

OLD:
```
Που βρίσκεται το λάθος?</div>
```
NEW:
```
Πού βρίσκεται το λάθος;</div>
<details style="margin-top:14px;"><summary><b>Δείτε την απάντηση</b></summary>
<p>Στην τρίτη γραμμή, όπου βγάζουμε τις παρενθέσεις. Η σειρά $1-1+1-1+\cdots$ έχει μερικά αθροίσματα $1,0,1,0,\ldots$, άρα δεν συγκλίνει και δεν ισούται με κανέναν αριθμό.</p>
<p>Σε μια σειρά που συγκλίνει μπορούμε να βάλουμε παρενθέσεις χωρίς να αλλάξει το άθροισμα. Δεν μπορούμε όμως πάντα να τις βγάλουμε: η $(1-1)+(1-1)+\cdots$ συγκλίνει στο $0$, ενώ χωρίς παρενθέσεις αποκλίνει. Με άλλη ομαδοποίηση παίρνουμε $1$, και έτσι εμφανίζεται το ψεύτικο $0=1$.</p>
</details>
```
Evidence: Resolution was missing. Partial sums 1,0,1,0 (python); grouping gives a subsequence of the partial sums, therefore safe only when the series converges: https://en.wikipedia.org/wiki/Grandi%27s_series.

## DEADLINK 25
Post 25 is only the SlideShare embed pNWAyQTEWxEUZ. https://www.slideshare.net/slideshow/embed_code/key/pNWAyQTEWxEUZ answers HTTP 404, page title «Page no longer exists». No text, picture or comment in the post. (pd3#30 has the live 138-page collection.)

## DUP 27 24
KEEP 24 (2474656796468958338) and pd3#14 (3862186574601194244) / DELETE 27.
Reason: 27 is a bare picture with the English statement (finite number of disjoint subsets, two identical copies). The statement is correct and is in both kept posts. No text of its own.

## DUP 30 pd2#4
KEEP pd2#4 (6136538534171369240) / DELETE 30 (7332438422572028385).
Reason: bare English video _NGPncypY68 (alive: «The Two Envelope Problem - a Mystifying Probability Paradox», channel Formant), no text, no comments. pd2#4 has the question, the expected value and the resolution in Greek. Same decision as for the bare videos of pd4 (pd4_rep_C). If you prefer to save the video, embed it at the end of pd2#4.

## DUP 23 pd4#11
KEEP 23 / DELETE pd4#11 (7990797905230829183, https://www.eisatopon.gr/2013/05/arrow.html).
Reason: the same article of D. Christofides word for word. pd4#11 stops before the proof and sends the reader to the source blog; 23 contains the whole proof. The only thing of its own in pd4#11 is the author's name, now added to 23. No comments in pd4#11. pd4_rep_A.md did not exist when I checked: tell that group.

## DUP 18 pr8#49
KEEP 18 (714528545625959990) / DELETE pr8#49 (7786570742493857359, https://www.eisatopon.gr/2011/10/chevlier-de-mere.html, live, 0 comments).
Reason: pr8#49 is word for word the second half of 18 (sums 11 and 12). 18 also has the first paradox, the old gamblers' rule and now both computations. pr8#49 is already published in corrected form, so this is your decision; if it stays, 18 also stays. The first paradox alone is in https://www.eisatopon.gr/2025/03/de-mere.html (live, longer, keep).

## UNVERIFIED
- 18: that de Méré put the 11/12 question to Pascal and that Pascal solved it. Searched the web and two papers of Gorroochurn (Errors of Probability, Some Laws): they give the 4/24 throws and the problem of points for de Méré and Pascal, and the sums 9–12 only for Galileo. Softened to «Λέγεται ότι».
- 31: the story about a committee of the Greek Mathematical Society and the «Πειραματική απόδειξη του Ευκλειδείου Αιτήματος». Testimony of N. S. Mavrogiannis, who is named as the source; no other source was searched for. Left as it is.
- 26: Albert's own text with the beam. Searched four times (SEP, MacTutor, Wikipedia, general). Only a secondary source (Burkardt's slides) has it, therefore «που αποδίδεται». I have not watched the video; the text describes only the paradox and the credits.

## NOTES
- 19: the English text (medium.com, 403 to scripts) is a general survey with errors: it calls Euclid's parallel postulate a paradox, and says that self-reference «makes it undecidable». The barber and Epimenides already have Greek posts (pd1#13, pd1#38). Only Jourdain's card has no other post in the blog, so the post became a short Greek one about it. The source link and the two Computerphile links are gone with the old text.
- 20: I kept it, not DUP. The picture is a 301-frame GIF with four circles, which no other post of the cluster has.
- 21: the newer post https://www.eisatopon.gr/2026/12/grandi-1-1-1-1.html covers the same series more rigorously. 21 has its own story (Andy Boyd's essay, creation from nothing, −1/12): keep both, linked.
- 23: the proof had a real gap, not only typos. It showed that x prevails when everyone else votes the opposite, and concluded dictatorship for every vote. The definition and the four steps are completed; the reader is told so at the end. The 24 formula pictures from s0.wp.com are now LaTeX.
- 24: pd3#14 says «έξι κομμάτια», 24 says five. Five is the minimum (Robinson 1947); six is not wrong but the two posts look inconsistent.
- 28: the video in the tweet was not opened; the text rests on the wording of the tweet.
- 29: a similar post with other numbers exists (https://www.eisatopon.gr/2012/11/50.html, 0.05 mm, 2 comments). 29 has 3 comments: keep both.
- 31: pd5#9 («Curry's Paradox 3!») links to the same GeoGebra app g7zhgf89 and has no text: group A may delete it in favour of 31.
- 32: Dortsios's PDF computes the area as 2π∫r dy, without the factor √(1+1/y⁴). His value is only a lower bound, but the conclusion (infinite) is right. The answer added to the post has the full formula.
- 33: also related to 21, but it is a separate one-step puzzle with 2 comments: keep.


## TITLE 18: Παράδοξα του de Méré με ζάρια: Γιατί κερδίζει το ένα στοίχημα και χάνει το άλλο;
## TITLE 19: Παράδοξο της κάρτας του Jourdain: Δύο προτάσεις που αναιρούν η μία την άλλη
## TITLE 20: Τέσσερις ομόκεντροι κύκλοι και ο τροχός του Αριστοτέλη: Γιατί διανύουν ίση απόσταση;
## TITLE 21: Πώς το άθροισμα 1 − 1 + 1 − 1 + … «βγαίνει» 0, 1 και 1/2: Η ιστορία του Guido Grandi
## TITLE 22: Παράδοξα του Simpson και πιθανοκρατική αιτιότητα: Πότε το Α είναι αιτία του Ε; (PDF)
## TITLE 23: Θεώρημα του Arrow: Γιατί δεν υπάρχει τέλειο εκλογικό σύστημα (με απόδειξη)
## TITLE 24: Πώς κόβεται μια μπάλα σε πέντε κομμάτια και γίνονται δύο ίδιες; Παράδοξο Banach–Tarski
## TITLE 25: Παράδοξα (παρουσίαση που δεν υπάρχει πια)
## TITLE 26: Άπειρο δοκάρι που γεμίζει όλο τον χώρο: Το παράδοξο του Αλβέρτου της Σαξονίας (βίντεο)
## TITLE 27: Παράδοξο Banach–Tarski: Μια μπάλα χωρίζεται και γίνονται δύο ίδιες (εικόνα)
## TITLE 28: Σκαλοπάτια που πλησιάζουν τη διαγώνιο του τετραγώνου: Ισχύει 2 = √2;
## TITLE 29: Αν διπλώσουμε ένα χαρτί 50 φορές, πόσο πάχος θα έχει; (αρχικό πάχος 0,25 mm)
## TITLE 30: Παράδοξο των δύο φακέλων: Συμφέρει να αλλάξουμε φάκελο; (βίντεο στα αγγλικά)
## TITLE 31: Πειραματική «απόδειξη» ότι 110 = 109: Το παράδοξο του Curry με τρίγωνο 20 × 11
## TITLE 32: Σάλπιγγα του Torricelli: Πόσος είναι ο όγκος και πόση η επιφάνειά της;
## TITLE 33: «Απόδειξη» ότι 0 = 1 με τη σειρά 1 − 1 + 1 − 1 + …: Πού βρίσκεται το λάθος;

## DESC
- 18: Τουλάχιστον ένα 6 σε 4 ζαριές ή διπλό εξάρι σε 24; Και γιατί με τρία ζάρια το 11 έρχεται συχνότερα από το 12; Οι σωστοί υπολογισμοί.
- 19: Μπροστά η κάρτα γράφει ότι η άλλη πλευρά λέει αλήθεια και πίσω ότι λέει ψέματα. Γιατί καμία από τις δύο προτάσεις δεν παίρνει τιμή αλήθειας.
- 20: Μια κινούμενη εικόνα όπου τέσσερις κύκλοι διαφορετικής ακτίνας αφήνουν ίσα τμήματα σε μία στροφή. Η εξήγηση με την κύλιση και την ολίσθηση.
- 21: Το 1703 ο Guido Grandi μελέτησε το άπειρο άθροισμα 1 − 1 + 1 − 1 + …. Πώς προκύπτουν τρεις διαφορετικές τιμές και τι σχέση έχει ο Θεός.
- 22: Άρθρο των Μπισκετζή και Ψύλλου: ένα παράδειγμα υποψηφίων όπου το ποσοστό αντιστρέφεται στο σύνολο και η θεωρία της πλαισιακής ομοφωνίας.
- 23: Μια βουλή ζητά από έναν μαθηματικό το τέλειο εκλογικό σύστημα. Οι όροι που βάζει και η απόδειξη ότι μόνο ένας δικτάτορας τους ικανοποιεί.
- 24: Οι Banach και Tarski έδειξαν το 1924 ότι μια μπάλα χωρίζεται σε κομμάτια που δίνουν δύο ίδιες μπάλες. Γιατί δεν γίνεται με μαχαίρι.
- 25: Η ενσωματωμένη παρουσίαση του SlideShare έχει αφαιρεθεί και η ανάρτηση δεν έχει άλλο περιεχόμενο.
- 26: Ένα άπειρο ξύλινο δοκάρι κόβεται σε κύβους και οι κύβοι γεμίζουν όλο τον χώρο. Η ιδέα με λίγα λόγια και ένα ελληνικό βίντεο.
- 27: Εικόνα με τη διατύπωση του παραδόξου Banach–Tarski στα αγγλικά: μια συμπαγής μπάλα δίνει δύο αντίγραφά της.
- 28: Τα σκαλοπάτια έχουν πάντα μήκος 2, αλλά πλησιάζουν τη διαγώνιο με μήκος √2. Γιατί το όριο των μηκών δεν είναι το μήκος του ορίου.
- 29: Ένα χαρτί με πάχος 0,25 χιλιοστά διπλώνεται 50 φορές. Ο υπολογισμός με δυνάμεις του 2 και η σύγκριση με τη Σελήνη και τον Ήλιο.
- 30: Αγγλικό βίντεο του καναλιού Formant για το παράδοξο των δύο φακέλων.
- 31: Τα ίδια κομμάτια σχηματίζουν δύο «τρίγωνα» 20 × 11, αλλά από το ένα λείπει ένα τετραγωνάκι. Οι κλίσεις και τα εμβαδά δείχνουν το λάθος.
- 32: Η y = 1/x περιστρέφεται γύρω από τον άξονα x και δίνει τη σάλπιγγα του Torricelli. Όγκος, επιφάνεια, αρχείο του Κ. Δόρτσιου και GeoGebra.
- 33: Μια αλυσίδα ισοτήτων με άπειρα μηδενικά καταλήγει στο 0 = 1. Ποιο βήμα δεν επιτρέπεται και γιατί οι παρενθέσεις έχουν σημασία.
