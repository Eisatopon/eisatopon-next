# ar4 group B: posts 25–48

## DUP ar4#26 1565289528248736312 live 3911367017883923671
KEEP 3911367017883923671 (corrected, dated, with the news on ζ(5)), DELETE ar4#26: same subject, more words, nothing of its own; Apéry's life is in live 8839501777012519364.

## DUP ar4#27 5419650628578507088 live 1420845830307853145
KEEP 1420845830307853145 («1,000,000-Dollar Problem»), DELETE ar4#27: same subject and structure; there are further general posts (4392031723483452598, 6775907072740024130, 3059246913698996570), and the picture of ar4#27 has the wrong formula ζ(s) = 1/nˢ. ar4#28 stays as the introduction to trivial and non-trivial zeros.

## DUP ar4#30 5389135536793285634 live 8847121614764526072
KEEP ar4#30, DELETE live 8847121614764526072 (1,000 characters, all of it is in ar4#30, wrong century for the discovery of black swans).

## DUP ar4#34 4649440900540290094 live 618773379425740727
KEEP 618773379425740727 (the known form of the legend, says plainly that there is no primary source), DELETE ar4#34: the same anecdote stretched over two languages.

## 25 — product of all primes 4π²
OLD:
```
$4π^2$ ;"
```
NEW:
```
4π²;"
```
Evidence: Raw LaTeX in the alt attribute.

OLD:
```
Πριν από περίπου δέκα χρόνια, έγινε viral το γεγονός ότι οι φυσικοί χρησιμοποιούν την ισότητα
```
NEW:
```
Στις αρχές του 2014 ένα βίντεο του καναλιού Numberphile με δύο φυσικούς έκανε πασίγνωστη την ισότητα
```
Evidence: physicstoday.aip.org/opinion/two-physicists-explain-the-sum-of-all-positive-integers-equals-1-12 : video with Tony Padilla and Ed Copeland, over 1.5 million views on 4 February (2014). «Δέκα χρόνια» ages with every year.

OLD:
```
Ανάλογες ιδέες ισχύουν και για το γινόμενο όλων των πρώτων αριθμών.
```
NEW:
```
Το 2008 οι E. Muñoz García και R. Pérez-Marco εφάρμοσαν ανάλογη ιδέα στο γινόμενο όλων των πρώτων αριθμών, απαντώντας σε ερώτημα του Christophe Soulé.
```
Evidence: Springer page of Commun. Math. Phys. 277, 69–81 (2008): «We generalize the classical definition of zeta-regularization of an infinite product … With this generalization we compute the product over all prime numbers answering a question of Ch. Soulé. The result is 4π²» https://link.springer.com/article/10.1007/s00220-007-0350-z

OLD:
```
και την αναλυτική συνέχισή της σε όλο το μιγαδικό επίπεδο, προκύπτει ότι με την κατάλληλη κανονικοποίηση:
```
NEW:
```
και με μια γενίκευση της συνηθισμένης κανονικοποίησης, το αποτέλεσμα που βρήκαν είναι:
```
Evidence: The classical method does not apply: «prime zeta function has a natural boundary along the imaginary axis. Muñoz García and Pérez-Marco … regularized value of the derivative of the prime zeta function at the origin, lying on the natural boundary» arXiv 2606.24536, abstract. So «analytic continuation to the whole plane» is not the justification.

OLD:
```
<hr data-end="1969" data-start="1966" /><h3 data-end="1995" data-start="1971">Γιατί μας νοιάζει;</h3>
```
NEW:
```
<p style="text-align: justify;">Ένας τυπικός υπολογισμός, χωρίς αυστηρότητα, δείχνει από πού έρχεται το \(4\pi^2\). Θέτουμε \(P(s)=\sum_p p^{-s}\). Τότε το κανονικοποιημένο γινόμενο των πρώτων είναι το \(e^{-P'(0)}\). Από το γινόμενο του Euler, με \(\mu\) τη συνάρτηση Möbius, προκύπτει</p>
<div style="text-align: center;">\[P(s)=\sum_{n=1}^{\infty}\frac{\mu(n)}{n}\ln\zeta(ns).\]</div>
<p style="text-align: justify;">Παραγωγίζουμε, βάζουμε \(s=0\) και δίνουμε στο \(\sum\mu(n)\) την κανονικοποιημένη τιμή \(1/\zeta(0)=-2\):</p>
<div style="text-align: center;">\[P'(0)=\frac{\zeta'(0)}{\zeta(0)}\cdot(-2)=-2\ln(2\pi),\]\[e^{-P'(0)}=(2\pi)^2=4\pi^2.\]</div>
<p style="text-align: justify;">Το δύσκολο σημείο είναι ότι η \(P(s)\) δεν επεκτείνεται αναλυτικά πέρα από την ευθεία \(\operatorname{Re}(s)=0\). Γι’ αυτό χρειάστηκε ο γενικευμένος ορισμός.</p><hr /><h3>Γιατί μας νοιάζει;</h3>
```
Evidence: Added so that the claim of the title is shown and not only stated. ar4B_calc.py: ζ′(0) = −0.918938533204672741780329736406 = −ln(2π)/2, ζ(0) = −1/2, so ζ′(0)/ζ(0) = ln(2π); 1/ζ(0) = −2; hence −P′(0) = 2 ln(2π). Natural boundary: arXiv 2606.24536.

OLD:
```
Αυτά τα «παράδοξα» αποτελέσματα δεν είναι μόνο θεωρητικά παιχνίδια:
```
NEW:
```
Οι κανονικοποιήσεις δεν είναι μόνο θεωρητικά παιχνίδια:
```
Evidence: The applications below belong to zeta regularization in general (sums such as −1/12), not to the product of the primes, for which no physical use is stated in the sources.

OLD:
```
Εμφανίζονται στην <strong
```
NEW:
```
Χρησιμοποιούνται στην <strong
```
Evidence: Same.

OLD:
```
και στην <strong data-end="2136" data-start="2122">κοσμολογία</strong>.
```
NEW:
```
(π.χ. στο φαινόμενο Casimir).
```
Evidence: «Cosmology» has no source here. Zeta regularization of the sum over modes in the Casimir effect is the standard example.

OLD:
```
Ενσωματώνονται σε μαθηματικά που σχετίζονται με τη θεωρία χορδών.
```
NEW:
```
Η τιμή −1/12 εμφανίζεται και στη θεωρία χορδών.
```
Evidence: Precise wording; physicstoday.aip.org (above) discusses this use.

OLD:
```
μέσα στο πλαίσιο της αναλυτικής κανονικοποίησης και της θεωρίας ζήτα, αυτή η ταυτότητα αποκτά μαθηματικό νόημα.
```
NEW:
```
με τον γενικευμένο ορισμό της κανονικοποίησης η ισότητα αποκτά μαθηματικό νόημα. Δίνει μάλιστα μία ακόμη απόδειξη ότι οι πρώτοι αριθμοί είναι άπειροι: αν ήταν πεπερασμένοι, το γινόμενό τους θα ήταν ακέραιος, ενώ το \(4\pi^2\) δεν είναι.
```
Evidence: Springer abstract: «This gives a new analytic proof, companion to Euler’s classical proof, that the set of prime numbers is infinite.»

## 28 — Riemann hypothesis, introduction
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><b><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgFbfvJgoXl_S1nXfd2ve7nhHHGy40yct7BlJWqA25-0h5iCsuAOhDgG-PRv_w41aFfkx_O4T_-a31SV41wf9PHyL_1FvrwnxkdMvZEBjsWQ1_c_goc_lPbXWEVdbMuv-hLhK5e3S2l6zuWurKoqr-Dk2QNI0UbhscF6mtmq3drD19_8-YrijCCB0k8ARA/s1024/2b30fcfb-4463-4913-a8d4-64dc01472b9a.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgFbfvJgoXl_S1nXfd2ve7nhHHGy40yct7BlJWqA25-0h5iCsuAOhDgG-PRv_w41aFfkx_O4T_-a31SV41wf9PHyL_1FvrwnxkdMvZEBjsWQ1_c_goc_lPbXWEVdbMuv-hLhK5e3S2l6zuWurKoqr-Dk2QNI0UbhscF6mtmq3drD19_8-YrijCCB0k8ARA/s1600/2b30fcfb-4463-4913-a8d4-64dc01472b9a.png" alt="Τι είναι η συνάρτηση ζήτα του Riemann;"/></a></b></div>
```
NEW:
```
<div style="margin: 18px auto; max-width: 420px; text-align: center;"><svg aria-label="Το μιγαδικό επίπεδο με τη διακεκομμένη κρίσιμη ευθεία Re(s) = 1/2 και πάνω της έξι ζεύγη μη τετριμμένων μηδενικών." role="img" style="display: block; height: auto; width: 100%;" viewBox="0 0 360 460" xmlns="http://www.w3.org/2000/svg"><rect fill="#ffffff" height="460" width="360" x="0" y="0"></rect><rect fill="#e8f1f8" height="400" width="120" x="80" y="30"></rect><line stroke="#263238" stroke-width="1.5" x1="20" x2="345" y1="230" y2="230"></line><line stroke="#263238" stroke-width="1.5" x1="80" x2="80" y1="20" y2="440"></line><line stroke="#c62828" stroke-dasharray="6 5" stroke-width="2" x1="140" x2="140" y1="30" y2="430"></line><line stroke="#90a4ae" stroke-width="1" x1="200" x2="200" y1="30" y2="430"></line><circle cx="140" cy="162.2" fill="#1565c0" r="5"></circle><circle cx="140" cy="297.8" fill="#1565c0" r="5"></circle><circle cx="140" cy="129.1" fill="#1565c0" r="5"></circle><circle cx="140" cy="330.9" fill="#1565c0" r="5"></circle><circle cx="140" cy="109.9" fill="#1565c0" r="5"></circle><circle cx="140" cy="350.1" fill="#1565c0" r="5"></circle><circle cx="140" cy="84.0" fill="#1565c0" r="5"></circle><circle cx="140" cy="376.0" fill="#1565c0" r="5"></circle><circle cx="140" cy="71.9" fill="#1565c0" r="5"></circle><circle cx="140" cy="388.1" fill="#1565c0" r="5"></circle><circle cx="140" cy="49.6" fill="#1565c0" r="5"></circle><circle cx="140" cy="410.4" fill="#1565c0" r="5"></circle><g fill="#263238" font-family="Arial,sans-serif" font-size="15"><text x="62" y="248">0</text><text x="146" y="248">1/2</text><text x="206" y="248">1</text><text x="296" y="222">Re(s)</text><text x="22" y="18">Im(s)</text><text x="210" y="167.2">14,13</text><text x="210" y="134.1">21,02</text><text x="210" y="114.9">25,01</text><text x="210" y="89.0">30,42</text></g></svg></div><p style="font-size: 15px; text-align: center;">Τα πρώτα μη τετριμμένα μηδενικά πάνω στην κρίσιμη ευθεία. Οι αριθμοί δείχνουν το φανταστικό μέρος των τεσσάρων πρώτων.</p>
```
Evidence: The picture writes the value 1/2 twice, left and right of the line, and a «0» beside it. Replaced by an exact drawing: imaginary parts from mpmath zetazero (ar4B_calc.py) 14.13472514…, 21.02203963…, 25.01085758…, 30.42487612…, 32.93506158…, 37.58617815….

OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">s</span></span></span>
```
NEW:
```

```
Evidence: The letter s is printed twice on the page (leftover KaTeX copy; the theme does not hide .katex-html).

OLD:
```
, όπου υπάρχει μια απειρία.
```
NEW:
```
, όπου η συνάρτηση απειρίζεται (έχει πόλο).
```
Evidence: ζ has a simple pole at s = 1; https://mathworld.wolfram.com/RiemannHypothesis.html . «Υπάρχει μια απειρία» means nothing.

OLD:
```
(critical line)
```
NEW:
```
(critical line) ή κρίσιμη ευθεία
```
Evidence: Usual Greek term, used in the figure.

OLD:
```
δηλαδή, οι αριθμοί που διαιρούνται μόνο από τον εαυτό τους και το 1
```
NEW:
```
δηλαδή οι ακέραιοι μεγαλύτεροι του 1 που διαιρούνται μόνο από τον εαυτό τους και το 1
```
Evidence: Without «greater than 1» the definition includes 1.

OLD:
```
>Η Υπόθεση Ρίμαν ισχυρίζεται ότι:<
```
NEW:
```
>Η Υπόθεση Ρίμαν ισχυρίζεται ότι κάθε μη τετριμμένο μηδενικό έχει τη μορφή ½ + <em>i</em>t με t πραγματικό. Για αυτές τις τιμές του t ισχύει:<
```
Evidence: The displayed equation does not hold for every t, only for the ordinates of the zeros; see next edit.

OLD:
```
>για όλα τα μη τετριμμένα μηδενικά.<
```
NEW:
```
>Η μικρότερη θετική τιμή είναι t ≈ 14,1347.<
```
Evidence: mpmath zetazero(1) = 0.5 + 14.1347251417346937904572519836i.

OLD:
```
Αυτό έχει τεράστια σημασία για την κατανομή των πρώτων αριθμών.</p></li></ul>
```
NEW:
```
Αυτό έχει τεράστια σημασία για την κατανομή των πρώτων αριθμών.</p></li></ul>
<div style="background: #eef4fb; border-left: 4px solid #1f4e7b; border-radius: 8px; font-size: 16px; line-height: 1.7; margin: 18px 0; padding: 14px 18px;"><strong>Ενημέρωση (Δεκέμβριος 2026):</strong> Στις 20 Νοεμβρίου 2026 ο Levent Alpöge δημοσίευσε απόδειξη της Υπόθεσης Riemann, γραμμένη με τη βοήθεια τεχνητής νοημοσύνης και ελεγμένη με υπολογιστή στο σύστημα Lean. Το Ινστιτούτο Clay παρακολουθεί την προσπάθεια να γίνει κατανοητή και από τους μαθηματικούς. Δείτε τα άρθρα μας για την <a href="https://www.eisatopon.gr/2026/11/ai-17.html">απόδειξη</a> και για την <a href="https://www.eisatopon.gr/2026/12/clay.html">ανακοίνωση του Ινστιτούτου Clay</a>.</div>
```
Evidence: https://mathworld.wolfram.com/RiemannHypothesis.html : «Levent Alpöge (2026a) proved the Riemann hypothesis working with Anthropic’s Claude and released the proof in Lean on November 20, 2026. Lean’s kernel and independently implemented proof checkers accepted the formal proof». Same box as in the other Riemann posts of the blog, missing here.

## 29 — astrology
OLD:
```
alt="🌌 Αστρολογία: Μια Καλοστημένη Απάτη"
```
NEW:
```
alt="Αφίσα με κρυστάλλινες σφαίρες, ζώδια και χρήματα"
```
Evidence: Alt describes the picture.

OLD:
```
Δεν έχει καμία σχέση με την αστρονομία, τη φυσική ή τα μαθηματικά. Δεν στηρίζεται σε αποδείξεις, πειράματα ή λογική.
```
NEW:
```
Στο παρελθόν ασκήθηκε συχνά από τους ίδιους ανθρώπους που μελετούσαν τον ουρανό, από τον Πτολεμαίο ως τον Κέπλερ, αλλά σήμερα δεν έχει θέση στην αστρονομία, στη φυσική ή στα μαθηματικά. Οι προβλέψεις της δεν επιβεβαιώνονται από πειράματα.
```
Evidence: «No relation at all» is historically wrong: Ptolemy wrote the Tetrabiblos, Kepler cast horoscopes: https://mathshistory.st-andrews.ac.uk/Biographies/Ptolemy/ and https://mathshistory.st-andrews.ac.uk/Biographies/Kepler/

OLD:
```
Δεν υπάρχει ούτε ένα ίχνος αποδείξεων που να στηρίζει αυτούς τους ισχυρισμούς.
```
NEW:
```
Σε γνωστό διπλά τυφλό πείραμα που δημοσίευσε ο Shawn Carlson στο περιοδικό <em>Nature</em> το 1985, αστρολόγοι προσπάθησαν να ταιριάξουν ωροσκόπια γέννησης με ψυχολογικά προφίλ και δεν τα κατάφεραν καλύτερα από την τύχη.
```
Evidence: https://ui.adsabs.harvard.edu/abs/1985Natur.318..419C/abstract (Nature 318, 419) and WebSearch excerpt: «astrologers were unable to match natal charts to their corresponding personality tests better than chance». A concrete test instead of an absolute phrase.

OLD:
```
ξεγελάει τον αναγνώστη δίνοντάς του την αίσθηση ότι το κείμενο μιλάει προσωπικά για εκείνον. Στην πραγματικότητα, δεν λέει απολύτως τίποτα συγκεκριμένο.
```
NEW:
```
δίνει στον αναγνώστη την αίσθηση ότι το κείμενο μιλάει προσωπικά για εκείνον. Το έδειξε το 1948 ο ψυχολόγος Bertram Forer: έδωσε σε όλους τους φοιτητές του την ίδια γενική περιγραφή προσωπικότητας, και εκείνοι τη βαθμολόγησαν κατά μέσο όρο με 4,3, σε κλίμακα από 0 ως 5, για το πόσο τους ταιριάζει.
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Barnum_effect : «In 1948, in what has been described as a "classic experiment"…», «On average, the students rated its accuracy as 4.30 on a scale of 0 (very poor) to 5 (excellent)»

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEimYYl6zxRUGMmZisZgerTMt5242cpgLS5JDsOEuWdBrv7Vta0fvO9HuDzPT2ieSFYbm-f6ByxNzQKOm0w0i_n2lmfmHE1q9Q20dD6IbxbHet9O4hj2w6EIwu5KIrQjpUygb-ArtCIl9AZMJV57FA1_OVnJAevy2m3ChuS9pPXxaNtkj0EK10Y1ShiDiz8/s880/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="550" data-original-width="880" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEimYYl6zxRUGMmZisZgerTMt5242cpgLS5JDsOEuWdBrv7Vta0fvO9HuDzPT2ieSFYbm-f6ByxNzQKOm0w0i_n2lmfmHE1q9Q20dD6IbxbHet9O4hj2w6EIwu5KIrQjpUygb-ArtCIl9AZMJV57FA1_OVnJAevy2m3ChuS9pPXxaNtkj0EK10Y1ShiDiz8/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" /></a></div></h2>
```
NEW:
```
</h2>
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEimYYl6zxRUGMmZisZgerTMt5242cpgLS5JDsOEuWdBrv7Vta0fvO9HuDzPT2ieSFYbm-f6ByxNzQKOm0w0i_n2lmfmHE1q9Q20dD6IbxbHet9O4hj2w6EIwu5KIrQjpUygb-ArtCIl9AZMJV57FA1_OVnJAevy2m3ChuS9pPXxaNtkj0EK10Y1ShiDiz8/s880/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" style="margin-left: 1em; margin-right: 1em;"><img alt="Δύο χέρια πάνω από ζωδιακό κύκλο και η λέξη «ΑΠΑΤΗ!»" style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="550" data-original-width="880" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEimYYl6zxRUGMmZisZgerTMt5242cpgLS5JDsOEuWdBrv7Vta0fvO9HuDzPT2ieSFYbm-f6ByxNzQKOm0w0i_n2lmfmHE1q9Q20dD6IbxbHet9O4hj2w6EIwu5KIrQjpUygb-ArtCIl9AZMJV57FA1_OVnJAevy2m3ChuS9pPXxaNtkj0EK10Y1ShiDiz8/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" /></a></div>
```
Evidence: The picture stood inside the heading; moved after it, with an alt text.

## 30 — black swan theory
OLD:
```
alt="Καλλιτεχνική μαθηματική εικονογράφηση εμπνευσμένη από την παραδοσιακή ιαπωνική ζωγραφική Sumi-e, αφιερωμένη στη Θεωρία του Μαύρου Κύκνου. Ένας επιβλητικός μαύρος κύκνος με έντονο κόκκινο ράμφος κολυμπά μόνος του σε μια γαλήνια λίμνη σκεπασμένη με ομίχλη, ενώ στο βάθος διακρίνονται πολλοί μικροί λευκοί κύκνοι. Η αντίθεση συμβολίζει την εμφάνιση απρόβλεπτων γεγονότων που ανατρέπουν τις καθιερωμένες προσδοκίες. Απαλές αντανακλάσεις στο νερό, μακρινά βουνά, κλαδιά μπαμπού και εκφραστικές πινελιές μαύρης μελάνης δημιουργούν ατμόσφαιρα μυστηρίου. Κυριαρχούν το μαύρο, το απαλό πράσινο της ομίχλης, το γκρι και το περιορισμένο κόκκινο. Στην κορυφή εμφανίζεται ο τίτλος «The Black Swan Theory» και ο υπότιτλος «The Mathematics of the Unexpected», ενώ κάτω δεξιά βρίσκεται το λογότυπο «eisatopon.gr»."
```
NEW:
```
alt="Ζωγραφιά με μελάνι: ένας μαύρος κύκνος με κόκκινο ράμφος σε ομιχλώδη λίμνη και στο βάθος λευκοί κύκνοι"
```
Evidence: Alt text of 700 characters written like an image prompt; shortened.

OLD:
```
Μια καθιερωμένη ευρωπαϊκή αντίληψη καταρρίφθηκε από μία και μόνο παρατήρηση.
```
NEW:
```
Μια πεποίθηση αιώνων, που είχε γίνει και παροιμία («σπάνιος σαν μαύρος κύκνος», ήδη στον Ρωμαίο ποιητή Ιουβενάλη), καταρρίφθηκε από μία και μόνο παρατήρηση.
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Black_swan_theory : «its oldest known occurrence is from the 2nd-century Roman poet Juvenal … "a bird as rare upon the earth as a black swan"».

OLD:
```
και είχε αποτελέσει αντικείμενο προειδοποιήσεων πριν από το 2020.
```
NEW:
```
και είχε αποτελέσει αντικείμενο προειδοποιήσεων πριν από το 2020. Τη χαρακτήρισε «λευκό κύκνο».
```
Evidence: Same page: «Taleb (2020) calls it a "white swan"».

OLD:
```
γνωστή για την χαρακτηριστική μορφή
```
NEW:
```
γνωστή για τη χαρακτηριστική μορφή
```
Evidence: Final ν before χ.

## 31 — machine learning and induction
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgukiqfz2BNAwm0GazoQIrBoEjoFj1TzQhYW2kKiiaAePK8CErE3wl_ibWvekSqSFxRBcnCz3o-NKy1mk3HptxhJZmo_YMH57Lx6yGNeiuln3rXzPDZ1banFmDHuOO9L77AyWbTSfEo7PKdyzxwdkjErfdhO8AIXJPddZOr5U4bvj9VBRV72-yaPtdKF_g/s1536/Copilot_20260819_204335.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="A cinematic digital composition showing Isaac Newton on the left, Karl Popper on the right, and a futuristic server room in the center. The background glows with mathematical symbols and equations — including E=mc², F=ma, Σ, π, and P(H|E) — floating in blue light. Newton appears in warm tones with long hair and classical attire; Popper in grayscale, older and thoughtful. Between them, the server racks emit bright blue light, symbolizing the evolution from theoretical science to modern computation." border="0" data-original-height="1024" data-original-width="1536" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgukiqfz2BNAwm0GazoQIrBoEjoFj1TzQhYW2kKiiaAePK8CErE3wl_ibWvekSqSFxRBcnCz3o-NKy1mk3HptxhJZmo_YMH57Lx6yGNeiuln3rXzPDZ1banFmDHuOO9L77AyWbTSfEo7PKdyzxwdkjErfdhO8AIXJPddZOr5U4bvj9VBRV72-yaPtdKF_g/s1600/Copilot_20260819_204335.png" /></a></div>
```
NEW:
```

```
Evidence: AI-made picture with invented portraits of Newton and Popper and meaningless formulas («x⁻² + y⁻² = r²», «1/Σ = π», «f = nx»). Removed.

OLD:
```
Aristotle</strong> (384–322 BC)
```
NEW:
```
Αριστοτέλη</strong> (384–322 π.Χ.)
```
Evidence: English leftover.

OLD:
```
Ο <strong>Isaac Newton</strong> (1643–1727) επηρεάστηκε από αυτόν και ισχυρίστηκε ότι ανακάλυψε τους νόμους της φυσικής μέσω επαγωγής από δεδομένα.
```
NEW:
```
Ο <strong>Isaac Newton</strong> (1643–1727) έγραψε στα <em>Principia</em>, στη δεύτερη έκδοση του 1713, ότι οι προτάσεις συνάγονται από τα φαινόμενα και γίνονται γενικές με επαγωγή.
```
Evidence: General Scholium, https://en.wikipedia.org/wiki/General_Scholium (WebSearch excerpt): «particular propositions are inferred from the phenomena, and afterwards rendered general by induction», second edition 1713. No source found for a direct influence of Bacon on Newton.

OLD:
```
έδειξε ότι είναι αδύνατο να αποδείξουμε την αλήθεια ενός νόμου μέσω επαγωγής.
```
NEW:
```
έδειξε ότι η επαγωγή δεν μπορεί να αποδείξει λογικά την αλήθεια ενός γενικού νόμου.
```
Evidence: Precision; https://plato.stanford.edu/entries/induction-problem/

OLD:
```
εξέτασε πώς η <strong>μηχανική μάθηση</strong> επηρεάζει το πρόβλημα της επαγωγής.
```
NEW:
```
εξέτασε πώς η <strong>μηχανική μάθηση</strong> επηρεάζει το πρόβλημα της επαγωγής. Τα επιχειρήματά τους παρουσιάζονται στη συνέχεια.
```
Evidence: Marco Gillies, «Artificial Intelligence and Scientific Method» (May 2020), https://medium.com/machine-learning-for-all/artificial-intelligence-and-scientific-method-8f7bfd8be77b (WebSearch excerpt): paper written with his father Donald Gillies. The theses of the next paragraphs are theirs and were presented as facts.

OLD:
```
Ο Popper είχε δίκιο για την ανθρώπινη επιστήμη — οι άνθρωποι λειτουργούν με δημιουργικές ανακαλύψεις. Όμως οι υπολογιστές λειτουργούν διαφορετικά. Οι επιτυχίες της μηχανικής μάθησης δείχνουν ότι η επαγωγή είναι <strong>δυνατή</strong> — τουλάχιστον για μηχανές.
```
NEW:
```
Κατά τους Gillies, ο Popper δεν είχε άδικο όταν έγραφε, το 1963, γιατί τότε δεν υπήρχαν σημαντικά παραδείγματα μηχανικής επαγωγής στην επιστήμη. Οι επιτυχίες της μηχανικής μάθησης όμως δείχνουν, υποστηρίζουν, ότι η επαγωγή είναι <strong>δυνατή</strong>, τουλάχιστον για μηχανές. Η άποψη αυτή έχει και αντιπάλους: ο φιλόσοφος David Miller απαντά ότι τα προγράμματα αυτά φωτίζουν ελάχιστα το πρόβλημα της επαγωγής.
```
Evidence: Same source: «Popper was not so wrong when he made the remark in 1963»; D. Gillies, https://discovery-pp.ucl.ac.uk/id/eprint/17003/1/17003.pdf : «hardly any genuine and significant uses of Baconian or mechanical induction in science before the machine learning programs». D. Miller, «Machine Guessing I», https://wrap.warwick.ac.uk/168295/1/WRAP-Machine-Guessing-I-Miller-12.pdf : machine learning sheds little light on the problem of induction.

OLD:
```
Το συμπέρασμα είναι σαφές: η μηχανική μάθηση θα είναι ολοένα πιο σημαντική
```
NEW:
```
Η μηχανική μάθηση γίνεται πάντως ολοένα πιο σημαντική
```
Evidence: Softened: a forecast, not a conclusion.

## 32 — mathematics and natural sciences
OLD:
```
alt="Σύμβολα μαθηματικών και φυσικής σε μαυροπίνακα"
```
NEW:
```
alt="Δύο άνθρωποι μπροστά σε μαυροπίνακα γεμάτο σύμβολα και σχήματα"
```
Evidence: Alt describes the picture.

OLD:
```
>Infinitesimals<
```
NEW:
```
>Infinitesimal<
```
Evidence: Title of the book: «Infinitesimal: How a Dangerous Mathematical Theory Shaped the Modern World», first published 2014 (openlibrary.org search; timeshighereducation.com/books/…/2013940.article).

OLD:
```
το οποίο εξετάζει τη σύγκρουση ανάμεσα στη μαθηματική αυστηρότητα και τη φυσική πραγματικότητα, από τον 17ο αιώνα μέχρι σήμερα.
```
NEW:
```
το οποίο κυκλοφόρησε το 2014 και εξετάζει τη διαμάχη του 17ου αιώνα για τα απειροστά και τη σύνδεσή της με την πολιτική και τη θρησκεία.
```
Evidence: Times Higher Education and CERN Courier reviews (WebSearch excerpts): the book uses the 17th-century dispute over infinitesimals to link mathematics with politics and religion.

OLD:
```
συλλογιστική εκ των προτέρων (απαγωγή)
```
NEW:
```
παραγωγική συλλογιστική (deduction)
```
Evidence: «A priori» and «deductive» are different notions; Greek term for deduction in philosophy: παραγωγή (used so in ar4#31).

OLD:
```
συλλογιστική εκ των υστέρων (επαγωγή)
```
NEW:
```
επαγωγική συλλογιστική (induction)
```
Evidence: Same.

OLD:
```
Ο Amir Alexander υποστηρίζει ότι η <strong data-end="2214" data-start="2202">επιστήμη</strong> δεν αναδύθηκε από το χάος της άγνοιας, αλλά από μια <strong data-end="2302" data-start="2267">εσφαλμένη μαθηματική αισιοδοξία</strong>.
```
NEW:
```
Ο Amir Alexander περιγράφει πόσο γοήτευε τους στοχαστές του 17ου αιώνα η βεβαιότητα της <strong>ευκλείδειας γεωμετρίας</strong>.
```
Evidence: The claim that science was born from «mistaken mathematical optimism» is not in the reviews of the book. They say: «Hobbes and the Jesuits as defending Euclidean geometry as a model for certain truth and stable government» (CERN Courier, https://cern-courier.web.cern.ch/?p=101533).

OLD:
```
εμπνεύστηκε τις πολιτικές του θεωρίες από τη
```
NEW:
```
πήρε ως πρότυπο για την πολιτική του θεωρία τη
```
Evidence: Same source: Euclidean geometry as «a solid base for a consistent theory of government».

OLD:
```
alt="Από τα αξιώματα στην εξουσία: Η γοητεία της γεωμετρίας"
```
NEW:
```
alt="Το εξώφυλλο του «Λεβιάθαν» του Thomas Hobbes, 1651: ένας γίγαντας με στέμμα, φτιαγμένος από ανθρώπους"
```
Evidence: The picture is the frontispiece of the first edition (London, 1651).

OLD:
```
οι εξισώσεις της δεν έχουν λύσεις με απόδειξη.
```
NEW:
```
τα ερωτήματά της δεν απαντώνται με αποδείξεις.
```
Evidence: Society has no «equations».

OLD:
```
Από τον <strong data-end="3117" data-start="3106">Ντεκάρτ</strong> μέχρι τους <strong data-end="3156" data-start="3129">σχολαστικούς φιλοσόφους</strong>, πολλοί προσπάθησαν
```
NEW:
```
Από τον <strong>Ντεκάρτ</strong> μέχρι τον <strong>Σπινόζα</strong>, που έγραψε την <em>Ηθική</em> του «με γεωμετρικό τρόπο», πολλοί προσπάθησαν
```
Evidence: The scholastics are not an example of fascination with mathematical exactness. Spinoza’s Ethics is: https://en.wikipedia.org/w/index.php?action=raw&title=Q.E.D. : «demonstrated in geometrical order, with axioms and definitions followed by propositions».

OLD:
```
Μπορούν μόνο να την <strong data-end="3485" data-start="3470">περιγράψουν</strong>, όταν πρώτα έχει παρατηρηθεί και μετρηθεί.
```
NEW:
```
Μπορούν να την <strong>περιγράψουν</strong> και συχνά να προβλέψουν κάτι νέο, όπως τη θέση του Ποσειδώνα το 1846. Αλλά η πρόβλεψη ελέγχεται πάντα με παρατήρηση και μέτρηση.
```
Evidence: «Only after it has been observed» is false: the position of Neptune was computed before it was seen, https://mathshistory.st-andrews.ac.uk/HistTopics/Neptune_and_Pluto/

OLD:
```
<br data-end="3617" data-start="3614" />
Όπως έγραψε κάποτε ο φυσικός John Polkinghorne, <em data-end="3760" data-start="3665">«η φύση δεν είναι λογική, είναι ρεαλιστική· απλώς τυχαίνει να επιτρέπει τη λογική περιγραφή».</em>
```
NEW:
```

```
Evidence: The quotation of John Polkinghorne could not be traced (WebSearch, exact and free wording; his published view is nearly the opposite: the universe is «rationally transparent», https://www.westminster-abbey.org/charles-gore-memorial-lectures/charles-gore-lecture-2001/). Removed.

OLD:
```
είναι προϊόντα <strong
```
NEW:
```
στηρίζονται προς το παρόν στη <strong
```
Evidence: See next.

OLD:
```
μαθηματικής συνέπειας</strong>, όχι πειραματικής απόδειξης.
```
NEW:
```
μαθηματική συνέπεια</strong>, όχι σε πειραματική επιβεβαίωση.
```
Evidence: Experiments confirm, they do not prove (the article’s own distinction).

OLD:
```
και τα μαθηματικά χρειάζονται την επιστήμη για να δοκιμάσουν την εμβέλειά τους.
```
NEW:
```
και τα μαθηματικά παίρνουν συχνά από την επιστήμη νέα προβλήματα.
```
Evidence: Mathematics does not need science as a test.

## 33 — Münchhausen trilemma
OLD:
```
(<i><a
```
NEW:
```
(ή τρίλημμα του Αγρίππα, <i><a
```
Evidence: https://en.wikipedia.org/wiki/M%C3%BCnchhausen_trilemma (WebSearch excerpt): «also known as Agrippa’s trilemma or the Agrippan trilemma».

OLD:
```
είναι ένα από τα πιο διάσημα φιλοσοφικά επιχειρήματα 
για τα όρια της γνώσης.&nbsp;
```
NEW:
```
είναι ένα από τα πιο διάσημα φιλοσοφικά επιχειρήματα για τα όρια της γνώσης. Το όνομα το έδωσε ο Γερμανός φιλόσοφος Hans Albert το 1968, αλλά η ιδέα είναι αρχαία.
```
Evidence: Same: «coined by the German philosopher Hans Albert in 1968» (Traktat über kritische Vernunft).

OLD:
```
alt="Το Τρίλημμα του Μυνχάουζεν 🌀 – Μπορούμε Πραγματικά να Αποδείξουμε Κάτι;"
```
NEW:
```
alt="Ο βαρόνος Μυνχάουζεν πάνω στο άλογό του τραβά τον εαυτό του από τα μαλλιά για να βγει από τον βάλτο"
```
Evidence: Alt describes the painting (signed O. Herrfurth).

OLD:
```
Τι Είναι το Τρίλημμα του Μύνχάουζεν
```
NEW:
```
Τι Είναι το Τρίλημμα του Μυνχάουζεν
```
Evidence: Two accents on one word.

OLD:
```
<b>Βαρόνο Μύνχάουζεν</b>
```
NEW:
```
<b>Βαρόνο Μυνχάουζεν</b>
```
Evidence: Same.

OLD:
```
ο Μύνχάουζεν βρέθηκε βουτηγμένος
```
NEW:
```
ο Μυνχάουζεν βρέθηκε βουτηγμένος
```
Evidence: Same.

OLD:
```
Το Τρίλημμα του Μύνχάουζεν μας υπενθυμίζει
```
NEW:
```
Το Τρίλημμα του Μυνχάουζεν μας υπενθυμίζει
```
Evidence: Same.

OLD:
```
Το Τρίλημμα του Μύνχάουζεν δεν μας οδηγεί σε αδιέξοδο
```
NEW:
```
Το Τρίλημμα του Μυνχάουζεν δεν μας οδηγεί σε αδιέξοδο
```
Evidence: Same.

OLD:
```
η θεωρία της γνώσης παραδέχεται ότι η απόλυτη θεμελίωση είναι αδύνατη· 
  επιλέγουμε απλά <b>ένα συνεκτικό σύστημα</b> και εργαζόμαστε εντός του.
```
NEW:
```
κάθε σχολή δέχεται, στην ουσία, έναν από τους τρεις δρόμους: ο θεμελιωτισμός ξεκινά από βασικές αλήθειες, ο συνεκτικισμός ζητά πεποιθήσεις που στηρίζουν η μία την άλλη και ο απειρισμός δέχεται την άπειρη αλυσίδα λόγων.
```
Evidence: The text presented one school (coherentism) as the verdict of epistemology. The three answers (foundationalism, coherentism, infinitism) are the standard ones: https://plato.stanford.edu/entries/justep-foundational/ (Regress argument).

OLD:
```
<p style="font-size: 1.1em; font-weight: bold; text-align: justify;">
💡 Διαβάστε περισσότερα μαθηματικά και φιλοσοφικά θέματα στο  
<a href="https://eisatopon.blogspot.com" target="_blank">
Challenging Recreational Mathematics</a>!
</p>
```
NEW:
```

```
Evidence: Advertising line with a link to the old address eisatopon.blogspot.com under another name.

## 35 — Church–Turing thesis
OLD:
```
alt="Η Υπόθεση Church–Turing: Πότε η Σκέψη Έγινε Υπολογισμός"
```
NEW:
```
alt="Φωτογραφίες του Alonzo Church (αριστερά) και του Alan Turing (δεξιά)"
```
Evidence: Alt describes the picture.

OLD:
```
επιδίωκε να αποδείξει ότι όλα τα μαθηματικά μπορούσαν
```
NEW:
```
επιδίωκε, τη δεκαετία του 1920, να αποδείξει ότι όλα τα μαθηματικά μπορούσαν
```
Evidence: See next.

OLD:
```
σε ένα σύστημα απόλυτης λογικής.
```
NEW:
```
σε ένα σύστημα που θα είχε αποδειχθεί ότι δεν οδηγεί σε αντιφάσεις.
```
Evidence: The proof of consistency is the core of the programme: https://plato.stanford.edu/entries/hilbert-program/ ; «απόλυτη λογική» has no meaning.

OLD:
```
Αλλά το όνειρο αυτό άρχισε να ραγίζει με τα <strong data-end="1253" data-start="1229">παράδοξα του Russell</strong> και τα <strong data-end="1305" data-start="1261">θεωρήματα μη πληρότητας του Gödel (1931)</strong>.
```
NEW:
```
Το πρόγραμμα ήταν απάντηση σε αντιφάσεις όπως το <strong>παράδοξο του Russell</strong> (1901). Το όνειρο όμως κλονίστηκε με τα <strong>θεωρήματα μη πληρότητας του Gödel (1931)</strong>.
```
Evidence: Order of events reversed in the text: Russell’s paradox (1901) came before Hilbert’s programme (1920s) and was one of its causes, https://plato.stanford.edu/entries/hilbert-program/

OLD:
```
κάθε επαρκώς ισχυρό μαθηματικό σύστημα
```
NEW:
```
κάθε συνεπές και επαρκώς ισχυρό σύστημα αξιωμάτων, που τα αξιώματά του μπορεί να τα απαριθμήσει ένας αλγόριθμος,
```
Evidence: Without consistency and effective axioms the theorem is false (an inconsistent system proves everything).

OLD:
```
Ο Church και η Επισήμανση του «Υπολογίσιμου»
```
NEW:
```
Ο Church και ο Ορισμός του «Υπολογίσιμου»
```
Evidence: Wrong word.

OLD:
```
Με απλά λόγια, είπε:</p><blockquote data-end="2043" data-start="1960">
<p data-end="2043" data-start="1962">«Ό,τι μπορούμε να υπολογίσουμε μηχανικά, μπορούμε να το εκφράσουμε μαθηματικά.»</p>
</blockquote>
```
NEW:
```
Με απλά λόγια: ό,τι υπολογίζεται μηχανικά, περιγράφεται με τον λ-λογισμό.</p>
```
Evidence: Invented quotation. Church’s wording: the notion should be identified «with the notion of a recursive function of positive integers (or of a λ-definable function of positive integers)», https://en.wikipedia.org/w/index.php?action=raw&title=Church–Turing_thesis

OLD:
```
Σχεδόν ταυτόχρονα, χωρίς να γνωρίζουν ο ένας τον άλλον,
```
NEW:
```
Το 1936, σχεδόν ταυτόχρονα και πριν μάθει για τη δουλειά του Church,
```
Evidence: Same page: «In 1936, before learning of Church’s work».

OLD:
```
Με άλλα λόγια, κάθε “νοητικά εκτελέσιμη” διαδικασία είναι ισοδύναμη με αυτό που μπορεί να κάνει ένας υπολογιστής.
```
NEW:
```
Με άλλα λόγια, κάθε διαδικασία με σαφή, βήμα προς βήμα οδηγίες μπορεί να γίνει πρόγραμμα. Οι ορισμοί του Church και του Turing, μαζί με τις αναδρομικές συναρτήσεις, αποδείχθηκαν ισοδύναμοι: δίνουν ακριβώς τις ίδιες υπολογίσιμες συναρτήσεις.
```
Evidence: «Every mentally executable process» is not what the thesis says (it speaks of effective methods). Same page: «Church, Kleene, and Turing proved that these three formally defined classes of computable functions coincide».

OLD:
```
Μετά τον Β΄ Παγκόσμιο Πόλεμο, οι πρώτοι ηλεκτρονικοί υπολογιστές (ENIAC, Colossus, UNIVAC) απέδειξαν εμπράκτως ότι
```
NEW:
```
Οι πρώτοι ηλεκτρονικοί υπολογιστές, από τον Colossus (1943–44) και τον ENIAC (1945) ως τον UNIVAC (1951), έδειξαν στην πράξη ότι
```
Evidence: Colossus worked during the war: Mark 1 working December 1943, at Bletchley Park early 1944, https://en.wikipedia.org/w/index.php?action=raw&title=Colossus_computer ; ENIAC completed 1945, UNIVAC I 1951.

OLD:
```
Μπορεί μια <strong data-end="3909" data-start="3888">τεχνητή νοημοσύνη</strong> να εκτελέσει πράξεις που δεν περιγράφονται αλγοριθμικά;
```
NEW:
```
Μπορεί μια <strong>τεχνητή νοημοσύνη</strong> να υπολογίσει κάτι που καμία Μηχανή Turing δεν υπολογίζει;
```
Evidence: A question that means something in the frame of the thesis.

OLD:
```
Μέχρι στιγμής, η απάντηση είναι <strong data-end="4008" data-start="4001">όχι</strong>.<br data-end="4012" data-start="4009" />
Ακόμη και οι πιο προηγμένες μηχανές υπακούουν στη λογική της υπολογισιμότητας.<br data-end="4093" data-start="4090" />
Η Υπόθεση Church–Turing παραμένει <strong data-end="4176" data-start="4127">ο αόρατος νόμος του σύμπαντος της πληροφορίας</strong>.
```
NEW:
```
Απ’ όσο ξέρουμε, <strong>όχι</strong>. Ένας κβαντικός υπολογιστής μπορεί να είναι πολύ ταχύτερος σε ορισμένα προβλήματα, αλλά δεν υπολογίζει συναρτήσεις που δεν υπολογίζει μια Μηχανή Turing. Αυτό που αμφισβητεί είναι μια ισχυρότερη εκδοχή της υπόθεσης, που αφορά την ταχύτητα.
```
Evidence: Same page: «The Church–Turing thesis says nothing about the efficiency with which one model of computation can simulate another»; the «extended» (complexity-theoretic) thesis is the one that quantum computers challenge. Hype sentence removed.

OLD:
```
προσπαθώντας να πλησιάσει ό,τι ο Turing ονόμασε <strong data-end="4658" data-start="4632">“μηχανή που σκέφτεται”</strong>.
```
NEW:
```
ενώ το ερώτημα που έθεσε ο Turing το 1950, «μπορούν οι μηχανές να σκέφτονται;», παραμένει ανοιχτό.
```
Evidence: Turing, «Computing Machinery and Intelligence», Mind 59 (1950): «I propose to consider the question, “Can machines think?”». He named no «machine that thinks».

## 36 — Gödel and mathematical content
OLD:
```
>Κουρτ Γκέτελ</strong>, μέσα από τα περίφημα θεωρήματά του, δεν απλώς ανέδειξε
```
NEW:
```
>Κουρτ Γκέντελ</strong>, μέσα από τα περίφημα θεωρήματά του, δεν ανέδειξε απλώς
```
Evidence: Grammar; the blog writes Γκέντελ everywhere else.

OLD:
```
alt="Η Συνεισφορά του Κουρτ Γκέτελ στην Κατανόηση του Περιεχομένου των Μαθηματικών"
```
NEW:
```
alt="Ο Kurt Gödel καθισμένος μπροστά σε μαυροπίνακα"
```
Evidence: Alt describes the photo.

OLD:
```
αρκετά ισχυρό ώστε να εκφράσει την αριθμητική, υπάρχουν
```
NEW:
```
αρκετά ισχυρό ώστε να εκφράσει την αριθμητική, με αξιώματα που μπορεί να τα απαριθμήσει ένας αλγόριθμος, υπάρχουν
```
Evidence: Necessary hypothesis: the system of all true sentences of arithmetic is consistent and complete, but not effectively axiomatized.

OLD:
```
>Η προσέγγιση του Γκέτελ υποστηρίζει ότι η <strong data-end="1394" data-start="1337">σημασιολογική πλευρά — το περιεχόμενο — είναι κρίσιμη</strong> για την πλήρη κατανόηση των μαθηματικών και ότι η <strong data-end="1493" data-start="1445">μαθηματική αλήθεια δεν μπορεί να περιοριστεί</strong> απλά σε ένα σύστημα κανόνων ή αξιωμάτων.
```
NEW:
```
>Ο ίδιος ο Γκέντελ χρησιμοποίησε τα θεωρήματά του σε ένα φιλοσοφικό επιχείρημα, στη διάλεξη Gibbs (1951) και στο χειρόγραφο «Είναι τα μαθηματικά σύνταξη της γλώσσας;» (1953–1959), που δεν το δημοσίευσε ποτέ. Εκεί απαντούσε στον Carnap και σε όσους θεωρούσαν τις μαθηματικές προτάσεις απλές συμβάσεις για τη χρήση συμβόλων, <strong>χωρίς περιεχόμενο</strong>. Για να εμπιστευτούμε τέτοιους κανόνες, έλεγε, πρέπει πρώτα να ξέρουμε ότι δεν οδηγούν σε αντίφαση. Αυτό όμως, σύμφωνα με το δεύτερο θεώρημα μη πληρότητας, δεν αποδεικνύεται μέσα από τους ίδιους τους κανόνες. Χρειάζεται μαθηματική γνώση απ’ έξω, δηλαδή ακριβώς το περιεχόμενο που οι κανόνες υποτίθεται ότι αντικαθιστούν.
```
Evidence: The real argument of Gödel about «content», absent from the text: https://plato.stanford.edu/entries/goedel/content-mathematics.html : «The argument uses the Second Incompleteness Theorem to refute the view that mathematics is devoid of content. Gödel referred to this as the “syntactical view,” and identified it with Carnap … consistency will never be intrinsic to the system; it must always be imported “from the outside”».

OLD:
```
>Αυτό ανοίγει το δρόμο για μια φιλοσοφική θεώρηση των μαθηματικών ως επιστήμης που εμπλέκει όχι μόνο
```
NEW:
```
>Έτσι τα μαθηματικά δεν είναι μόνο
```
Evidence: Shorter, follows from the paragraph before.

OLD:
```
τον <strong data-end="1658" data-start="1640">τυπικό λογισμό</strong>, αλλά και την
```
NEW:
```
<strong>τυπικός λογισμός</strong>, αλλά και
```
Evidence: Syntax of the edited sentence.

OLD:
```
ερμηνεία, τη γλώσσα και το νόημα</strong>
```
NEW:
```
ερμηνεία, γλώσσα και νόημα</strong>
```
Evidence: Same.

## 38 — simulation argument
OLD:
```
alt="Mathematical depiction of Gödel’s incompleteness applied to the universe’s structure."
```
NEW:
```
alt="Σπειροειδής γαλαξίας πάνω σε πράσινο φόντο από μηδενικά και άσους"
```
Evidence: Alt describes the picture.

OLD:
```
alt="Why the Universe Cannot Be a Simulation: A Mathematical Breakdown of Reality"/> Ελληνικά
```
NEW:
```
alt=""/> Ελληνικά
```
Evidence: Flag icon with the title of the post as alt text.

OLD:
```
alt="Why the Universe Cannot Be a Simulation: A Mathematical Breakdown of Reality - Εικόνα 2"/> English
```
NEW:
```
alt=""/> English
```
Evidence: Same.

OLD:
```
🧩 Μήπως Ζούμε σε Προσομοίωση; Η Μαθηματική Απόδειξη που Ανατρέπει το Σενάριο
```
NEW:
```
Μήπως ζούμε σε προσομοίωση; Το επιχείρημα με το θεώρημα του Gödel
```
Evidence: There is an argument, not an accepted proof (see below).

OLD:
```
<p>Μια νέα έρευνα όμως, από το <strong>UBC Okanagan</strong>, φέρνει ένα εντυπωσιακό «όχι».  
    Όχι φιλοσοφικό.  
    Όχι συναισθηματικό.  
    <strong>Μαθηματικό.</strong></p>

    <p>Και το επιχείρημα βασίζεται στον <strong>Kurt Gödel</strong> — έναν από τους σημαντικότερους μαθηματικούς
    όλων των εποχών.</p>
```
NEW:
```
<p>Το 2025 οι φυσικοί Mir Faizal, Lawrence M. Krauss, Arshid Shabir και Francesco Marino απάντησαν «όχι» σε <a href="https://arxiv.org/abs/2507.22950" rel="noopener" target="_blank">άρθρο τους</a> στο <em>Journal of Holography Applications in Physics</em>. Το πανεπιστήμιο <strong>UBC Okanagan</strong>, με το οποίο συνεργάζεται ο Faizal, το παρουσίασε ως μαθηματική απόδειξη.</p>

    <p>Το επιχείρημα στηρίζεται στον <strong>Kurt Gödel</strong>. Στηρίζεται όμως και σε υποθέσεις για τη φυσική, και έχει δεχτεί κριτική.</p>
```
Evidence: https://arxiv.org/abs/2507.22950 : authors, «Journal reference: Journal of Holography Applications in Physics 5 (2), 10-21 (2025)», «Because any putative simulation of the universe would itself be algorithmic, this framework also implies that the universe cannot be a simulation». https://news.ok.ubc.ca/2025/10/30/ubco-study-debunks-the-idea-that-the-universe-is-a-computer-simulation/ : «Dr. Mir Faizal, Adjunct Professor»; «has mathematically proven this isn’t just unlikely—it’s impossible». The text gave the press release as a fact and named no author.

OLD:
```
<h3>🧠 Τι απέδειξαν οι ερευνητές;</h3>

    <p>Μελετώντας τη δομή της φυσικής πραγματικότητας, οι επιστήμονες χρησιμοποίησαν το περίφημο
    <strong>Θεώρημα μη-πληρότητας του Gödel</strong>.</p>

    <p>Το θεώρημα λέει κάτι απλό, αλλά εκρηκτικό:</p>

    <p style="text-align: center;">
      <strong>Κανένα σύστημα κανόνων (αλγόριθμος) δεν μπορεί να περιγράψει πλήρως μια πραγματικότητα
      που είναι αληθινή, ολοκληρωμένη και συνεπής.</strong>
    </p>

    <p>Με άλλα λόγια:</p>

    <ul>
      <li>Αν το σύμπαν ήταν <strong>αλγόριθμος</strong>, θα έπρεπε να χωράει σε ένα πλήρες σύνολο κανόνων.</li>
      <li>Όμως η ίδια η φύση παράγει <strong>«μη-αλγοριθμικές» αλήθειες</strong>.</li>
    </ul>

    <p>Άρα, <strong>δεν μπορεί να είναι προσομοίωση</strong>.</p>

    <h3>🧬 Παράδειγμα για να γίνει κατανοητό</h3>

    <p>Φαντάσου έναν τέλειο υπολογιστή που προσπαθεί να περιγράψει κάθε λεπτομέρεια της πραγματικότητας.</p>

    <p>Όμως:</p>

    <ul>
      <li>Υπάρχουν φυσικά φαινόμενα που <strong>δεν λύνονται αλγοριθμικά</strong>.</li>
      <li>Η κβαντική φυσική μπορεί να δίνει απαντήσεις χωρίς πλήρως καθορισμένους, υπολογίσιμους κανόνες.</li>
      <li>Συστήματα όπως ο ανθρώπινος εγκέφαλος ή το κλίμα εμφανίζουν
          <strong>μη υπολογίσιμες συμπεριφορές</strong>.</li>
    </ul>

    <p>Αυτό σημαίνει ότι οποιοσδήποτε «υπερ-υπολογιστής» προσομοίωσης θα έπρεπε να λύνει προβλήματα που τα ίδια
    τα μαθηματικά δηλώνουν ότι <strong>δεν μπορούν να λυθούν</strong> με αλγοριθμικό τρόπο.</p>

    <h3>🔎 Τι σημαίνει αυτό για τη θεωρία της προσομοίωσης;</h3>

    <p>Η νέα έρευνα υποστηρίζει ότι:</p>

    <ul>
      <li>Η πραγματικότητα περιέχει στοιχεία που <strong>δεν παράγονται από υπολογισμούς</strong>.</li>
      <li>Αυτά τα στοιχεία είναι <strong>δομικά</strong> και απαραίτητα στην ίδια τη φυσική.</li>
    </ul>

    <p>Άρα, η ύπαρξή μας δεν μπορεί να είναι προϊόν ενός προγράμματος, επειδή κανένα πρόγραμμα δεν θα μπορούσε να
    περιγράψει πλήρως τα ίδια τα θεμέλια του σύμπαντος.</p>
```
NEW:
```
<h3>Τι υποστηρίζουν οι ερευνητές;</h3>

    <p>Αφετηρία είναι το πρώτο <strong>θεώρημα μη πληρότητας του Gödel</strong> (1931):</p>

    <p style="text-align: center;">
      <strong>Σε κάθε συνεπές σύστημα αξιωμάτων που περιέχει τη βασική αριθμητική, και που τα αξιώματά του τα παράγει ένας αλγόριθμος, υπάρχουν αληθείς προτάσεις που δεν αποδεικνύονται μέσα στο σύστημα.</strong>
    </p>

    <p>Οι συγγραφείς συνεχίζουν έτσι:</p>

    <ul>
      <li>Μια πλήρης «θεωρία των πάντων» θα ήταν και αυτή ένα σύστημα αξιωμάτων με αλγοριθμικούς υπολογισμούς.</li>
      <li>Άρα θα άφηνε έξω αλήθειες για τον φυσικό κόσμο, που προσεγγίζονται μόνο με «μη αλγοριθμική κατανόηση».</li>
      <li>Κάθε προσομοίωση είναι αλγόριθμος, άρα το σύμπαν <strong>δεν μπορεί να είναι προσομοίωση</strong>.</li>
    </ul>

    <h3>Πού βρίσκεται το αδύναμο σημείο;</h3>

    <p>Το θεώρημα του Gödel μιλά για το τι <strong>αποδεικνύεται</strong> από αξιώματα. Δεν λέει ότι μια διαδικασία δεν μπορεί να <strong>εκτελεστεί</strong> από υπολογιστή.</p>

    <p>Ένα γνωστό παράδειγμα είναι το <em>Παιχνίδι της Ζωής</em> του Conway. Οι κανόνες του είναι λίγοι και κάθε υπολογιστής το προσομοιώνει βήμα προς βήμα. Κι όμως, κανένας αλγόριθμος δεν απαντά για κάθε αρχική διάταξη αν το σχέδιο θα σβήσει κάποτε. Ένας κόσμος μπορεί λοιπόν να έχει ερωτήματα χωρίς αλγοριθμική απάντηση και ταυτόχρονα να είναι προσομοίωση.</p>

    <p>Επιπλέον, δεν γνωρίζουμε κανένα φυσικό φαινόμενο για το οποίο να έχει αποδειχθεί ότι δεν υπολογίζεται αλγοριθμικά. Ο εγκέφαλος και το κλίμα είναι εξαιρετικά πολύπλοκα, αλλά το «πολύπλοκο» δεν σημαίνει «μη υπολογίσιμο».</p>
```
Evidence: The boxed «theorem» was not Gödel’s theorem, and the claims «brain and climate show non-computable behaviour» are not in the paper (abstract at https://arxiv.org/abs/2507.22950: «certain facets of reality will remain computationally undecidable and can be accessed only through non-algorithmic understanding»). Criticism: https://svgn.substack.com/p/undecidability-does-not-kill-simulation (WebSearch excerpt): «Gödel style incompleteness is about what follows from axioms under inference rules, not about whether a process can run». Game of Life is Turing complete and its long-term questions are undecidable: https://en.wikipedia.org/w/index.php?title=Conway%27s_Game_of_Life&action=raw ; own post 7605076731879297371.

OLD:
```
<p>Με άλλα λόγια, αν υπήρχε ένας «προσομοιωτής», θα έπρεπε να κάνει κάτι
    <strong>μαθηματικά αδύνατο</strong>.</p>

    <h3>🌌 Τι μένει ανοιχτό;</h3>

    <p>Η έρευνα δεν λέει απλώς «δεν είμαστε προσομοίωση»· λέει κάτι βαθύτερο:</p>

    <ul>
      <li>Η φύση είναι πιο περίπλοκη από οποιοδήποτε σύστημα κανόνων μπορούμε να φανταστούμε.</li>
      <li>Η φυσική πραγματικότητα έχει <strong>μη-αλγοριθμική</strong> διάσταση.</li>
      <li>Η ιδέα ότι «κάποιος τρέχει το σύμπαν σε έναν υπολογιστή» δεν συμβαδίζει με τα ίδια τα μαθηματικά.</li>
    </ul>

    <p>Σε πρακτικό επίπεδο, αυτό λειτουργεί σαν μια μορφή:</p>

    <ul>
      <li><strong>απόδειξης της αυτονομίας της φυσικής</strong>,</li>
      <li><strong>απόρριψης</strong> της απλής εκδοχής της θεωρίας προσομοίωσης,</li>
      <li>υπενθύμισης ότι η πραγματικότητα δεν είναι μόνο κώδικας — είναι κάτι <strong>βαθύτερο</strong>.</li>
    </ul>
```
NEW:
```
<h3>Τι μένει ανοιχτό;</h3>

    <p>Σχεδόν όλα. Δεν έχουμε τελική θεωρία της κβαντικής βαρύτητας, ώστε να ξέρουμε αν οι νόμοι της φύσης είναι πλήρως υπολογίσιμοι. Και δεν ξέρουμε πείραμα που να ξεχωρίζει με βεβαιότητα μια καλή προσομοίωση από την «πραγματική» πραγματικότητα.</p>

    <p>Η εργασία του 2025 είναι μια ενδιαφέρουσα σύνδεση της λογικής με τη φυσική. Δεν είναι, όμως, μια γενικά αποδεκτή <strong>μαθηματική απόδειξη</strong> για τον κόσμο μας.</p>
```
Evidence: Conclusions rewritten to what the paper and its critics support.

OLD:
```
🧩 Why the Universe Cannot Be a Simulation: A Mathematical Breakdown of Reality</h2>
```
NEW:
```
Can the universe be a simulation? The argument from Gödel’s theorem</h2>
```
Evidence: Same as in Greek.

OLD:
```
<p>New research from <strong>UBC Okanagan</strong>, however, puts forward a striking answer:  
    Not a philosophical “no”.  
    Not an emotional “no”.  
    A <strong>mathematical</strong> one.</p>

    <p>The core of the argument relies on <strong>Kurt Gödel’s incompleteness theorem</strong>.</p>
```
NEW:
```
<p>In 2025 the physicists Mir Faizal, Lawrence M. Krauss, Arshid Shabir and Francesco Marino answered “no” in <a href="https://arxiv.org/abs/2507.22950" rel="noopener" target="_blank">a paper</a> in the <em>Journal of Holography Applications in Physics</em>. The university <strong>UBC Okanagan</strong>, where Faizal is an adjunct professor, presented it as a mathematical proof.</p>

    <p>The argument relies on <strong>Kurt Gödel</strong>. But it also relies on assumptions about physics, and it has been criticised.</p>
```
Evidence: Same as in Greek.

OLD:
```
<h3>🧠 What did the researchers show?</h3>

    <p>By examining the structure of physical reality, the researchers used Gödel’s incompleteness theorem to argue
    that:</p>

    <p style="text-align: center;">
      <strong>No system of rules (no algorithm) can fully describe a reality that is true, complete and consistent.</strong>
    </p>

    <p>If the universe were the output of an algorithm, it would have to be captured by a complete, computable set
    of rules. But nature itself seems to generate <strong>non-algorithmic truths</strong>.</p>

    <p>Therefore, the universe <strong>cannot be a simulation</strong> in the straightforward, algorithmic sense.</p>

    <h3>🧬 An intuitive way to see it</h3>

    <p>Imagine a perfect computer trying to describe every aspect of reality.</p>

    <ul>
      <li>Some physical phenomena are <strong>not algorithmically solvable</strong>.</li>
      <li>Quantum physics can lead to behaviour that resists neat, fully computable rules.</li>
      <li>Complex systems like the human brain or the climate display
          <strong>non-computable patterns</strong>.</li>
    </ul>

    <p>This implies that any hypothetical “super-simulator” would be forced to solve problems that mathematics
    itself tells us are <strong>unsolvable by algorithms</strong>.</p>

    <h3>🔎 What does this mean for the simulation hypothesis?</h3>

    <p>The new line of argument suggests that:</p>

    <ul>
      <li>Reality contains elements that do <strong>not</strong> arise from computation.</li>
      <li>These elements are <strong>structural</strong> and essential to physics itself.</li>
    </ul>

    <p>So our existence is unlikely to be the product of a program, because no program could fully encode the
    very foundations of the universe.</p>
```
NEW:
```
<h3>What do the researchers argue?</h3>

    <p>The starting point is <strong>Gödel’s first incompleteness theorem</strong> (1931):</p>

    <p style="text-align: center;">
      <strong>In every consistent axiom system that contains basic arithmetic, and whose axioms can be listed by an algorithm, there are true statements that the system cannot prove.</strong>
    </p>

    <p>The authors continue as follows:</p>

    <ul>
      <li>A complete “theory of everything” would itself be an axiom system with algorithmic calculations.</li>
      <li>So it would miss truths about the physical world, which can be reached only by “non-algorithmic understanding”.</li>
      <li>Every simulation is an algorithm, so the universe <strong>cannot be a simulation</strong>.</li>
    </ul>

    <h3>Where is the weak point?</h3>

    <p>Gödel’s theorem is about what can be <strong>proved</strong> from axioms. It does not say that a process cannot be <strong>run</strong> on a computer.</p>

    <p>A well-known example is Conway’s <em>Game of Life</em>. It has very few rules, and any computer can simulate it step by step. Yet no algorithm can decide, for every starting pattern, whether the pattern will eventually die out. So a world may have questions without an algorithmic answer and still be a simulation.</p>

    <p>Moreover, we know of no physical phenomenon that has been proved to be non-computable. The brain and the climate are extremely complex, but “complex” does not mean “non-computable”.</p>
```
Evidence: Same as in Greek.

OLD:
```
<p>In other words, if there were a “simulator”, it would have to perform something
    <strong>mathematically impossible</strong>.</p>

    <h3>🌌 What remains open?</h3>

    <p>The research does not simply say “we are not in a simulation”. It points to something deeper:</p>

    <ul>
      <li>Nature is more complex than any rule-based system we can write down.</li>
      <li>Physical reality appears to have a <strong>non-computable</strong> dimension.</li>
      <li>The foundations of reality lie, at least in part, <strong>beyond computation</strong>.</li>
    </ul>

    <p>In practical terms, this acts as:</p>

    <ul>
      <li>a kind of argument for the <strong>autonomy of physics</strong>,</li>
      <li>a challenge to the simple form of the simulation hypothesis,</li>
      <li>a reminder that reality is not just code — it is something <strong>deeper</strong>.</li>
    </ul>
```
NEW:
```
<h3>What remains open?</h3>

    <p>Almost everything. We have no final theory of quantum gravity that would tell us whether the laws of nature are fully computable. And we know of no experiment that could tell a good simulation from “real” reality with certainty.</p>

    <p>The 2025 paper is an interesting link between logic and physics. It is not a generally accepted <strong>mathematical proof</strong> about our world.</p>
```
Evidence: Same as in Greek.

## 40 — elegant proof
OLD:
```
alt="Τι σημαίνει «κομψή» απόδειξη στα Μαθηματικά;"
```
NEW:
```
alt="Φωτεινός κύκλος μέσα σε ανοιχτό τετράγωνο παράθυρο"
```
Evidence: Alt describes the picture.

OLD:
```
 Όπως παραδέχεται ο John Conway:</p>
<blockquote data-end="1005" data-start="887">
<p data-end="1005" data-start="889" style="text-align: justify;">«Μου αρέσουν τα συνδυαστικά θέματα που άλλοι θεωρούν χάσιμο χρόνου — γιατί σε αυτά βρίσκω την πραγματική κομψότητα.»<span></span></p><a name='more'></a><p></p>
</blockquote>
```
NEW:
```
<span></span></p><a name='more'></a><p></p>
```
Evidence: No source for this sentence of Conway (WebSearch, two queries: Conway + elegance/elegant proof/waste of time/combinatorial; only his general love of games is documented). Removed.

OLD:
```
Σύμφωνα με τους περισσότερους μαθηματικούς, ισχύουν συνήθως τρία βασικά κριτήρια:
```
NEW:
```
Συνήθως αναφέρονται τρία γνωρίσματα:
```
Evidence: No survey of «most mathematicians» exists; «mathematicians have customarily thought of beautiful proofs as short and simple», https://en.wikipedia.org/w/index.php?action=raw&title=Mathematical_beauty

OLD:
```
Ο Ευκλείδης ακολούθησε μια στρατηγική <strong data-end="1951" data-start="1929">απόδειξης με άτοπο</strong> (reductio ad absurdum). Ας δούμε τα βήματα:
```
NEW:
```
Ο Ευκλείδης (<em>Στοιχεία</em>, IX.20) δεν υπέθεσε ότι οι πρώτοι είναι πεπερασμένοι. Έδειξε ότι, όσους πρώτους κι αν μας δώσουν, υπάρχει ακόμη ένας. Σήμερα η ίδια ιδέα γράφεται συχνά ως <strong>απαγωγή σε άτοπο</strong> (reductio ad absurdum). Ας δούμε τα βήματα αυτής της μορφής:
```
Evidence: Euclid IX.20, https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html : «Prime numbers are more than any assigned multitude of prime numbers. Let A, B, and C be the assigned prime numbers. I say that there are more prime numbers than A, B, and C.» The whole proof is direct, not by contradiction.

OLD:
```
που δεν βρίσκεται στη λίστα μας.
```
NEW:
```
που δεν βρίσκεται στη λίστα μας. Συμβαίνουν και τα δύο: το 2 × 3 + 1 = 7 είναι πρώτος, ενώ το 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30031 = 59 × 509 δεν είναι.
```
Evidence: ar4B_calc.py: 2·3·5·7·11·13 + 1 = 30031 = 59·509. The usual misunderstanding is that P is always prime.

OLD:
```
>αντικρούει</strong>
```
NEW:
```
>αντιφάσκει</strong> με
```
Evidence: «Αντικρούει την υπόθεση» is not the term; the hypothesis is contradicted.

OLD:
```
Όπως έλεγε ο Paul Erdős, <em data-end="3586" data-start="3529">«ο Θεός έχει ένα βιβλίο με τις πιο όμορφες αποδείξεις».</em>
```
NEW:
```
Ο Paul Erdős έλεγε χαριτολογώντας ότι ο Θεός έχει ένα βιβλίο, «Το Βιβλίο», με την πιο όμορφη απόδειξη κάθε θεωρήματος.
```
Evidence: Paraphrase, not a literal quotation: «Paul Erdős, who often referred to “The Book” in which God keeps the most elegant proof of each mathematical theorem», https://www.wikipedia.org/wiki/Proofs_from_THE_BOOK

OLD:
```
Η απόδειξη του Ευκλείδη σίγουρα κατέχει μία από τις πρώτες σελίδες.
```
NEW:
```
Το βιβλίο των Aigner και Ziegler <em>Proofs from THE BOOK</em> (1998) ξεκινά πράγματι με έξι αποδείξεις ότι οι πρώτοι είναι άπειροι.
```
Evidence: Same source (WebSearch excerpt): published 1998; «opening section gives six different proofs that there are infinitely many prime numbers».

OLD:
```
η κομψότητα δεν είναι πολυτέλεια — <strong data-end="3741" data-start="3716">είναι σημάδι αλήθειας</strong>.
```
NEW:
```
η κομψότητα δεν είναι πολυτέλεια: μας βοηθά να καταλάβουμε <strong>γιατί</strong> κάτι ισχύει.
```
Evidence: Elegance is no sign of truth; many elegant conjectures are false.

OLD:
```
<p data-end="3392" data-start="3348" style="text-align: justify;">Ο Irving Kaplansky το είχε συνοψίσει τέλεια:</p>
<blockquote data-end="3480" data-start="3393">
<p data-end="3480" data-start="3395" style="text-align: justify;">«Μια κομψή απόδειξη αποκαλύπτεται μπροστά στα μάτια μας και μας γεμίζει ενθουσιασμό.»</p>
</blockquote>

```
NEW:
```

```
Evidence: The quotation of Kaplansky («An elegant proof…») could not be traced (two WebSearch queries). Removed.

## 41 — mathematical beauty
OLD:
```
alt="Ένας αφηρημένος εξπρεσιονιστικός πίνακας ζωγραφικής (16:9) σε καμβά με πλούσια υφή impasto, που εξερευνά την υποκειμενική φύση της μαθηματικής ομορφιάς. Στα δεξιά, μια αυστηρή, οργανωμένη γεωμετρική δομή από ομόκεντρα τετράγωνα και λεπτές κατασκευαστικές γραμμές γραφίτη αναδύεται μέσα από αυθόρμητες, εκφραστικές πινελιές και χρωματικά πεδία. Η σύνθεση συνδυάζει μπλε ουλτραμαρίν, ζωηρό κίτρινο της καλέντουλας, ψυχρό πράσινο της μέντας, ροζ του σμέουρου και θερμό γκρι. Επάνω αριστερά αναγράφεται ο τίτλος «Mathematical Beauty» και ο υπότιτλος «Is Beauty in the Eye of the Mathematician?», ενώ στην κάτω δεξιά γωνία εμφανίζεται το λογότυπο «eisatopon.gr»."
```
NEW:
```
alt="Αφηρημένος πίνακας με ομόκεντρα τετράγωνα και χρωματιστές πινελιές, με τον τίτλο «Mathematical Beauty»"
```
Evidence: Alt text written as an image prompt («16:9», «impasto»); shortened.

OLD:
```
χωρίς αυτό να συνεπάγεται αναγκαστικά ότι θεωρήθηκε και αισθητικά όμορφη.
```
NEW:
```
αλλά, όπως έγραψε, κανείς δεν σκέφτηκε να την ονομάσει όμορφη, ούτε τότε ούτε αργότερα.
```
Evidence: What Rota says, https://en.wikipedia.org/w/index.php?action=raw&title=Mathematical_beauty : «it did not occur to anyone to call such a fact beautiful, then or now» (Rota 1997, p. 172).

## 42 — Q.E.D.
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhchR9sRiYDn7dsCWtDS5mo1fFZhfGm1u1McNOgEG3ndBM-qdpbkWZptZHZ-41qejvTfuaC4zG-av1XiZSTUdXJrm_QRd4cHqsRKiX7U321eFrds4zuLbBBxChecIXg261BM3XJOjLEH72m7aON6OLAAqsGtDqI9VkUmiuI8xtC75bkcKbiLJhVxXbt2FA/s1156/qed-world.jpg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="681" data-original-width="1156" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhchR9sRiYDn7dsCWtDS5mo1fFZhfGm1u1McNOgEG3ndBM-qdpbkWZptZHZ-41qejvTfuaC4zG-av1XiZSTUdXJrm_QRd4cHqsRKiX7U321eFrds4zuLbBBxChecIXg261BM3XJOjLEH72m7aON6OLAAqsGtDqI9VkUmiuI8xtC75bkcKbiLJhVxXbt2FA/s1600/qed-world.jpg" alt="Ετυμολογία και Σημασία"/></a></div>
```
NEW:
```
<div style="margin: 18px auto; max-width: 420px;"><svg aria-label="Τρεις τρόποι να κλείσει μια απόδειξη: ὅπερ ἔδει δεῖξαι στον Ευκλείδη, Q.E.D. στα λατινικά, μαύρο τετράγωνο στα νεότερα βιβλία." role="img" style="display: block; height: auto; width: 100%;" viewBox="0 0 360 190" xmlns="http://www.w3.org/2000/svg"><rect fill="#f3f6f9" height="190" rx="12" width="360" x="0" y="0"></rect><g fill="#1f4e7b" font-family="Georgia,serif" text-anchor="middle"><text font-size="22" x="180" y="42">ὅπερ ἔδει δεῖξαι</text><text font-size="24" x="180" y="104">Q.E.D.</text></g><rect fill="#1f4e7b" height="22" width="22" x="169" y="146"></rect><g stroke="#90a4ae" stroke-width="2"><line x1="180" x2="180" y1="54" y2="78"></line><line x1="180" x2="180" y1="114" y2="138"></line></g></svg></div>
```
Evidence: AI-made picture with a meaningless seal, garbled chalk writing, a judge’s hammer and a tennis racket. Replaced by a small drawing of the three endings that the text describes.

OLD:
```
Οι Ρωμαίοι μαθηματικοί αργότερα μετέφρασαν αυτή την παράδοση στα λατινικά, και το Q.E.D. καθιερώθηκε ως τυπικό σύμβολο κατά τους μεσαιωνικούς και νεότερους χρόνους.
```
NEW:
```
Η λατινική φράση είναι μετάφραση της ελληνικής. Τη συναντάμε το 1501 σε μετάφραση του Ευκλείδη από τον Giorgio Valla, ενώ η συντομογραφία q.e.d. εμφανίζεται το 1598 και διαδίδεται τον 17ο αιώνα.
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Q.E.D. : «The Latin phrase is attested in a 1501 Euclid translation of Giorgio Valla. Its abbreviation q.e.d. is used once in 1598 by Johannes Praetorius, more in 1643 by Anton Deusing». No «Roman mathematicians» translated the phrase.

OLD:
```
(μαύρο τετράγωνο) - το πιο διαδεδομένο σύγχρονο σύμβολο
```
NEW:
```
(μαύρο ορθογώνιο) - το «σύμβολο του Halmos», που ο Paul Halmos εισήγαγε το 1950
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Tombstone_(typography) : «after the mathematician Paul Halmos, who first used it in a mathematical context in 1950». The ranking «most common» has no source.

OLD:
```
(κενό τετράγωνο) - εναλλακτική επιλογή
```
NEW:
```
(κενό τετράγωνο) - το προκαθορισμένο σύμβολο στο περιβάλλον αποδείξεων του LaTeX (AMS)
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Q.E.D. : «In the AMS Theorem Environment for LaTeX, the hollow square is the default end-of-proof symbol».

OLD:
```
(γεμάτο τετράγωνο) - λιγότερο συχνό
```
NEW:
```
(γεμάτο τετράγωνο) - παραλλαγή του πρώτου
```
Evidence: Same.

OLD:
```
κατασκευές όπου το στόχος
```
NEW:
```
κατασκευές όπου ο στόχος
```
Evidence: Grammar.

OLD:
```
χρησιμοποιείται όταν το στόχος
```
NEW:
```
χρησιμοποιείται όταν ο στόχος
```
Evidence: Grammar.

OLD:
```
Χρησιμοποιείται για να τονιστεί η ολοκλήρωση ενός λογικού επιχειρήματος
```
NEW:
```
Ο Σπινόζα το χρησιμοποιεί στην <em>Ηθική</em> του (1677), που είναι γραμμένη με αξιώματα, προτάσεις και αποδείξεις
```
Evidence: Concrete and sourced: https://en.wikipedia.org/w/index.php?action=raw&title=Q.E.D. : «Perhaps the most famous use of Q.E.D. in a philosophical argument is found in the Ethics of Baruch Spinoza, published posthumously in 1677».

OLD:
```
<li class="whitespace-normal break-words" style="text-align: justify;"><strong>Νομικά κείμενα:</strong> Για να δηλωθεί η επιβεβαίωση μιας νομικής θέσης</li>
```
NEW:
```

```
Evidence: No source for a use in legal documents.

## 43 — what is a proof
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjCjFXxn-QEdNILbzvyh4RdnE6uljgKop4OgmS23BklKhnvYaVJIC42N0BJNkd9fk22HOuGqU5D_buW8QckMMmPY2sIyRORIetxd625FiiER2F5N40XQ2gNlmUkqvfx0CzFeFozg0xfnvTyrJ3VEVd9PnMCdY-Vjm2vLGSKUGDEjaWtssGA11XBf1SIJWc/s1024/unnamed.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjCjFXxn-QEdNILbzvyh4RdnE6uljgKop4OgmS23BklKhnvYaVJIC42N0BJNkd9fk22HOuGqU5D_buW8QckMMmPY2sIyRORIetxd625FiiER2F5N40XQ2gNlmUkqvfx0CzFeFozg0xfnvTyrJ3VEVd9PnMCdY-Vjm2vLGSKUGDEjaWtssGA11XBf1SIJWc/s1600/unnamed.png" alt="Τι Πραγματικά Συνιστά Μια Αληθινή Μαθηματική Απόδειξη;"/></a></div>
```
NEW:
```

```
Evidence: AI-made picture: garbled formulas, «EUCLLID», ghost portraits of invented «mathematicians». Removed.

OLD:
```
γράφει στο έργο του (<em>1999, σελ. 15-16</em>):
```
NEW:
```
γράφει στο βιβλίο του για τον Ramanujan (<em>έκδοση 1999, σελ. 15-16</em>):
```
Evidence: https://mathworld.wolfram.com/Proof.html , references: «Hardy, G. H. Ramanujan: Twelve Lectures on Subjects Suggested by His Life and Work, 3rd ed. New York: Chelsea, 1999». Hardy died in 1947.

OLD:
```
και αρκετοί αρκετά αξιοσέβαστοι μαθηματικοί
```
NEW:
```
και αρκετοί αξιοσέβαστοι μαθηματικοί
```
Evidence: Repeated word; original «a good many quite respectable mathematicians».

OLD:
```
του οποίου η πρώτη αποδεκτή απόδειξη βασίστηκε σε υπολογιστή και εξαντλητικό έλεγχο χιλιάδων περιπτώσεων
```
NEW:
```
του οποίου η πρώτη αποδεκτή απόδειξη (Appel και Haken, 1976) βασίστηκε σε εξαντλητικό έλεγχο με υπολογιστή 1.834 περιπτώσεων
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Four_color_theorem : «Their proof reduced the infinitude of possible maps to 1,834 reducible configurations (later reduced to 1,482)».

OLD:
```
έχουν αναπτυχθεί πολλά συστήματα για την αυτοματοποιημένη απόδειξη θεωρημάτων. Ένα παράδειγμα είναι το σύστημα <strong>TH<span style="text-transform: lowercase;">εorem</span> for all</strong>, το οποίο επιχειρεί να παρέχει μηχανική υποστήριξη για την κατασκευή αποδείξεων.
```
NEW:
```
έχουν αναπτυχθεί πολλά συστήματα που βοηθούν να γραφτεί και να ελεγχθεί μια απόδειξη. Ένα παράδειγμα είναι το <strong>Theorema</strong>, που ξεκίνησε ο Bruno Buchberger στο Λιντς γύρω στο 1995. Πιο γνωστά είναι τα Coq και Lean: με το Coq ο Georges Gonthier έλεγξε πλήρως το θεώρημα των τεσσάρων χρωμάτων.
```
Evidence: The name was garbled («THεorem for all»). RISC Linz (WebSearch excerpts, https://www.risc.jku.at/research/theorema/software): «conceived and initiated around 1995 by Bruno Buchberger». MathWorld, Proof: «Gonthier (2008) described a later formal proof of the four-color theorem checked by Coq».

OLD:
```
Ο μαθηματικός <strong>David Chalmers</strong> διατηρεί <a href="https://philpapers.org/rec/CHAATO-2">μια σελίδα με παραδείγματα που σατιρίζουν ή παρωδούν τις μαθηματικές αποδείξεις</a>, αναδεικνύοντας τον δημιουργικό χαρακτήρα και την ανθρώπινη διάσταση της μαθηματικής σκέψης.
```
NEW:
```
Ο φιλόσοφος <strong>David Chalmers</strong> διατηρεί <a href="https://consc.net/philosophical-humor/">σελίδα με φιλοσοφικό χιούμορ</a>, όπου υπάρχουν και παρωδίες αποδείξεων.
```
Evidence: Chalmers is a philosopher and the link led to another page (philpapers.org/rec/CHAATO-2). MathWorld, Proof: «A page of proof-related humor is maintained by Chalmers … Chalmers, D. “Philosophical Humor.” https://consc.net/philosophical-humor/» (opens, 200).

## 44 — counterexample
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9c2PuGL0-ZkNbKJzl1ctT7OvZfGMxh5Av1kKJjeW8uvhYOzE5SDRa6JphVCsjGLmr9QW3suhatYT9IgjjoHSDPkCM-W3WBCkmbYSe_Fl1J6g72_uhajXspWUisfDtUHBCozLUKs2gtWC1K00i5WMZCBXRp7XKG8OnGTD3YxugooQ1bww9U36uCf-GIH4/s1024/unnamed.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9c2PuGL0-ZkNbKJzl1ctT7OvZfGMxh5Av1kKJjeW8uvhYOzE5SDRa6JphVCsjGLmr9QW3suhatYT9IgjjoHSDPkCM-W3WBCkmbYSe_Fl1J6g72_uhajXspWUisfDtUHBCozLUKs2gtWC1K00i5WMZCBXRp7XKG8OnGTD3YxugooQ1bww9U36uCf-GIH4/s1600/unnamed.png" alt="Ο Κόσμος του Αντιπαραδείγματος: Όταν η Αλήθεια Κρύβεται στην Ψευδαίσθηση"/></a></div>
```
NEW:
```
<div style="margin: 18px auto; max-width: 420px; text-align: center;"><svg aria-label="Οι αριθμοί 0 ως 40 σε κουτάκια: πράσινα όσα δίνουν πρώτο αριθμό στον τύπο n² + n + 41, κόκκινο το 40." role="img" style="display: block; height: auto; width: 100%;" viewBox="0 0 360 206" xmlns="http://www.w3.org/2000/svg"><g font-family="Arial,sans-serif" font-size="15" text-anchor="middle"><rect fill="#cfe3d4" height="34" rx="5" width="34" x="12" y="14"></rect><text fill="#263238" x="29" y="36">0</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="50" y="14"></rect><text fill="#263238" x="67" y="36">1</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="88" y="14"></rect><text fill="#263238" x="105" y="36">2</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="126" y="14"></rect><text fill="#263238" x="143" y="36">3</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="164" y="14"></rect><text fill="#263238" x="181" y="36">4</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="202" y="14"></rect><text fill="#263238" x="219" y="36">5</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="240" y="14"></rect><text fill="#263238" x="257" y="36">6</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="278" y="14"></rect><text fill="#263238" x="295" y="36">7</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="316" y="14"></rect><text fill="#263238" x="333" y="36">8</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="12" y="52"></rect><text fill="#263238" x="29" y="74">9</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="50" y="52"></rect><text fill="#263238" x="67" y="74">10</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="88" y="52"></rect><text fill="#263238" x="105" y="74">11</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="126" y="52"></rect><text fill="#263238" x="143" y="74">12</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="164" y="52"></rect><text fill="#263238" x="181" y="74">13</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="202" y="52"></rect><text fill="#263238" x="219" y="74">14</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="240" y="52"></rect><text fill="#263238" x="257" y="74">15</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="278" y="52"></rect><text fill="#263238" x="295" y="74">16</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="316" y="52"></rect><text fill="#263238" x="333" y="74">17</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="12" y="90"></rect><text fill="#263238" x="29" y="112">18</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="50" y="90"></rect><text fill="#263238" x="67" y="112">19</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="88" y="90"></rect><text fill="#263238" x="105" y="112">20</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="126" y="90"></rect><text fill="#263238" x="143" y="112">21</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="164" y="90"></rect><text fill="#263238" x="181" y="112">22</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="202" y="90"></rect><text fill="#263238" x="219" y="112">23</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="240" y="90"></rect><text fill="#263238" x="257" y="112">24</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="278" y="90"></rect><text fill="#263238" x="295" y="112">25</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="316" y="90"></rect><text fill="#263238" x="333" y="112">26</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="12" y="128"></rect><text fill="#263238" x="29" y="150">27</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="50" y="128"></rect><text fill="#263238" x="67" y="150">28</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="88" y="128"></rect><text fill="#263238" x="105" y="150">29</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="126" y="128"></rect><text fill="#263238" x="143" y="150">30</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="164" y="128"></rect><text fill="#263238" x="181" y="150">31</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="202" y="128"></rect><text fill="#263238" x="219" y="150">32</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="240" y="128"></rect><text fill="#263238" x="257" y="150">33</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="278" y="128"></rect><text fill="#263238" x="295" y="150">34</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="316" y="128"></rect><text fill="#263238" x="333" y="150">35</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="12" y="166"></rect><text fill="#263238" x="29" y="188">36</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="50" y="166"></rect><text fill="#263238" x="67" y="188">37</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="88" y="166"></rect><text fill="#263238" x="105" y="188">38</text><rect fill="#cfe3d4" height="34" rx="5" width="34" x="126" y="166"></rect><text fill="#263238" x="143" y="188">39</text><rect fill="#c62828" height="34" rx="5" width="34" x="164" y="166"></rect><text fill="#ffffff" x="181" y="188">40</text></g></svg></div><p style="font-size: 15px; text-align: center;">Ο τύπος n² + n + 41 δίνει πρώτο αριθμό για n = 0, 1, …, 39 (πράσινα), αλλά όχι για n = 40.</p>
```
Evidence: AI-made picture: scroll and air full of garbled formulas, a chessboard with ten queens. Replaced by an exact figure for the example added below (sympy: n² + n + 41 is prime for n = 0…39, the only failure up to 40 is n = 40).

OLD:
```
>ψευδότητά</strong>
```
NEW:
```
>αναλήθειά</strong>
```
Evidence: The word «ψευδότητα» is not in use.

OLD:
```
ώστε η πρόταση να θεωρηθεί
```
NEW:
```
ώστε η πρόταση να είναι
```
Evidence: Precision.

OLD:
```
Το αντιπαράδειγμα δεν είναι απλώς ένα αντίθετο παράδειγμα· είναι ένα εργαλείο <strong data-end="1590" data-start="1577">διάγνωσης</strong> και <strong data-end="1609" data-start="1595">καθαρισμού</strong> του μαθηματικού λόγου.</p>
```
NEW:
```
Ένα κλασικό παράδειγμα είναι ο τύπος του Euler \(n^2+n+41\). Για \(n=0,1,2,\ldots,39\) δίνει πάντα πρώτο αριθμό. Θα πίστευε κανείς ότι αυτό ισχύει για κάθε \(n\). Για \(n=40\) όμως</p>
<div style="text-align: center;">\[40^2+40+41=1681=41\cdot 41,\]</div>
<p style="text-align: justify;">και ο ισχυρισμός καταρρίπτεται, παρά τις 40 επιβεβαιώσεις. Ακόμη πιο εντυπωσιακό: ο Euler υπέθεσε ότι καμία πέμπτη δύναμη δεν είναι άθροισμα τεσσάρων θετικών πέμπτων δυνάμεων, και το 1966 βρέθηκε <a href="https://www.eisatopon.gr/2026/09/euler_0748148613.html">το αντιπαράδειγμα</a></p>
<div style="text-align: center;">\[27^5+84^5+110^5+133^5=144^5.\]</div>
```
Evidence: The article on counterexamples contained no counterexample. ar4B_calc.py: 40² + 40 + 41 = 1681 = 41², all values for n = 0…39 prime; 27⁵ + 84⁵ + 110⁵ + 133⁵ = 144⁵ True. Lander and Parkin 1966: own post 8575090234688869587.

OLD:
```
Απροσδιόριστοι Ισχυρισμοί (Εικασίες)
```
NEW:
```
Ανοιχτοί Ισχυρισμοί (Εικασίες)
```
Evidence: A conjecture is open, not «indeterminate».

OLD:
```
Παραδείγματα:</div>
```
NEW:
```
Τέτοια ήταν, ή είναι ακόμη:</div>
```
Evidence: One of the two examples is a theorem today.

OLD:
```
(μέχρι το 1994)
```
NEW:
```
(μέχρι την απόδειξη του Andrew Wiles, το 1994)
```
Evidence: Wiles, September 1994, published 1995, https://mathworld.wolfram.com/FermatsLastTheorem.html

OLD:
```
, που παραμένει ακόμη άλυτη.
```
NEW:
```
, που παραμένει ανοιχτή (Δεκέμβριος 2026).
```
Evidence: https://mathworld.wolfram.com/GoldbachConjecture.html read on 29 Dec 2026: still a conjecture.

OLD:
```
έναν ολόκληρο οικοδομικό ισχυρισμό
```
NEW:
```
έναν ολόκληρο γενικό ισχυρισμό
```
Evidence: Wrong word.

## 45 — generalisation
OLD:
```
alt="Από τις Πράξεις στη Σκέψη: Η Πρόκληση της Μαθηματικής Γενίκευσης"
```
NEW:
```
alt="Μαθητής μπροστά σε πίνακα με πράξεις κοιτάζει μια σκάλα από αριθμούς και στερεά"
```
Evidence: Alt describes the picture.

OLD:
```
το άθροισμα των πρώτων&nbsp;</em></div><em data-end="2848" data-start="2761"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi></mrow><annotation encoding="application/x-tex">n</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><div style="text-align: justify;"><em data-end="2848" data-start="2761"><span class="katex"><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord mathnormal">n</span></span></span></span> άρτιων αριθμών;</em></div></span></span></em><p></p>
```
NEW:
```
το άθροισμα των πρώτων n άρτιων αριθμών;</em></div><p></p>
<details style="margin: 14px 0;"><summary>Απάντηση</summary><p>Βγάζουμε κοινό παράγοντα το 2 και χρησιμοποιούμε το άθροισμα των πρώτων n φυσικών αριθμών:</p><div style="text-align: center;">\[2+4+\cdots+2n=2\cdot\frac{n(n+1)}{2}=n(n+1).\]</div><p>Για n = 5 βρίσκουμε 5 · 6 = 30, όπως πριν. Για n = 50 το άθροισμα είναι 50 · 51 = 2550.</p></details>
```
Evidence: The letter n was printed twice (leftover KaTeX copy, visible in the theme) and the two questions had no answer. ar4B_calc.py: sum of the first 50 even numbers 2550, of the first 5: 30.

## 46 — Luzin affair
OLD:
```
alt="Υπόθεση Λούζιν: Μια Σκοτεινή Σελίδα στην Ιστορία των Μαθηματικών στη Σοβιετική Εποχή"
```
NEW:
```
alt="Ρωσικό γραμματόσημο του 2000 για τη μαθηματική σχολή της Μόσχας, με το πορτρέτο του Ν. Λούζιν"
```
Evidence: Alt describes the stamp.

OLD:
```
alt="⚖️ Η «Υπόθεση Λούζιν» του 1936"
```
NEW:
```
alt="Φωτογραφία του Νικολάι Λούζιν (1883–1950) και ο τάφος του"
```
Evidence: Alt describes the picture.

OLD:
```
Πίστευε στη βαθιά μαθηματική ενόραση, συχνά αδιαφορώντας για τον φορμαλισμό και τις «ορθόδοξες» αποδείξεις.
```
NEW:
```
Είχε εξαιρετική διαίσθηση: συχνά μάντευε αποτελέσματα που αποδείχθηκαν πολλά χρόνια αργότερα.
```
Evidence: No source for indifference to proofs. Keldysh and Novikov, in https://mathshistory.st-andrews.ac.uk/Biographies/Luzin/ : «Thanks to his exceptional intuition … Luzin frequently predicted mathematical facts whose proof turned out to be possible only after many years».

OLD:
```
ήταν και <strong data-end="1327" data-start="1312">γενεαλογική</strong>:
```
NEW:
```
ήταν και <strong>σύγκρουση γενεών</strong>:
```
Evidence: Wrong word. Kutateladze, https://arxiv.org/pdf/math/0702632 : «there clearly was a conflict of generations».

OLD:
```
Το καλοκαίρι του 1936, η εφημερίδα <strong data-end="1610" data-start="1600"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Pravda+newspaper&amp;bbid=7136655045781905113&amp;bpid=8545604916358375741" target="_blank">Pravda</a></strong> δημοσίευσε
```
NEW:
```
Τον Ιούλιο του 1936 η εφημερίδα <strong>Pravda</strong> δημοσίευσε
```
Evidence: See next; the google.com link goes too.

OLD:
```
ένα εκτενές άρθρο που κατηγορούσε τον Λούζιν για «αντισοβιετική στάση», «ανήθικη επιστημονική συμπεριφορά» και «υποταγή σε ξένες δυνάμεις».
```
NEW:
```
σειρά ανώνυμων άρθρων, που αποδίδονται στον κομματικό ιδεολόγο Ερνστ Κόλμαν. Κατηγορούσαν τον Λούζιν ότι επαινούσε αδύναμες εργασίες, ότι δημοσίευε τα σπουδαία αποτελέσματά του στο εξωτερικό, ότι παρουσίαζε ως δικά του αποτελέσματα μαθητών του και ότι ήταν «εχθρός με σοβιετική μάσκα».
```
Evidence: https://mathshistory.st-andrews.ac.uk/Extras/Luzin.html : articles of 2 and 3 July; «accused Luzin of (i) praising weak work, (ii) publishing his best papers in the West … (iii) claiming his pupils’ results as his own (in particular, those of Suslin and Novikov) … “an enemy in a Soviet mask”»; «almost certainly by Kolman». The three quotations in the text were not found in any source.

OLD:
```
Ανάμεσα στα μέλη της βρίσκονταν και πρώην μαθητές του Λούζιν, όπως ο <strong data-end="2052" data-start="2037">Κολμογκόρωφ</strong> και ο <strong data-end="2073" data-start="2059">Αλεξάντροφ</strong>, που δεν υπερασπίστηκαν ενεργά τον δάσκαλό τους. Οι λόγοι αυτής της σιωπής παραμένουν αμφιλεγόμενοι: φόβος, πολιτικός ρεαλισμός ή πραγματική απογοήτευση απέναντι στον μέντορα;
```
NEW:
```
Στις συνεδριάσεις της πρώην μαθητές του, όπως ο <strong>Αλεξάντροφ</strong>, ο <strong>Χίντσιν</strong> και ο <strong>Κολμογκόρωφ</strong>, δεν τον υπερασπίστηκαν· τον κατηγόρησαν για λογοκλοπή και άδικες κρίσεις. Τον υπερασπίστηκε ο Σεργκέι Μπερνστάιν. Πόσο βάρυναν ο φόβος, η πίεση και οι παλιές προσωπικές διαφορές συζητείται ακόμη.
```
Evidence: https://en.wikipedia.org/w/index.php?action=raw&title=Nikolai_Luzin : «At the hearing, Alexandrov, Lyusternik, Khinchin, Kolmogorov and some other students of Luzin accused him of plagiarism from Pyotr Novikov and Mikhail Suslin and various forms of misconduct»; MacTutor Extras: «attacked by S. L. Sobolev, Shnirelman and Khinchin and defended by S. N. Bernstein». Not a silence, as the text said.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;"><span style="text-align: left;">Ο Λούζιν διασύρθηκε δημόσια, αλλά τελικά δεν φυλακίστηκε — πιθανώς χάρη στην προσωπική παρέμβαση του ακαδημαϊκού </span><strong data-end="2383" data-start="2364" style="text-align: left;">Σεργκέι Βαβίλωφ</strong><span style="text-align: left;">. Ωστόσο, η φήμη και η ψυχολογική του υγεία δεν ανέκαμψαν ποτέ.</span></div>
```
NEW:
```
<div>Ο φυσικός <strong>Πιοτρ Καπίτσα</strong> έστειλε στις 6 Ιουλίου επιστολή διαμαρτυρίας στον Μολότοφ. Στα μέσα Ιουλίου ο τόνος της επιτροπής άλλαξε ξαφνικά, πιθανώς ύστερα από υπόδειξη του Στάλιν, και η υπόθεση έκλεισε με μια προειδοποίηση. Ο Λούζιν δεν συνελήφθη και παρέμεινε ακαδημαϊκός, αλλά έχασε τις θέσεις του. Η Ρωσική Ακαδημία Επιστημών ανακάλεσε την απόφαση μόλις το 2012.</div>
```
Evidence: No source for an intervention of Sergei Vavilov or for Luzin’s «psychological health». MacTutor Extras: «The objections … (13 July) the tone of the meeting had completely changed. It appears that Krzhizhanovskii had had a word with Stalin … he had been given a warning … Luzin himself lost his university post … but remained an Academician»; arXiv math/0702632: «The objections of Kapitsa were expressed on July 6 in his letter to V. M. Molotov»; Wikipedia: «The decision was finally reversed on January 17, 2012».

OLD:
```
<h3 data-end="3128" data-start="3088">🧩 Οι φήμες και η ανθρώπινη διάσταση</h3><p data-end="3505" data-start="3130">Σε μεταγενέστερα χρόνια, εμφανίστηκαν εικασίες για την προσωπική ζωή ορισμένων από τους πρωταγωνιστές — ειδικά για τη μακρόχρονη συμβίωση του <strong data-end="3303" data-start="3288">Κολμογκόρωφ</strong> με τον <strong data-end="3331" data-start="3311">Πάβελ Αλεξάντροφ</strong>.<br /></p><hr data-end="3510" data-start="3507" />
```
NEW:
```

```
Evidence: Section with nothing but rumours about the private life of two mathematicians. Removed (rule e: gossip).

## 47 — Greece and Russia
OLD:
```
alt="Συμβολική σύνθεση για τις σχέσεις Ελλάδας και Ρωσίας, με τις σημαίες των δύο χωρών και γεωπολιτικά στοιχεία"
```
NEW:
```
alt="Συμβολική ζωγραφιά: μορφή με ρωσικό εκκλησιαστικό κάλυμμα κινεί ένα λευκό πιόνι σε σκακιέρα που είναι χάρτης"
```
Evidence: No flags in the picture; alt describes what is seen.

OLD:
```
όποιες κι αν ήταν οι προθέσεις του Κρεμλίνου.
```
NEW:
```
όποιες κι αν ήταν οι προθέσεις του Κρεμλίνου. Τον Δεκέμβριο του 2026 η Άγκυρα ανακοίνωσε ότι άρχισε να μεταβιβάζει τα συστήματα, ώστε να αρθούν οι αμερικανικές κυρώσεις και να προχωρήσει η αγορά των F-35.
```
Evidence: Time-dependent fact. Al Jazeera, 24 Dec 2026, https://aljazeera.com/news/2026/12/24/turkiye-begins-transfer-of-russian-s-400-missile-systems : «Turkiye has started transferring ownership of its Russian S-400 defence systems, the country’s Defence Ministry has said, as it seeks to remove a key obstacle to a planned purchase of F-35 fighter jets».

OLD:
```
<b>Πεδία συνεργασίας</b>S-400, πυρηνικός
```
NEW:
```
<b>Πεδία συνεργασίας</b>S-400 (ως το 2026), πυρηνικός
```
Evidence: Same source.

OLD:
```
η Μόσχα ανακοίνωσε παροχή προξενικών υπηρεσιών
```
NEW:
```
η Μόσχα παρέχει από το 2023 προξενικές υπηρεσίες
```
Evidence: https://cyprus-mail.com/2023/09/11/russian-consular-services-in-north-long-overdue (services running since August–September 2023) and https://cyprus-mail.com/2025/02/09/17000-russians-apply-for-consular-service-at-north-office

## 48 — Soviet Russia and the Asia Minor war
OLD:
```
width="640" alt="Η Σοβιετική Ρωσία και η Μικρασιατική Καταστροφή - Μια Εχθρική Παρέμβαση Καθοριστικής Σημασίας"
```
NEW:
```
width="640" alt="Σύνθεση: χάρτης της Ελλάδας και της Μικράς Ασίας δίπλα σε σφυροδρέπανο"
```
Evidence: Alt describes the picture.

OLD:
```
alt="Το Σύμφωνο Μόσχας (16 Μαρτίου 1921)"
```
NEW:
```
alt="Συμβολική εικόνα: δύο σιλουέτες ανταλλάσσουν χειραψία μπροστά σε χάρτη"
```
Evidence: It is a generated picture, not a photo of the signing.

OLD:
```
alt="Η Ρωσική Υπογραφή στη Μικρασιατική Τραγωδία"
```
NEW:
```
alt="Συμβολικό σχέδιο: παραθαλάσσια πόλη στις φλόγες, με σκιές στρατιωτών μέσα στον καπνό"
```
Evidence: Generated drawing; alt describes it.

OLD:
```
Ήταν η πρώτη μεγάλη διεθνής αναγνώριση 
    του Μουσταφά Κεμάλ
```
NEW:
```
Ήταν η πρώτη συμφωνία των Τούρκων εθνικιστών με μεγάλη δύναμη
```
Evidence: Zürcher, Turkey: A Modern History, ch. 9 (https://psi203.cankaya.edu.tr/uploads/files/Zurcher,%20Turkey-A%20Mod%20Hist%20Ch%209.pdf): «a treaty of friendship (16 March 1921), the first diplomatic treaty concluded by the nationalists». (The peace of Alexandropol with Armenia, 2 December 1920, came earlier, hence «with a great power».)

OLD:
```
προσφέροντάς του ισχυρή διπλωματική νομιμοποίηση
```
NEW:
```
προσφέροντας στον Μουσταφά Κεμάλ ισχυρή διπλωματική νομιμοποίηση
```
Evidence: Syntax of the edit above.

OLD:
```
Σύμφωνα με 
    τουρκικές, ρωσικές και δυτικές πηγές (<a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Salahi+Sonyel&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">Salahi Sonyel</a>, <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Stanford+Shaw+historian&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">Stanford Shaw</a>, Bilal Şimşir κ.ά.), 
    η βοήθεια αυτή περιλάμβανε περίπου:
```
NEW:
```
Σύμφωνα με τα <em>Έγγραφα Εξωτερικής Πολιτικής της ΕΣΣΔ</em> (τόμος του 1959), η βοήθεια αυτή περιλάμβανε:
```
Evidence: Source of the numbers: Russian International Affairs Council, https://russiancouncil.ru/en/analytics-and-comments/comments/legacy-of-friendly-neutrality-goals-of-soviet-policy : «Over the period 1920‒1922, Turkey received 39,000 rifles, 327 machine guns, 63,000,000 cartridges, 54 pieces of ordnance, 147,000 shells … [Documents of Foreign Policy of the USSR…1959: 675]».

OLD:
```
<strong>60.000 τουφέκια</strong>
```
NEW:
```
<strong>39.000 τουφέκια</strong>
```
Evidence: Same source; the same number at https://www.rbth.com/history/333503-how-bolsheviks-helped-shape-turkey

OLD:
```
πάνω από <strong>130 εκατομμύρια φυσίγγια</strong>
```
NEW:
```
<strong>63 εκατομμύρια φυσίγγια</strong> και <strong>147.000 βλήματα</strong>
```
Evidence: Same source.

OLD:
```
<strong>63 εκατομμύρια ρούβλια</strong> σε χρυσό και νόμισμα
```
NEW:
```
<strong>χρυσό και χρήματα</strong>, για τα οποία οι πηγές δίνουν πολύ διαφορετικά ποσά
```
Evidence: 63 million is the number of cartridges, not of roubles. Money: 200.6 kg of gold and 10.7 million lira (en.wikipedia Soviet Union–Turkey relations), «almost 80 million lire» (rbth.com), 10 million gold roubles in other accounts: no agreement.

OLD:
```
ποικίλο στρατιωτικό υλικό, στολές, δέρματα και εξοπλισμό.
```
NEW:
```
ποικίλο άλλο στρατιωτικό υλικό.
```
Evidence: «Uniforms, leather» not in the sources.

OLD:
```
Ένα σημαντικό μέρος αυτής της βοήθειας παραδόθηκε πριν και κατά τη διάρκεια 
    της <strong>Μάχης του Σαγγάριου</strong> (Αύγουστος–Σεπτέμβριος 1921) και 
    αξιοποιήθηκε στην οργάνωση της <strong>Μεγάλης Επίθεσης</strong> του 1922.<p></p>
```
NEW:
```
Για το πότε έφτασε η βοήθεια οι ιστορικοί διαφωνούν. Ο Ρώσος ιστορικός A. V. Shubin, με βάση το στρατιωτικό αρχείο της Μόσχας, γράφει ότι τα σοβιετικά όπλα έπαιξαν ιδιαίτερο ρόλο στη <strong>Μάχη του Σαγγάριου</strong> (Αύγουστος–Σεπτέμβριος 1921). Ο Erik Zürcher γράφει ότι το χρυσάφι και τα όπλα άρχισαν να φτάνουν σε ποσότητες μόνο μετά τη νίκη στον Σαγγάριο, και τότε έπαιξαν κρίσιμο ρόλο στον επανεξοπλισμό πριν από τη <strong>Μεγάλη Επίθεση</strong> του 1922. Στο τέλος του πολέμου έφταναν και γαλλικά όπλα.<p></p>
```
Evidence: Shubin, https://journals.rcsi.science/0130-3864/article/view/267553 : «they were particularly instrumental in its victory at Sakarya. As the Greco-Turkish War drew to a close, the Soviet contribution to the conflict diminished as French weapons began to arrive». Zürcher ch. 9: «It was really only after the nationalist victory on the Sakarya (September 1921) that they started to flow in, but then they played a crucial role in rearming the nationalist forces.»

OLD:
```
Οι ιστορικοί <strong>Salahi Sonyel, Stanford Shaw, <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Erik+Z%C3%BCrcher+historian&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">Erik Zürcher</a></strong> και άλλοι 
    συμφωνούν ότι χωρίς αυτή τη βοήθεια ο Κεμάλ θα αντιμετώπιζε 
    <strong>πολύ σοβαρά προβλήματα</strong> στο να κρατήσει το μέτωπο το 1921 και να 
    εξαπολύσει την αντεπίθεση του 1922.
```
NEW:
```
Ο ιστορικός <strong>Erik Zürcher</strong> χαρακτηρίζει τη σοβιετική υποστήριξη <strong>«απολύτως ζωτική»</strong> για το εθνικιστικό κίνημα της Άγκυρας.
```
Evidence: Zürcher ch. 9: «Soviet support was absolutely vital for the nationalist movement». An agreement of Sonyel, Shaw and Zürcher on the wording of the text was not found.

OLD:
```
<li><strong>σταθεροποίησε</strong> το τουρκικό μέτωπο στον Σαγγάριο,</li>
    <li><strong>απέτρεψε</strong> ενδεχόμενη κατάρρευση σε μια κρίσιμη στιγμή,</li>
    <li><strong>έκανε εφικτή</strong> την οργάνωση και εκτέλεση της Μεγάλης Επίθεσης.</li>
```
NEW:
```
<li><strong>ενίσχυσε</strong> τον κεμαλικό στρατό με όπλα και χρήματα,</li>
    <li><strong>ασφάλισε</strong> τα ανατολικά σύνορα, ώστε στρατεύματα να μεταφερθούν στο δυτικό μέτωπο,</li>
    <li><strong>βοήθησε</strong> τον επανεξοπλισμό πριν από τη Μεγάλη Επίθεση.</li>
```
Evidence: Zürcher ch. 9: «The peace agreement with Armenia and the treaty with Soviet Russia also enabled the nationalists to transfer troops from the eastern to the western front»; «crucial role in rearming».

OLD:
```
υπήρξε <strong>παράγοντας αποφασιστικής σημασίας</strong> 
    για την τελική τουρκική νίκη. Έγειρε την πλάστιγγα υπέρ του Κεμάλ ακριβώς τη στιγμή 
    που οι τουρκικές δυνάμεις βρίσκονταν στα όρια τους.
```
NEW:
```
υπήρξε <strong>σημαντικός παράγοντας</strong> για την τελική τουρκική νίκη.
```
Evidence: «Tilted the balance exactly when the Turkish forces were at their limits» is disputed by the dates above.

OLD:
```
Η Σοβιετική Ρωσία αναγνώρισε πρώτη την κεμαλική ηγεσία.
```
NEW:
```
Η Σοβιετική Ρωσία ήταν η πρώτη μεγάλη δύναμη που αναγνώρισε την κεμαλική ηγεσία.
```
Evidence: Zürcher as above; Turkey’s foreign ministry calls Afghanistan (1 March 1921) «the second country recognizing» Ankara, https://mfa.gov.tr/turkiye_afghanistan-bilateral-political-relations.en.mfa , others the first.

OLD:
```
Συνέβαλε καθοριστικά στη σταθεροποίηση του τουρκικού μετώπου.
```
NEW:
```
Συνέβαλε στην ενίσχυση του τουρκικού μετώπου.
```
Evidence: Softened, as above.

OLD:
```
Δημιούργησε τις προϋποθέσεις για την τελική ήττα του ελληνικού στρατού.
```
NEW:
```
Βοήθησε να δημιουργηθούν οι προϋποθέσεις για την ήττα του ελληνικού στρατού.
```
Evidence: Same as the English version («helped create»).

OLD:
```
<li>Salahi Sonyel, <em>Turkish War of Independence</em>.</li>
    <li>Stanford Shaw, <em>History of the Ottoman Empire and Modern Turkey</em>.</li>
    <li>Erik Zürcher, <em>Turkey: A Modern History</em>.</li>
    <li>Bilal Şimşir, αρχειακές εργασίες για τη σοβιετική βοήθεια 1920–22.</li>
    <li>Russian State Military Archive (РГВА) – έγγραφα για αποστολές όπλων και χρυσού.</li>
```
NEW:
```
<li>Erik J. Zürcher, <em>Turkey: A Modern History</em>, κεφ. 9.</li>
    <li>A. V. Shubin, <a href="https://journals.rcsi.science/0130-3864/article/view/267553" rel="noopener" target="_blank">Σοβιετική στρατιωτική βοήθεια στην Τουρκία, 1920–1922</a> (στα ρωσικά, από το Ρωσικό Κρατικό Στρατιωτικό Αρχείο).</li>
    <li>Salahi R. Sonyel, <em>Turkish Diplomacy 1918–1923</em>, Sage, 1975.</li>
    <li>Stanford J. Shaw, <em>History of the Ottoman Empire and Modern Turkey</em>.</li>
```
Evidence: Sonyel’s book has another title: openlibrary.org search «Turkish diplomacy 1918-1923», 1975, Sage Publications; no book «Turkish War of Independence» by him. Shubin: page above. Şimşir «archival work on Soviet aid» not traceable.

OLD:
```
<li>Το βιβλίο του Michael Smith – “Ionian Vision” (1998) έχει ολόκληρο κεφάλαιο για τη σοβιετική βοήθεια.&nbsp;</li><li>Του Γιάννη Κολιόπουλου – “Η Μικρασιατική Εκστρατεία” (τόμος Γ΄).&nbsp;</li><li>Του Στάθη Ν. Καλύβα &amp; άλλων – “Η Μικρασιατική Καταστροφή” (εκδ. Αλεξάνδρεια).&nbsp;</li><li>Το αρχειακό έργο του Βλάση Αγτζίδη και του Ηλία Νικολακόπουλου.</li>
```
NEW:
```
<li>Michael Llewellyn Smith, <em>Ionian Vision: Greece in Asia Minor, 1919–1922</em> (1973, νέα έκδοση 1998).</li>
```
Evidence: Name completed (worldcat.org/oclc/39655340). The «whole chapter on Soviet aid» and the other titles (Koliopoulos «Η Μικρασιατική Εκστρατεία τ. Γ΄», Kalyvas «Η Μικρασιατική Καταστροφή, Αλεξάνδρεια», works of Agtzidis and Nikolakopoulos) were not found as cited: a list without titles or years.

OLD:
```
It was the first major international recognition of 
    <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Mustafa+Kemal&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">Mustafa Kemal</a></strong>, granting him strong
```
NEW:
```
It was the first agreement of the Turkish nationalists with a great power, granting Mustafa Kemal strong
```
Evidence: Same as in Greek.

OLD:
```
According to Turkish, Russian and Western sources 
    (Salahi Sonyel, Stanford Shaw, Bilal Şimşir, etc.), this aid included roughly:
```
NEW:
```
According to the <em>Documents of the Foreign Policy of the USSR</em> (volume of 1959), this aid included:
```
Evidence: Same as in Greek.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7db1qDNRmUdOk1zoI0TEGEXENG2KRwziNpFFpWw-wd2868Ezg6dr-n_BEumYO3pGgpGjYijppqGzP7e4XDyM6SJzdUVirxzkbKjbGTmha09ooLtZ0xGk9luxOfpDaD6vKIUlCr9nii3A2lJ7FJLjWjybj9R22HWoGmbFojoqjlFgdj9GmKGNw3IEI5wQ/s1024/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" style="margin-left: 1em; margin-right: 1em;"><img alt="Συμβολική απεικόνιση σοβιετικής στρατιωτικής βοήθειας προς τον κεμαλικό στρατό" border="0" data-original-height="660" data-original-width="1024" height="412" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7db1qDNRmUdOk1zoI0TEGEXENG2KRwziNpFFpWw-wd2868Ezg6dr-n_BEumYO3pGgpGjYijppqGzP7e4XDyM6SJzdUVirxzkbKjbGTmha09ooLtZ0xGk9luxOfpDaD6vKIUlCr9nii3A2lJ7FJLjWjybj9R22HWoGmbFojoqjlFgdj9GmKGNw3IEI5wQ/w640-h412/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" width="640" /></a></div>
```
NEW:
```

```
Evidence: AI-made picture: the crate carries garbled Cyrillic («ОРУПИПАСЬ») and the gold bars invented marks. Removed.

OLD:
```
<li><strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Soviet+aid+Turkey+60000+rifles&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">60,000 rifles</a></strong>
```
NEW:
```
<li><strong>39,000 rifles</strong>
```
Evidence: Same as in Greek.

OLD:
```
more than <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Soviet+aid+Turkey+130+million+rounds&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">130 million rounds</a></strong> of ammunition
```
NEW:
```
<strong>63 million cartridges</strong> and <strong>147,000 shells</strong>
```
Evidence: Same as in Greek.

OLD:
```
<strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Soviet+aid+Turkey+63+million+roubles&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">63 million roubles</a></strong> in gold and currency
```
NEW:
```
<strong>gold and money</strong>, for which the sources give very different amounts
```
Evidence: Same as in Greek.

OLD:
```
various military supplies, uniforms, leather and equipment.
```
NEW:
```
various other military supplies.
```
Evidence: Same as in Greek.

OLD:
```
A substantial part of this aid arrived before and during the 
    <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Battle+of+Sakarya&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">Battle of Sakarya</a></strong> (August–September 1921) and was 
    used in preparing the <strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Great+Offensive+1922+Turkey&amp;bbid=7136655045781905113&amp;bpid=8337423972300733013" target="_blank">Great Offensive</a></strong> of 1922.
```
NEW:
```
Historians disagree about when the aid arrived. The Russian historian A. V. Shubin, using the military archive in Moscow, writes that Soviet arms were particularly important in the <strong>Battle of Sakarya</strong> (August–September 1921). Erik Zürcher writes that gold and arms started to flow in only after the victory on the Sakarya, and then played a crucial role in rearming the nationalists before the <strong>Great Offensive</strong> of 1922. Towards the end of the war French arms were arriving as well.
```
Evidence: Same as in Greek.

OLD:
```
Historians such as <strong>Salahi Sonyel, Stanford Shaw, Erik Zürcher</strong> 
    and others agree that without this aid Kemal would have faced 
    <strong>very serious difficulties</strong> in holding the front in 1921 
    and launching the 1922 counteroffensive.
```
NEW:
```
The historian <strong>Erik Zürcher</strong> calls Soviet support <strong>“absolutely vital”</strong> for the nationalist movement of Ankara.
```
Evidence: Same as in Greek.

OLD:
```
<li><strong>stabilised</strong> the Turkish front at Sakarya,</li>
    <li><strong>prevented</strong> a possible collapse at a critical moment,</li>
    <li><strong>made it possible</strong> to organise and execute the Great Offensive.</li>
```
NEW:
```
<li><strong>strengthened</strong> the Kemalist army with arms and money,</li>
    <li><strong>secured</strong> the eastern borders, so that troops could move to the western front,</li>
    <li><strong>helped</strong> the rearmament before the Great Offensive.</li>
```
Evidence: Same as in Greek.

OLD:
```
Soviet aid was a 
    <strong>factor of decisive importance</strong> for the final Turkish victory. 
    It tilted the balance in favour of Kemal precisely when Turkish forces 
    were close to their limits.
```
NEW:
```
Soviet aid was an <strong>important factor</strong> in the final Turkish victory.
```
Evidence: Same as in Greek.

OLD:
```
Soviet Russia was the first to recognise the Kemalist leadership.
```
NEW:
```
Soviet Russia was the first great power to recognise the Kemalist leadership.
```
Evidence: Same as in Greek.

OLD:
```
It played a key role in stabilising the Turkish front.
```
NEW:
```
It helped to strengthen the Turkish front.
```
Evidence: Same as in Greek.

OLD:
```
<li>Salahi Sonyel, <em>Turkish War of Independence</em>.</li>
    <li>Stanford Shaw, <em>History of the Ottoman Empire and Modern Turkey</em>.</li>
    <li>Erik Zürcher, <em>Turkey: A Modern History</em>.</li>
    <li>Bilal Şimşir, archival work on Soviet aid 1920–22.</li>
    <li>Russian State Military Archive (РГВА) – documents on weapons and gold shipments.</li>
```
NEW:
```
<li>Erik J. Zürcher, <em>Turkey: A Modern History</em>, ch. 9.</li>
    <li>A. V. Shubin, <a href="https://journals.rcsi.science/0130-3864/article/view/267553" rel="noopener" target="_blank">Soviet military assistance to Turkey in 1920–1922</a> (in Russian, from the Russian State Military Archive).</li>
    <li>Salahi R. Sonyel, <em>Turkish Diplomacy 1918–1923</em>, Sage, 1975.</li>
    <li>Stanford J. Shaw, <em>History of the Ottoman Empire and Modern Turkey</em>.</li>
```
Evidence: Same as in Greek.

## DRAFT 37
The main claim, in title and text (both languages), is false today. It says that AI cannot solve open problems such as the Riemann hypothesis because of Gödel’s theorems. On 20 November 2026 Levent Alpöge released a Lean proof of the Riemann hypothesis made with Anthropic’s Claude (https://mathworld.wolfram.com/RiemannHypothesis.html). The box at the end of the post already contradicts the article. The reasoning is wrong too: Gödel’s theorems limit every axiomatic proof, also those of humans, and give no reason to think that RH or P vs NP is undecidable. Small edits cannot repair it; live post 9033668864485134590 covers the subject.

## DRAFT 39
Advertising post of 14 August 2025 with 35 counts by label («πάνω από 40.000 άρθρα», «6.640 άρθρα Γεωμετρίας»). The numbers no longer hold (31,967 live posts on 29 December 2026, categories reorganised), the claim «η μεγαλύτερη συλλογή στα ελληνικά» has no source, and hashtags stand at the end. Only noise for a reader of today.

## IMG 25: keep. Decorative AI picture (galaxy with tiny unreadable formulas); alt corrected.

## IMG 28: replaced by an exact SVG (edit). The old picture writes 1/2 twice and a stray 0 on the critical line.

## IMG 31: removed (edit). Invented portraits of Newton and Popper, meaningless formulas.

## IMG 32: first picture kept, decorative (chalk writing means nothing). Second picture (frontispiece of Leviathan, 1651) is genuine.

## IMG 42: replaced by a simple SVG (edit). Meaningless seal, judge’s hammer and tennis racket.

## IMG 43: removed (edit). «EUCLLID», garbled formulas, ghost portraits.

## IMG 44: replaced by an exact SVG with the numbers 0–40 (edit).

## IMG 45: keep, decorative.

## IMG 48: the picture of the arms crates is removed (edit), garbled Cyrillic letters. The other three generated pictures stay as symbolic drawings with honest alt texts; the last shows the watermark of an image generator.

## UNVERIFIED
- 40: quotations of John Conway and Irving Kaplansky (removed). Searched twice with key words in English.
- 32: quotation of John Polkinghorne (removed).
- 48: total amount of Soviet money; sources from 10.7 to 80 million lira. The text now says that they disagree.
- 31: the Medium article of Marco Gillies answers 403 to scripts; its content is taken from search excerpts and from Donald Gillies’s papers at UCL.

## NOTES
- 28 and 45: the theme does not hide the leftover KaTeX copy (.katex-html), so single letters appear twice («ss», «nn»). Other posts of summer 2025 with «class="katex-html"» may have the same fault.
- 28: with 27 deleted, links to it (if any) should go to 28.
- 34 and 27, 26 are deleted: no edits written. The live post 618773379425740727 gets one small edit in ar4_live_B.md.
- 38 and 48: language buttons tested on the live pages in Chromium: each shows its own text. 38 uses classes of the theme (.post-lang). The Greek and English bodies of 38 are rewritten in the same length; the claim is now attributed and its weak point explained.
- 47: opinion article. The opinion is untouched; history checked (1774, 1821, 1827, 1829, 1830, 1878, S-400, consular services), one time-dependent sentence added. The csis.org and ekathimerini.com links answer 403 to scripts (bot block).
- 48: opinion kept, numbers and the «historians agree» sentence corrected; Zürcher and Shubin disagree on the date of the deliveries, and both are quoted.
- 30: all numbers recomputed (36.77 %, 108.91, Pareto 1/100 and 1/10000, bar 9.18 %): correct.
- 41: the 5×5 grid shows 1, 3, 5, 7, 9 cells: correct.
- 36 is kept because its subject (content of mathematics) is not in the other Gödel posts; the edit gives it Gödel’s real argument.
- 40 is kept next to the posts on Euclid’s theorem: its subject is elegance.
- ar5#13 (life of Apéry) overlaps with live 8839501777012519364; it has its own angle (Resistance, politics), left to group ar5.
- 29, 47, 48: no mathematics; only facts were touched.

## TITLE 25: Γιατί λένε ότι το γινόμενο όλων των πρώτων αριθμών είναι 4π²;
## TITLE 26: Σταθερά του Apéry ζ(3): Γιατί είναι άρρητος αριθμός και πώς αποδείχθηκε το 1978
## TITLE 27: Υπόθεση Riemann: Τι λέει το πρόβλημα του ενός εκατομμυρίου δολαρίων
## TITLE 28: Υπόθεση Riemann με απλά λόγια: Τα μηδενικά της συνάρτησης ζήτα και η κρίσιμη ευθεία
## TITLE 29: Γιατί η αστρολογία δεν είναι επιστήμη: Το πείραμα του 1985 και το φαινόμενο Barnum
## TITLE 30: Θεωρία του Μαύρου Κύκνου του Taleb: Τα μαθηματικά των απρόβλεπτων γεγονότων
## TITLE 31: Μηχανική μάθηση και επαγωγή: Διαψεύδει η τεχνητή νοημοσύνη τον Popper;
## TITLE 32: Μαθηματικά και φυσικές επιστήμες: Σε τι διαφέρουν η απόδειξη και το πείραμα;
## TITLE 33: Τρίλημμα του Μυνχάουζεν: Μπορούμε να αποδείξουμε κάτι με απόλυτη βεβαιότητα;
## TITLE 34: Ο David Hilbert και ο επικήδειος που έγινε διάλεξη μαθηματικών: Ένα ανέκδοτο
## TITLE 35: Υπόθεση Church–Turing: Τι σημαίνει ότι κάτι είναι υπολογίσιμο;
## TITLE 36: Gödel: Έχουν περιεχόμενο τα μαθηματικά ή είναι μόνο κανόνες για σύμβολα;
## TITLE 37: Μπορεί η τεχνητή νοημοσύνη να λύσει άλυτα μαθηματικά προβλήματα;
## TITLE 38: Μήπως ζούμε σε προσομοίωση; Το επιχείρημα με το θεώρημα μη πληρότητας του Gödel
## TITLE 39: Το eisatopon σε αριθμούς τον Αύγουστο του 2025: Άρθρα ανά θέμα και τάξη
## TITLE 40: Τι είναι κομψή απόδειξη στα μαθηματικά; Το παράδειγμα του Ευκλείδη με τους πρώτους
## TITLE 41: Τι κάνει ένα θεώρημα όμορφο; Τα τρία κριτήρια του Hardy και η αντίρρηση του Rota
## TITLE 42: Τι σημαίνει Q.E.D. στο τέλος μιας απόδειξης; Από το «όπερ έδει δείξαι» στο ∎
## TITLE 43: Τι είναι μαθηματική απόδειξη; Hardy, τέσσερα χρώματα και αποδείξεις με υπολογιστή
## TITLE 44: Τι είναι αντιπαράδειγμα στα μαθηματικά; Ο τύπος n² + n + 41 και η εικασία του Euler
## TITLE 45: Από τις πράξεις στη γενίκευση: Ποιο είναι το άθροισμα των πρώτων n άρτιων αριθμών;
## TITLE 46: Υπόθεση Λούζιν (1936): Η δίωξη του μαθηματικού στη Σοβιετική Ένωση και οι μαθητές του
## TITLE 47: Ελλάδα και Ρωσία: Η ιστορία πίσω από τον μύθο της ορθόδοξης φιλίας
## TITLE 48: Σοβιετική Ρωσία και Μικρασιατική Καταστροφή: Η βοήθεια στον Κεμάλ, 1920–1922

## DESC
- 25: Τι σημαίνει ότι το κανονικοποιημένο γινόμενο όλων των πρώτων είναι 4π², από πού προκύπτει ο αριθμός και γιατί δεν είναι συνηθισμένη ισότητα.
- 26: Τι είναι η σταθερά του Apéry ζ(3) ≈ 1,2020569 και πώς ο Roger Apéry απέδειξε το 1978 ότι είναι άρρητος αριθμός.
- 27: Τι λέει η Υπόθεση Riemann για τις ρίζες της συνάρτησης ζήτα, γιατί αφορά τους πρώτους αριθμούς και ποιο έπαθλο έχει.
- 28: Εισαγωγή στη συνάρτηση ζήτα: τετριμμένα και μη τετριμμένα μηδενικά, η κρίσιμη ευθεία και η απόδειξη που ανακοινώθηκε το 2026.
- 29: Τι ξεχωρίζει την αστρολογία από την αστρονομία, τι έδειξε το πείραμα του Carlson και γιατί τα ωροσκόπια μοιάζουν να ταιριάζουν σε όλους.
- 30: Τα τρία γνωρίσματα ενός Μαύρου Κύκνου, η πιθανότητα 36,77% να μη φανεί κάτι σε 1.000 δοκιμές και οι κατανομές με βαριές ουρές.
- 31: Από τον Bacon και τον Hume ως τον Popper: τι αλλάζει στο πρόβλημα της επαγωγής η μηχανική μάθηση, κατά τους Marco και Donald Gillies.
- 32: Παραγωγή και επαγωγή, ο Hobbes και η γεωμετρία του Ευκλείδη: πώς συνεργάζονται τα μαθηματικά με τις φυσικές επιστήμες και πού διαφέρουν.
- 33: Κυκλική απόδειξη, άπειρη παλινδρόμηση ή δόγμα: οι τρεις δρόμοι κάθε θεμελίωσης και η ιστορία του βαρόνου στον βάλτο.
- 34: Το γνωστό ανέκδοτο για τον Hilbert, που σε κηδεία φοιτητή του άρχισε να εξηγεί ένα μαθηματικό πρόβλημα, σε ελληνικά και αγγλικά.
- 35: Πώς ο Church με τον λ-λογισμό και ο Turing με τη μηχανή του όρισαν το υπολογίσιμο, και τι αλλάζουν οι κβαντικοί υπολογιστές.
- 36: Πώς ο Gödel χρησιμοποίησε το δεύτερο θεώρημα μη πληρότητας απέναντι στην άποψη ότι τα μαθηματικά δεν έχουν περιεχόμενο.
- 37: Κείμενο γνώμης σε ελληνικά και αγγλικά, που υποστήριζε με τα θεωρήματα του Gödel ότι η τεχνητή νοημοσύνη δεν λύνει ανοιχτά προβλήματα.
- 38: Τι υποστηρίζει η εργασία των Faizal, Krauss, Shabir και Marino για την προσομοίωση του σύμπαντος και πού βρίσκεται το αδύναμο σημείο της.
- 39: Απολογισμός του ιστολογίου τον Αύγουστο του 2025, με πλήθος αναρτήσεων ανά θέμα, τάξη και κατηγορία.
- 40: Σύντομη, απλή και έξυπνη: τι κάνει μια απόδειξη κομψή, με παράδειγμα την απόδειξη ότι οι πρώτοι αριθμοί είναι άπειροι.
- 41: Αναπόφευκτο, απροσδόκητο, οικονομία: τα κριτήρια ομορφιάς του Hardy, η αντίρρηση του Rota και οι εξωτικές σφαίρες του Milnor.
- 42: Από το «όπερ έδει δείξαι» του Ευκλείδη στο λατινικό Q.E.D. και στο μαύρο τετράγωνο του Halmos: πώς κλείνει μια απόδειξη.
- 43: Τι θεωρείται απόδειξη, τι έγραψε ο Hardy, γιατί συζητήθηκε το θεώρημα των τεσσάρων χρωμάτων και τι κάνουν τα Coq και Lean.
- 44: Ένα μόνο αντιπαράδειγμα αρκεί για να πέσει ένας γενικός ισχυρισμός: ο τύπος n² + n + 41 και η εικασία του Euler για πέμπτες δυνάμεις.
- 45: Γιατί δυσκολεύει το πέρασμα από τους υπολογισμούς στις αποδείξεις, με παράδειγμα το άθροισμα των πρώτων n άρτιων αριθμών.
- 46: Το 1936 η Pravda και πρώην μαθητές του κατηγόρησαν τον μαθηματικό Νικολάι Λούζιν· πώς έκλεισε η υπόθεση και πότε ανακλήθηκε η απόφαση.
- 47: Από το Κιουτσούκ-Καϊναρτζή και το Ναυαρίνο ως τους S-400 και την Κύπρο: άρθρο γνώμης για τις σχέσεις Ελλάδας και Ρωσίας.
- 48: Το Σύμφωνο της Μόσχας του 1921, τα όπλα και ο χρυσός προς την Άγκυρα και τι γράφουν οι ιστορικοί για τον ρόλο τους, σε δύο γλώσσες.
