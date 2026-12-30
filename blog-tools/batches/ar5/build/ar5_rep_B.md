# ar5 group B: posts 25–48

## DUP ar5#30 2667883656077266582 ar5#29 3771684865881340239
KEEP ar5#30, DELETE ar5#29 (same subject and same title, the margin note of Fermat; ar5#30 has the Latin text, Diophantus' title page, the special cases and Wiles; ar5#29 has only an AI portrait, an invented quotation and the wrong «Ελλειπτική Γεωμετρία»).

## DUP ar5#27 3717039001445893809 ar5#26 4015429811760298987
KEEP ar5#27, DELETE ar5#26 (both: Gauss, computer algebra against language models, can AI do mathematics; ar5#26 rests on the invented claim that Gauss saw mathematics as an «anthropological activity»).

## DUP live 7958410869202487224 ar5#31 5563640430061361904
KEEP the live post (the legend of Descartes and the fly, presented as a legend, with coordinates and equations), DELETE ar5#31 (same subject, but with a broken oil lamp for which no source exists; nothing else in it).

## DUP ar5#32 2647719448416462882 ar5#35 9073901074587190337
KEEP ar5#32, DELETE ar5#35 (the same episode: Descartes' challenge to Fermat in 1638; ar5#35 never says that the problem was the tangent of the folium, ar5#32 gives curve, equations and the episode; the good part goes into ar5#32 by an edit).

## DUP live 7296061530668671712 ar5#39 4068968877865937021
KEEP the live post (Weil's letter of 1940, correct, with examples), DELETE ar5#39 (same letter, less exact, with a quotation of Frenkel that is not traceable). One sentence about Fargues and Scholze is moved (ar5_live_B.md).

No other duplicate starts in 25–48. Checked and kept: ar5#23 (Gauss, statistics), ar5#28 (the lecture of 1993, different from the live timelines), ar5#33 (live 7577616557536158422 is an introduction, 4839376172059654783 a biography), ar5#41 (live 5603370056408378998 tells only the sleep legend), ar5#43 / ar5#44 (history of the Adriatic data / equations and terms), ar5#37 (live 831172655616444717 is a link to Quanta).

No other duplicate starts in 25–48. Checked and kept: ar5#23 (Gauss, statistics), ar5#28 (the lecture of 1993, different from the live timelines), ar5#33 (live 7577616557536158422 is an introduction, 4839376172059654783 a biography), ar5#41 (live 5603370056408378998 tells only the sleep legend), ar5#43 / ar5#44 (history of the Adriatic data / equations and terms), ar5#37 (live 831172655616444717 is a link to Quanta).

No other duplicate starts in 25–48. Checked and kept: ar5#23 (Gauss, statistics), ar5#28 (the lecture of 1993, different from the live timelines), ar5#33 (live 7577616557536158422 is an introduction, 4839376172059654783 a biography), ar5#41 (live 5603370056408378998 tells only the sleep legend), ar5#43 / ar5#44 (history of the Adriatic data / equations and terms), ar5#37 (live 831172655616444717 is a link to Quanta).

## 25 — FFT
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj967k9QoQgsvwMYUPipQwDTN3Uqjw9XfF7HdxNNaEgk87u16I84p_WCSDrJn-7MPooRNEsSYfuPKNOPeF0yH39Z4QOCDYSzkNosRE6PpOaRr4xqmcXZNsqpSP6_6FokjN19pLkwB3fuOpeaM_rGLXHAeYLETZatOaOZ-oR5Rd5tyhIoCAunjIhWppOxf4/s462/174957630462307194.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:460px;max-width:100%;" border="0" data-original-height="268" data-original-width="462" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj967k9QoQgsvwMYUPipQwDTN3Uqjw9XfF7HdxNNaEgk87u16I84p_WCSDrJn-7MPooRNEsSYfuPKNOPeF0yH39Z4QOCDYSzkNosRE6PpOaRr4xqmcXZNsqpSP6_6FokjN19pLkwB3fuOpeaM_rGLXHAeYLETZatOaOZ-oR5Rd5tyhIoCAunjIhWppOxf4/s1600/174957630462307194.png" alt="FFT: Η Ιδιοφυΐα του Γκάους, η Επανάσταση των Cooley & Tukey"/></a></div>
```
NEW:
```
<div style="margin:20px auto;max-width:520px;"><svg aria-label="Οκτώ δείγματα με δείκτες 0 έως 7 χωρίζονται σε άρτιους και περιττούς δείκτες, ξανά και ξανά, ώσπου να μείνουν μεμονωμένα δείγματα." role="img" style="display:block;height:auto;max-width:100%;width:100%;" viewBox="0 0 400 236" xmlns="http://www.w3.org/2000/svg">
<rect width="400" height="236" rx="10" fill="#f5f7f9"></rect>
<g font-family="Arial,sans-serif" font-size="16" text-anchor="middle" fill="#263238">
<rect x="11" y="14" width="378" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="200" y="38">0 1 2 3 4 5 6 7</text>
<rect x="11" y="68" width="186" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="104" y="92">0 2 4 6</text>
<rect x="203" y="68" width="186" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="296" y="92">1 3 5 7</text>
<rect x="11" y="122" width="90" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="56" y="146">0 4</text>
<rect x="107" y="122" width="90" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="152" y="146">2 6</text>
<rect x="203" y="122" width="90" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="248" y="146">1 5</text>
<rect x="299" y="122" width="90" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="344" y="146">3 7</text>
<rect x="11" y="176" width="42" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="32" y="200">0</text>
<rect x="59" y="176" width="42" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="80" y="200">4</text>
<rect x="107" y="176" width="42" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="128" y="200">2</text>
<rect x="155" y="176" width="42" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="176" y="200">6</text>
<rect x="203" y="176" width="42" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="224" y="200">1</text>
<rect x="251" y="176" width="42" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="272" y="200">5</text>
<rect x="299" y="176" width="42" height="36" rx="6" fill="#dbe7f0" stroke="#7b8f9c"></rect><text x="320" y="200">3</text>
<rect x="347" y="176" width="42" height="36" rx="6" fill="#f7e3cf" stroke="#7b8f9c"></rect><text x="368" y="200">7</text>
</g>
</svg></div><p style="font-size:15px;text-align:center;">Η ιδέα του FFT για 8 δείγματα: χωρίζουμε κάθε ομάδα σε δείκτες άρτιας και περιττής θέσης, ώσπου να μείνει ένα δείγμα σε κάθε ομάδα.</p>
```
Evidence: The AI picture had the same letter x on both sides of the DFT formula (X(k) is needed on the left), a meaningless diagram («y₋₀ … x_{N−1}») and AI-drawn faces of Cooley and Tukey. The new inline SVG is generated by script: 8 → 4+4 → 2+2+2+2 → 1 (even/odd splitting of the radix-2 Cooley–Tukey algorithm), https://en.wikipedia.org/w/index.php?title=Cooley%E2%80%93Tukey_FFT_algorithm&action=raw

OLD:
```
Δεδομένα – 60 Χρόνια FFT
```
NEW:
```
Δεδομένα: ο γρήγορος μετασχηματισμός Fourier
```
Evidence: Time-bound wording («60 years» was true in 2025).

OLD:
```
Πριν από 60 χρόνια, το 1965, δύο ερευνητές
```
NEW:
```
Το 1965 δύο ερευνητές
```
Evidence: Same.

OLD:
```
από $O(n^2)$ σε $O(nlog⁡n)$, επιτρέποντας επεξεργασία ήχου και εικόνας σε πραγματικό χρόνο.
```
NEW:
```
από \(O(n^2)\) σε \(O(n\log n)\) πράξεις. Για \(n=1024\) δείγματα, το \(n^2\) είναι 1.048.576, ενώ το \(n\log_2 n\) μόλις 10.240, δηλαδή περίπου 100 φορές μικρότερο. Έτσι άνοιξε ο δρόμος για την επεξεργασία ήχου και εικόνας σε πραγματικό χρόνο.
```
Evidence: The old formula was typed O(nlog n) with an invisible character. Python: 1024**2 = 1048576, 1024*10 = 10240, ratio 102.4.

OLD:
```
Δεν τη δημοσίευσε ποτέ, ούτε ανέλυσε την αποδοτικότητά της. Η ιδέα όμως ήταν εκεί — θαμμένη στα χειρόγραφά του, πολύ πριν ακόμη ο Fourier διατυπώσει τη θεωρία του για τη θερμότητα.
```
NEW:
```
Δεν τη δημοσίευσε ο ίδιος (τυπώθηκε το 1866, μετά τον θάνατό του) ούτε ανέλυσε την πολυπλοκότητά της. Η ιδέα όμως ήταν εκεί, πριν ακόμη ο Fourier δημοσιεύσει το 1822 τη θεωρία του για τη θερμότητα.
```
Evidence: «While Gauss's work predated even Joseph Fourier's 1822 results, he did not analyze the method's complexity»; the text is in Werke 3 (1866): https://en.wikipedia.org/w/index.php?title=Fast_Fourier_transform&action=raw

OLD:
```
στις εικόνες JPEG, στη μουσική MP3,
```
NEW:
```
στους συγγενικούς μετασχηματισμούς συνημιτόνου των εικόνων JPEG και της μουσικής MP3,
```
Evidence: JPEG and MP3 use the cosine transform, computed with FFT-type algorithms: «fast algorithms for discrete cosine … transforms (e.g. fast DCT used for JPEG and MPEG/MP3 encoding and decoding)», same page.

OLD:
```
είχε επινοήσει μια μέθοδο
```
NEW:
```
είχε επινοήσει γύρω στο 1805 μια μέθοδο
```
Evidence: Date given: «Gauss's unpublished 1805 work on the orbits of asteroids Pallas and Juno», same page.


## 27 — AI and mathematics
OLD:
```
έθεσε τα θεμέλια της σύγχρονης
```
NEW:
```
συνέβαλε όσο λίγοι στη θεμελίωση της σύγχρονης
```
Evidence: Overstated: not Gauss alone.

OLD:
```
που εκτελούν με απόλυτη ακρίβεια συμβολικούς υπολογισμούς.
```
NEW:
```
που εκτελούν συμβολικούς υπολογισμούς με αυστηρούς κανόνες και αναπαραγώγιμο αποτέλεσμα.
```
Evidence: «Absolute accuracy» is not true of any large program; the difference to language models is that rules are applied exactly.

OLD:
```
Η ανακάλυψη της ασυμμετρίας στο
```
NEW:
```
Η ανακάλυψη της αρρητότητας του
```
Evidence: The property is irrationality (incommensurability), not «asymmetry».

OLD:
```
>Όμως η ιστορική στιγμή ήρθε όταν οι Πυθαγόρειοι ανακάλυψαν
```
NEW:
```
>Όμως η ιστορική στιγμή ήρθε όταν, κατά την παράδοση, οι Πυθαγόρειοι ανακάλυψαν
```
Evidence: The attribution to the Pythagoreans is a tradition of later writers.

OLD:
```
αλλά δεν θα ήταν εκείνη που θα έθετε το ερώτημα:
```
NEW:
```
αλλά το ερώτημα το έθεσαν πρώτα άνθρωποι:
```
Evidence: An untestable prediction turned into the fact.

OLD:
```
&nbsp;εν είναι κλάσμα;»
```
NEW:
```
&nbsp;δεν είναι κλάσμα;»
```
Evidence: Typo.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>x</mi><mi>n</mi></msup><mo>+</mo><msup><mi>y</mi><mi>n</mi></msup><mo>=</mo><msup><mi>z</mi><mi>n</mi></msup><mspace width="1em"></mspace><mrow><mtext>δεν&nbsp;</mtext><mover accent="true"><mtext>ε</mtext><mo>ˊ</mo></mover><mtext>χει&nbsp;ακ</mtext><mover accent="true"><mtext>ε</mtext><mo>ˊ</mo></mover><mtext>ραιες&nbsp;λ</mtext><mover accent="true"><mtext>υ</mtext><mo>ˊ</mo></mover><mtext>σεις&nbsp;για&nbsp;</mtext></mrow><mi>n</mi><mo>&gt;</mo><mn>2.</mn></mrow><annotation encoding="application/x-tex">x^n + y^n = z^n \quad \text{δεν έχει ακέραιες λύσεις για } n &gt; 2.</annotation></semantics></math></span></span></span>
```
NEW:
```
\[x^n+y^n=z^n\]
<p>Για ακέραιο \(n&gt;2\) η εξίσωση δεν έχει λύσεις σε θετικούς ακεραίους.</p>
```
Evidence: «No integer solutions» is wrong (0^n + 1^n = 1^n); the Greek accents inside the MathML were broken into separate marks and the line was wider than a phone.

OLD:
```
συνέδεσε δύο φαινομενικά άσχετους κλάδους: τη θεωρία αριθμών και τις ελλειπτικές καμπύλες.
```
NEW:
```
απέδειξε, για μια μεγάλη οικογένεια ελλειπτικών καμπυλών, τη σύνδεσή τους με τις modular μορφές. Ότι από αυτή τη σύνδεση προκύπτει το θεώρημα του Fermat το είχαν δείξει οι ιδέες του Gerhard Frey και η απόδειξη του Ken Ribet.
```
Evidence: Wiles proved the modularity of semistable elliptic curves; Plus: «when Ribet proved that connection I was completely hooked», https://plus.maths.org/very-old-problem-turns-30 ; https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&action=raw : «modularity conjecture for semistable elliptic curves».

OLD:
```
Όμως η απόφαση να <strong data-end="2470" data-start="2460">ενώσει</strong> δύο τόσο μακρινές περιοχές των μαθηματικών ήταν προϊόν <strong data-end="2552" data-start="2526">δημιουργικής έμπνευσης</strong> και τόλμης, χαρακτηριστικά που δεν αναδύονται αυτόματα από αλγορίθμους.
```
NEW:
```
Όμως η ιδέα να <strong>ενωθούν</strong> δύο τόσο μακρινές περιοχές των μαθηματικών ωρίμασε σε δεκαετίες, από τους Taniyama και Shimura ως τον Wiles, και ήταν καρπός <strong>δημιουργικής έμπνευσης</strong> και τόλμης.
```
Evidence: The connection is the Taniyama–Shimura conjecture (1950s), not a decision of Wiles.

OLD:
```
<h4 data-end="2650" data-start="2633"><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEha1mFpiZEJTAKxiXXGkFfw1rbqC6W-wYYtcEvXwUIdVAFnnZMOBU5U-_tWp47ZvfWRL0SXFx01u-pzlbTd0J9evJovoa3vGZDiled9kG1bHk6MetiNiRBz0UWoMZbK8XL6bjRLbC0OSVLDy5fEeqHGkgokdxeT1kVMujlZwpPWg3fCxvhf-iopelg2MG0/s771/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-09-30%20133748.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" border="0" data-original-height="446" data-original-width="771" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEha1mFpiZEJTAKxiXXGkFfw1rbqC6W-wYYtcEvXwUIdVAFnnZMOBU5U-_tWp47ZvfWRL0SXFx01u-pzlbTd0J9evJovoa3vGZDiled9kG1bHk6MetiNiRBz0UWoMZbK8XL6bjRLbC0OSVLDy5fEeqHGkgokdxeT1kVMujlZwpPWg3fCxvhf-iopelg2MG0/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-09-30%20133748.png" /></a></div><br />Συμπέρασμα</h4>
```
NEW:
```
<table style="border-collapse:collapse;font-size:15px;line-height:1.5;margin:18px auto;max-width:100%;">
<tbody><tr><th style="border:1px solid #cfd8dc;padding:6px;">Χαρακτηριστικό</th><th style="border:1px solid #cfd8dc;padding:6px;">CAS</th><th style="border:1px solid #cfd8dc;padding:6px;">LLM</th></tr>
<tr><td style="border:1px solid #cfd8dc;padding:6px;">Ακρίβεια</td><td style="border:1px solid #cfd8dc;padding:6px;">Συμβολικοί υπολογισμοί με αυστηρούς κανόνες</td><td style="border:1px solid #cfd8dc;padding:6px;">Πιθανά λάθη, ιδίως σε σύνθετες αποδείξεις</td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:6px;">Νέες ιδέες</td><td style="border:1px solid #cfd8dc;padding:6px;">Εκτελεί εντολές</td><td style="border:1px solid #cfd8dc;padding:6px;">Προτείνει συνδέσεις, που χρειάζονται έλεγχο</td></tr>
<tr><td style="border:1px solid #cfd8dc;padding:6px;">Επεξήγηση</td><td style="border:1px solid #cfd8dc;padding:6px;">Συμβολικός φορμαλισμός</td><td style="border:1px solid #cfd8dc;padding:6px;">Φυσική γλώσσα</td></tr>
</tbody></table>
<h4>Συμπέρασμα</h4>
```
Evidence: The table was a screenshot of text inside the heading, without alt text and unreadable on a phone; its lines «χωρίς λάθη», «Μηδενική», «Δεν προτείνει νέες ιδέες» were absolute claims. Typed as a table with softer wording.

OLD:
```
Ελέγχει αποδείξεις.
```
NEW:
```
Βοηθά στον έλεγχο αποδείξεων, με αξιοπιστία μόνο όταν συνεργάζεται με τυπικό ελεγκτή όπως το Lean.
```
Evidence: https://interestingengineering.com/ai-robotics/science-breakthrough-ai-mathematics-riemann-hypothesis : «Lean, a computer language that lets computers check mathematical arguments».

OLD:
```
παραμένει αποκλειστικά ανθρώπινη.</p>
```
NEW:
```
δεν είναι κάτι που αναδύεται εύκολα από υπολογισμούς.</p>
<p>Το όριο πάντως μετακινείται. Τον Μάιο του 2026 η OpenAI ανακοίνωσε ότι ένα γενικό μοντέλο της κατέρριψε την εικασία του Erdős (1946) για τις μοναδιαίες αποστάσεις στο επίπεδο, και μαθηματικοί έλεγξαν την απόδειξη. Τον Νοέμβριο του 2026 ανακοινώθηκε απόδειξη της Υπόθεσης Riemann με τη βοήθεια AI. Την έλεγξε το πρόγραμμα Lean, αλλά δεν υπάρχει ακόμη κείμενο που να τη διαβάζει άνθρωπος. Η κατανόηση παραμένει, προς το παρόν, δική μας δουλειά (στοιχεία Δεκεμβρίου 2026).</p>
```
Evidence: «Exclusively human» is no longer tenable in December 2026. «OpenAI said on May 20, 2026 that an internal general-purpose reasoning model had disproved Erdős's 1946 unit distance conjecture», checked by Alon, Gowers and others (arXiv 2605.20695); «Lean's formal checker has certified the proof, though no human-readable version exists yet»: https://phys.org/news/2026-05-ai-major-breakthrough-math-problem.html ; Science Breakthrough of the Year 2026: https://interestingengineering.com/ai-robotics/science-breakthrough-ai-mathematics-riemann-hypothesis (20 Dec 2026)

OLD:
```
είναι καρπός ανθρώπινης <strong
```
NEW:
```
είναι καρπός <strong
```
Evidence: Same.

OLD:
```
τόλμης</strong></p>
```
NEW:
```
τόλμης</strong>.</p>
```
Evidence: Missing full stop.


## 28 — Wiles 1993
OLD:
```
alt="Andrew Wiles παρουσιάζει την απόδειξη του τελευταίου θεωρήματος του Fermat στο Ινστιτούτο Isaac Newton, Κέιμπριτζ (1993)."
```
NEW:
```
alt="Ο Andrew Wiles μπροστά σε μαυροπίνακα με την εξίσωση x^n + y^n = z^n και τη φράση ότι δεν έχει ακέραιες λύσεις για n ≥ 3"
```
Evidence: The photo shows Wiles posing in a sweater at a blackboard, not the lecture of 1993.

OLD:
```
Το κοινό σηκώθηκε όρθιο — το χειροκρότημα ήταν εκκωφαντικό.
```
NEW:
```
Το χειροκρότημα, όπως λένε όσοι ήταν εκεί, ήταν θυελλώδες.
```
Evidence: «The applause, so witnesses report, was thunderous», https://plus.maths.org/very-old-problem-turns-30 ; no source for a standing ovation.

OLD:
```
Πυθαγόρεια τριπλά
```
NEW:
```
Πυθαγόρειες τριάδες
```
Evidence: Greek term.

OLD:
```
που ικανοποιούν αυτή τη σχέση, όπως τα (3,4,5)
```
NEW:
```
που ικανοποιούν αυτή τη σχέση, όπως οι (3,4,5)
```
Evidence: Agreement.

OLD:
```
Υπάρχουν άπειρα <strong
```
NEW:
```
Υπάρχουν άπειρες <strong
```
Evidence: Agreement.

OLD:
```
αν τα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi></mrow><annotation encoding="application/x-tex">a</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">a</span></span></span></span>, <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>b</mi></mrow><annotation encoding="application/x-tex">b</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">b</span></span></span></span> και <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>c</mi></mrow><annotation encoding="application/x-tex">c</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">c</span></span></span></span> είναι οι πλευρές ενός ορθογώνιου τριγώνου
```
NEW:
```
αν τα \(a,b\) και \(c\) είναι οι πλευρές ενός ορθογώνιου τριγώνου και \(c\) η υποτείνουσα
```
Evidence: Each letter stood twice in the HTML (KaTeX remains); the hypotenuse was not named.

OLD:
```
φυσικοί αριθμοί <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo separator="true">,</mo><mi>b</mi><mo separator="true">,</mo><mi>c</mi></mrow><annotation encoding="application/x-tex">a, b, c</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">a</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord mathnormal">b</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord mathnormal">c</span></span></span></span> που να ικανοποιούν
```
NEW:
```
θετικοί ακέραιοι \(a,b,c\) που να ικανοποιούν
```
Evidence: Same double letters; with 0 allowed there are trivial solutions.

OLD:
```
βιβλίου του το <strong
```
NEW:
```
βιβλίου του γύρω στο <strong
```
Evidence: The date is approximate: MacTutor puts the note around 1630 (https://mathshistory.st-andrews.ac.uk/HistTopics/Fermat%27s_last_theorem/), most sources about 1637.

OLD:
```
>Συζυγία Taniyama–Shimura</strong>, από την οποία προέκυπτε ως συνέπεια το θεώρημα του Fermat.
```
NEW:
```
>εικασία Taniyama–Shimura</strong> για τις ημισταθερές ελλειπτικές καμπύλες, από την οποία προέκυπτε ως συνέπεια το θεώρημα του Fermat.
```
Evidence: «Conjecture» is εικασία, not συζυγία (conjugation); Wiles proved the semistable case: https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&action=raw

OLD:
```
πίστευαν πως αν κάποιος μπορούσε να το αποδείξει, αυτός θα ήταν εκείνος.
```
NEW:
```
πίστευαν πως είχε καλές πιθανότητες.
```
Evidence: Körner: «everyone knew if anyone was to prove Fermat's last theorem, he had a good chance», https://plus.maths.org/content/very-old-problem-turns-20

OLD:
```
και όσοι κατανοούσαν το υλικό επιβεβαίωσαν ότι το αποτέλεσμα έδειχνε σωστό».
```
NEW:
```
και ύστερα οι λίγοι που γνώριζαν το αντικείμενο έκαναν ερωτήσεις και είπαν ότι το αποτέλεσμα φαίνεται καλό».
```
Evidence: «After he finished, there was a storm of applause and then the few people in the audience who knew the material asked questions, and then said the result looked good», https://plus.maths.org/content/very-old-problem-turns-20

OLD:
```
«το έργο του Wiles είχε βαθύτερη επίδραση από πολλές άλλες αποδείξεις, γιατί δημιούργησε νέα μαθηματικά στη διαδικασία».
```
NEW:
```
«η απόδειξη του Wiles είχε μεγαλύτερη επίδραση από άλλα αποτελέσματα, όπως το θεώρημα των τεσσάρων χρωμάτων, χάρη στα μαθηματικά που δημιουργήθηκαν για να αποδειχθεί το θεώρημα».</p>
<p style="font-size:15px;">Πηγή: <a href="https://plus.maths.org/content/very-old-problem-turns-20" target="_blank" rel="noopener">Plus Magazine, «A very old problem turns 20»</a> (στα αγγλικά).
```
Evidence: Exact wording: «Wiles' proof has had a greater impact than that of other results, like the four colour theorem, because of the mathematics that was created to prove the theorem»; the article follows this page closely, so the source is named. https://plus.maths.org/content/very-old-problem-turns-20

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>a</mi><mn>3</mn></msup><mo>+</mo><msup><mi>b</mi><mn>3</mn></msup><mo>=</mo><msup><mi>c</mi><mn>3</mn></msup><mo separator="true">,</mo><mspace width="1em"></mspace><msup><mi>a</mi><mn>4</mn></msup><mo>+</mo><msup><mi>b</mi><mn>4</mn></msup><mo>=</mo><msup><mi>c</mi><mn>4</mn></msup><mo separator="true">,</mo><mspace width="1em"></mspace><msup><mi>a</mi><mn>5</mn></msup><mo>+</mo><msup><mi>b</mi><mn>5</mn></msup><mo>=</mo><msup><mi>c</mi><mn>5</mn></msup><mi mathvariant="normal">.</mi></mrow><annotation encoding="application/x-tex">a^3 + b^3 = c^3,\quad a^4 + b^4 = c^4,\quad a^5 + b^5 = c^5.</annotation></semantics></math></span></span></span>
```
NEW:
```
\[a^3+b^3=c^3,\quad a^4+b^4=c^4,\]
\[a^5+b^5=c^5.\]
```
Evidence: Three equations in one line filled the whole width of a 390 px phone.


## 30 — Fermat margin
OLD:
```
Το 1637, ο Pierre de Fermat, ένας ευφυής Γάλλος μαθηματικός με αστείρευτη περιέργεια, καθόταν στο σπίτι του στην Τουλούζη, διαβάζοντας την <b>
```
NEW:
```
Γύρω στο 1637 ο Pierre de Fermat, σύμβουλος στο δικαστήριο (Parlement) της Τουλούζης και ερασιτέχνης μαθηματικός, μελετούσε την <b>
```
Evidence: Invented scene («καθόταν στο σπίτι του»). The date is approximate (MacTutor: around 1630); councillor at Toulouse: https://en.wikipedia.org/w/index.php?title=Pierre_de_Fermat&action=raw

OLD:
```
που ζητούσε να βρεθούν δύο τετράγωνα των οποίων το άθροισμα είναι επίσης τετράγωνο.
```
NEW:
```
που ζητά να χωριστεί ένα δοσμένο τετράγωνο σε δύο τετράγωνα.
```
Evidence: Arithmetica II.8: divide a given square into two squares.

OLD:
```
Κάτι άναψε μέσα του. Πήρε τη πένα του και, στο στενό περιθώριο της σελίδας, έγραψε μια φράση που θα άλλαζε για πάντα την ιστορία των μαθηματικών:
```
NEW:
```
Στο περιθώριο της σελίδας έγραψε στα λατινικά μια σημείωση που έμελλε να γίνει διάσημη. Τη γνωρίζουμε επειδή ο γιος του, Clément-Samuel, την τύπωσε στην έκδοση του 1670, πέντε χρόνια μετά τον θάνατό του:
```
Evidence: Invented emotions removed. «After Fermat's death in 1665, his son Clément-Samuel Fermat produced a new edition of the book (1670) augmented with his father's comments»: https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&action=raw

OLD:
```
alt="Η Μυστηριώδης Σημείωση"
```
NEW:
```
alt="Πορτρέτο του Pierre de Fermat σε κορνίζα"
```
Evidence: Alt text describes the picture.

OLD:
```
alt="Η Μυστηριώδης Σημείωση - Εικόνα 2"
```
NEW:
```
alt="Σελίδα τίτλου της Αριθμητικής του Διόφαντου, Τουλούζη 1670, με τις παρατηρήσεις του Fermat"
```
Evidence: The page shows «DIOPHANTI ALEXANDRINI ARITHMETICORVM … TOLOSAE … M. DC. LXX.»

OLD:
```
alt="Ο Andrew Wiles και η Τελική Λύτρωση"
```
NEW:
```
alt="Ο Andrew Wiles μπροστά σε πίνακα με την εξίσωση του Fermat"
```
Evidence: Same.

OLD:
```
<annotation encoding="application/x-tex">$a^n + b^n = c^n$</annotation>
```
NEW:
```
\(a^n+b^n=c^n\)
```
Evidence: Tag remains of KaTeX around the formula.

OLD:
```
Αλλά για οποιοδήποτε μεγαλύτερο εκθέτη
```
NEW:
```
Αλλά για οποιονδήποτε μεγαλύτερο εκθέτη
```
Evidence: Grammar.

OLD:
```
Οι σύγχρονοι του Fermat ξεκίνησαν την αναζήτηση της «θαυμάσιας απόδειξης». Ο ίδιος ο Fermat απέδειξε την περίπτωση&nbsp;<mrow><mi>n</mi><mo>=</mo><mn>4,</mn></mrow>&nbsp;αλλά για τις υπόλοιπες δυνάμεις, τίποτα δεν ήταν γνωστό.
```
NEW:
```
Η σημείωση έγινε γνωστή το 1670. Ο ίδιος ο Fermat άφησε απόδειξη που καλύπτει την περίπτωση \(n=4\), με τη μέθοδο της άπειρης καθόδου.
```
Evidence: His contemporaries did not know the note (printed 1670). n = 4 by infinite descent: https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&action=raw

OLD:
```
Μεγάλες μορφές όπως ο Gauss, η Sophie Germain και ο Kummer προχώρησαν σε ειδικές περιπτώσεις και ανέπτυξαν νέα μαθηματικά εργαλεία.
```
NEW:
```
Η Sophie Germain, ο Dirichlet, ο Legendre, ο Lamé και ο Kummer απέδειξαν ειδικές περιπτώσεις (\(n=5\), \(n=7\), μεγάλες οικογένειες εκθετών) και ανέπτυξαν νέα μαθηματικά εργαλεία.
```
Evidence: n=5 Dirichlet and Legendre 1825, n=7 Lamé 1839, regular primes Kummer: https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&action=raw

OLD:
```
Ακόμη και βραβείο 100.000 μαρκίων προσφέρθηκε για την απόδειξη.
```
NEW:
```
Το 1908 ο Paul Wolfskehl άφησε με τη διαθήκη του βραβείο 100.000 χρυσών μάρκων για την απόδειξη. Το πήρε ο Wiles το 1997.
```
Evidence: «In 1908 … Paul Wolfskehl bequeathed 100,000 gold marks»; «Wiles collected the Wolfskehl prize money, then worth $50,000, on 27 June 1997»: https://en.wikipedia.org/w/index.php?title=Fermat%27s_Last_Theorem&action=raw . «Μαρκίων» was wrong.

OLD:
```
ανακοίνωσε σε ένα συνέδριο στο Cambridge ότι ετοίμαζε την απόδειξη ενός θεωρήματος που συνδέεται με «καμπύλες». Η μαθηματική κοινότητα περίμενε με αγωνία.
```
NEW:
```
έδωσε στο Cambridge τρεις διαλέξεις για modular μορφές, ελλειπτικές καμπύλες και αναπαραστάσεις Galois, χωρίς να προαναγγείλει τον στόχο του. Οι φήμες όμως είχαν ήδη αρχίσει.
```
Evidence: «The announcement came at the end of a series of three lectures and nobody really knew that this was what Wiles had had in store»; Körner: «Rumours started to get around», https://plus.maths.org/very-old-problem-turns-30

OLD:
```
ο Wiles παρουσίασε μια απόδειξη 200 σελίδων, που βασιζόταν
```
NEW:
```
ο Wiles παρουσίασε στις 23 Ιουνίου 1993 την απόδειξή του, που βασιζόταν
```
Evidence: The 200 pages are not traceable; the published papers have 129 pages together: https://en.wikipedia.org/w/index.php?title=Wiles%27s_proof_of_Fermat%27s_Last_Theorem&action=raw

OLD:
```
Η απόδειξη του Wiles αποτέλεσε επανάσταση και κλείδωσε το μυστήριο που βασάνιζε τους μαθηματικούς για 350 χρόνια.
```
NEW:
```
Στον έλεγχο βρέθηκε ένα σοβαρό κενό. Ο Wiles το διόρθωσε το 1994, με τη βοήθεια του πρώην μαθητή του Richard Taylor, και οι δύο εργασίες, 129 σελίδες συνολικά, δημοσιεύτηκαν το 1995. Έτσι έκλεισε ένα πρόβλημα που έμεινε ανοιχτό πάνω από 350 χρόνια.
```
Evidence: The gap was not mentioned. «Together, the two papers are 129 pages long»: same page; Plus: «contained a hole, which it took Wiles, together with … Richard Taylor … nearly a year to fix».

OLD:
```
Το Μεγάλο Ερώτημα: Tο έλυσε;
```
NEW:
```
Το μεγάλο ερώτημα: είχε απόδειξη ο Fermat;
```
Evidence: Latin T in «Tο» and an unclear question.

OLD:
```
Μάλλον είχε κάνει κάποιο λάθος ή είχε ανακαλύψει μια ατελή απόδειξη.
```
NEW:
```
Μάλλον είχε κάνει κάποιο λάθος και αργότερα το κατάλαβε. Στα γράμματά του έθετε ως πρόκληση μόνο τις περιπτώσεις \(n=3\) και \(n=4\) και δεν ξαναμίλησε για τη γενική πρόταση. Αυτή είναι η επικρατέστερη άποψη.
```
Evidence: MacTutor: «it may well be that Fermat realised that his remarkable proof was wrong … the special cases of n = 3 and n = 4 were issued as challenges … the general theorem was never mentioned again by Fermat», https://mathshistory.st-andrews.ac.uk/HistTopics/Fermat%27s_last_theorem/


## 32 — folium
OLD:
```
χαρακτηριστική βρόγχωση"
```
NEW:
```
χαρακτηριστικό βρόχο και την ασύμπτωτη x + y + a = 0"
```
Evidence: «Βρόγχωση» is not a word; the loop is βρόχος.

OLD:
```
Η εξίσωση της είναι:
```
NEW:
```
Η εξίσωσή της είναι:
```
Evidence: Accent.

OLD:
```
ο Descartes, θέλοντας να αποδείξει τη δική του ανωτερότητα, χρησιμοποίησε το Folium ως παράδειγμα.
```
NEW:
```
ο Descartes, μέσω του Marin Mersenne, προκάλεσε τον Fermat να βρει την εφαπτομένη της καμπύλης σε τυχαίο σημείο της, πιστεύοντας ότι η μέθοδός του δεν θα τα κατάφερνε.
```
Evidence: «Marin Mersenne had communicated to René Descartes the method devised by Pierre de Fermat … used by him in 1638 as a challenge to Fermat, believing that he would be unable to use this method on it», https://proofwiki.org/wiki/Definition:Folium_of_Descartes/Historical_Note . Takes over the subject of the deleted ar5#35.

OLD:
```
Η ειρωνεία; Η καμπύλη που σχεδίασε <strong data-end="1233" data-start="1193">αντιστάθηκε στα ίδια του τα εργαλεία</strong>, καθώς ο Descartes δεν μπόρεσε να υπολογίσει σωστά την εφαπτομένη στο σημείο (0, 0)!
```
NEW:
```
Ο Fermat έλυσε το πρόβλημα εύκολα, ενώ ο ίδιος ο Descartes δεν είχε γενική λύση. Σήμερα βρίσκουμε την κλίση με παραγώγιση: στο σημείο \((x,y)\) είναι \(\frac{ay-x^2}{y^2-ax}\). Για παράδειγμα, στην κορυφή του φύλλου \(\left(\frac{3a}{2},\frac{3a}{2}\right)\) είναι \(-1\) και στο σημείο \(\left(\frac{2a}{3},\frac{4a}{3}\right)\) είναι \(\frac45\). Στην αρχή των αξόνων η καμπύλη τέμνει τον εαυτό της και έχει δύο εφαπτόμενες, τους άξονες.
```
Evidence: «Fermat solved the problem easily, something Descartes was unable to do», https://en.wikipedia.org/w/index.php?title=Folium_of_Descartes&action=raw ; nothing about (0,0) there. sympy: slope (-a*y + x**2)/(a*x - y**2); at (3a/2,3a/2): -1; at (2a/3,4a/3) F = 0 and slope 4/5.

OLD:
```
σχηματίζει μια <strong data-end="1390" data-start="1379">βρόγχος</strong> γύρω από το πρώτο τεταρτημόριο
```
NEW:
```
σχηματίζει έναν <strong>βρόχο</strong> μέσα στο πρώτο τεταρτημόριο
```
Evidence: «Βρόγχος» is the bronchus; the loop lies in the first quadrant (parametric form with t>0).

OLD:
```
δεν είναι απλώς μια όμορφη καμπύλη — είναι <strong
```
NEW:
```
δεν είναι απλώς μια όμορφη καμπύλη, αλλά και <strong
```
Evidence: Punctuation of the next correction.

OLD:
```
, συμβολίζοντας τη γέννηση της <strong data-end="2033" data-start="2008">αναλυτικής γεωμετρίας</strong>.<br data-end="2037" data-start="2034" />
Από αυτήν ξεκίνησε η ιδέα ότι κάθε σχήμα μπορεί να περιγραφεί με <strong data-end="2117" data-start="2102">μια εξίσωση</strong>, θεμελιώνοντας την ένωση <strong data-end="2155" data-start="2143">Αλγεβρας</strong> και <strong data-end="2174" data-start="2160">Γεωμετρίας</strong>.</p>
```
NEW:
```
: μια καμπύλη που ορίζεται μόνο από την εξίσωσή της έγινε πεδίο δοκιμής για τις πρώτες μεθόδους εφαπτομένων, από τις οποίες αναπτύχθηκε αργότερα ο διαφορικός λογισμός.</p>
```
Evidence: The idea that a curve is given by an equation is older (La Géométrie, 1637; Fermat's Isagoge), it did not start with the folium of 1638. https://en.wikipedia.org/w/index.php?title=Analytic_geometry&action=raw


## 33 — analytic geometry
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><img alt="Από τον Fermat και τον Descartes στον σύγχρονο χώρο" border="0" height="360" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYns0OtnhxP6rbkDP7dt0eAYxr3VgoN9zAvB5HmiX9cfmXR27SZ-8nWVtWiEiq2zMo6jg4Vam0-cNV3Sll1XSylSoAPjmKRBwk9D1loxm7rbMlkW7oVT8tsOz4oMfLDnzoNbNWWQUn50FmOetVTxJihMmdVZ5ghePMmujmB1fFJoecG7DqbnkszDaf7eU/w640-h360/AQOFVkexUhfU5aJVj3oI7VarwHQcpRhyXFzk_BaNNUFVkp0tbJV0tIHFR_B9NTjxxelUXpEXvtsMr4Kcoce7rSouo45URYCfcWONldRgTq2Nx32KYVSAqHknYqyILNuUHGfdsVBvMtNEU8NCyCVMMNm7sgaZfA.jpeg" width="640" /></div>
```
NEW:
```
<div style="margin:20px auto;max-width:520px;"><svg aria-label="Κύκλος με κέντρο την αρχή των αξόνων και ακτίνα 5, με εξίσωση x² + y² = 25, και το σημείο P(3, 4) πάνω του." role="img" style="display:block;height:auto;max-width:100%;width:100%;" viewBox="0 0 400 280" xmlns="http://www.w3.org/2000/svg">
<rect width="400" height="280" rx="10" fill="#f5f7f9"></rect>
<g stroke="#455a64" stroke-width="1.5"><line x1="60" y1="140" x2="345" y2="140"></line><line x1="200" y1="265" x2="200" y2="12"></line></g>
<circle cx="200" cy="140" r="100" fill="none" stroke="#1f5f8b" stroke-width="3"></circle>
<g stroke="#c0392b" stroke-width="2" stroke-dasharray="5 4"><line x1="260" y1="140" x2="260" y2="60"></line><line x1="200" y1="60" x2="260" y2="60"></line></g>
<line x1="200" y1="140" x2="260" y2="60" stroke="#c0392b" stroke-width="2"></line>
<circle cx="260" cy="60" r="5" fill="#c0392b"></circle>
<g font-family="Arial,sans-serif" font-size="17" fill="#263238"><text x="268" y="54">P(3, 4)</text><text x="256" y="159">3</text><text x="184" y="66">4</text><text x="214" y="98">5</text><text x="350" y="145">x</text><text x="208" y="24">y</text><text x="290" y="235">x² + y² = 25</text></g>
</svg></div><p style="font-size:15px;text-align:center;">Η βασική ιδέα: ο κύκλος γίνεται εξίσωση και το σημείο ζεύγος αριθμών. Το (3, 4) ανήκει στον κύκλο επειδή 3² + 4² = 25.</p>
```
Evidence: AI scene of Fermat and Descartes at one table (invented portraits of real persons; no meeting is known to the sources used, they exchanged letters through Mersenne). Replaced by an exact figure at scale 20 px = 1.

OLD:
```
(1601–1655)
```
NEW:
```
(1601–1665)
```
Evidence: «17 August 1601 – 12 January 1665», https://en.wikipedia.org/w/index.php?title=Pierre_de_Fermat&action=raw

OLD:
```
, εισάγοντας την ιδέα ότι οι καμπύλες μπορούν να μελετώνται μέσω εξισώσεων.
```
NEW:
```
. Οι καμπύλες μελετώνται πια μέσα από εξισώσεις. Το γνωστό μας ορθογώνιο σύστημα αξόνων, όμως, δεν υπάρχει ακόμη στο βιβλίο του: το πρόσθεσαν οι σχολιαστές και οι συνεχιστές του.
```
Evidence: «nowhere in La Géométrie does the modern rectangular coordinate system appear. This and other improvements were added by mathematicians who took it upon themselves to clarify and explain Descartes' work»: https://en.wikipedia.org/w/index.php?title=La_G%C3%A9om%C3%A9trie&action=raw

OLD:
```
, θεωρώντας το ανώτερο από την κλασική γεωμετρία — μια εκτίμηση που αργότερα επανέλαβε και ο Jacques Hadamard.
```
NEW:
```
 και το θεωρούσε πολύ ανώτερο από τη συνηθισμένη γεωμετρία.
```
Evidence: The Hadamard statement was searched and not found with a source; Descartes' own comparison (his second book against ordinary geometry) is in the quotation collections.

OLD:
```
Ήδη από το 1629 είχε βρει:
```
NEW:
```
Σε χειρόγραφο που κυκλοφορούσε στο Παρίσι το 1637 (η «Εισαγωγή στους επίπεδους και στερεούς τόπους»), με αποτελέσματα που ξεκινούν από το 1629, έδινε:
```
Evidence: «a manuscript form of Ad locos planos et solidos isagoge … was circulating in Paris in 1637, just prior to the publication of Descartes' Discourse»: https://en.wikipedia.org/w/index.php?title=Analytic_geometry&action=raw ; «circulated in manuscript form in 1636 (based on results achieved in 1629)»: https://en.wikipedia.org/w/index.php?title=Pierre_de_Fermat&action=raw

OLD:
```
εξισώσεις για κύκλους, παραβολές και ελλείψεις
```
NEW:
```
εξισώσεις για κύκλους, παραβολές, ελλείψεις και υπερβολές
```
Evidence: The Isagoge treats line, circle and all conics (Boyer, History of Analytic Geometry, cited in the page above).

OLD:
```
ήδη από την εποχή του Ίππαρχου (2ος αι. π.Χ.)
```
NEW:
```
τουλάχιστον από την εποχή του Ίππαρχου (2ος αι. π.Χ.), και ο Απολλώνιος μελετούσε τις κωνικές τομές με γραμμές αναφοράς που θυμίζουν άξονες
```
Evidence: Hipparchus: https://en.wikipedia.org/w/index.php?title=Hipparchus&action=raw «the first to apply mathematical rigor to the determination of the latitude and longitude of places». Apollonius: «His application of reference lines, a diameter and a tangent is essentially no different from our modern use of a coordinate frame», https://en.wikipedia.org/w/index.php?title=Analytic_geometry&action=raw

OLD:
```
γεωμετρικές μεθόδους ισοδύναμες με αναλυτικές, υπολογίζοντας εφαπτομένες και εμβαδά — προαναγγέλλοντας
```
NEW:
```
καθαρά γεωμετρικές μεθόδους, υπολογίζοντας εφαπτόμενες (στη σπείρα του) και εμβαδά — προαναγγέλλοντας
```
Evidence: «Equivalent to analytic methods» is overstated; tangents: On Spirals, Prop. 20, https://faculty.etsu.edu/gardnerr/Geometry/notes-OW/Geometry-OW-4-2.pdf

OLD:
```
μπορεί να ιχνηλατηθεί άμεσα σε αυτές τις πρώτες ιδέες.
```
NEW:
```
πατάει και αυτή στην ιδέα ότι ο χώρος και ο χρόνος περιγράφονται με συντεταγμένες.
```
Evidence: Overstated direct line.


## 34 — Fermat and Viète
OLD:
```
<b> Pierre de Fermat (1601–1665)</b>
```
NEW:
```
<b>Pierre de Fermat (1601 ή 1607–1665)</b>
```
Evidence: The year 1607 is supported by later research (MAA, «When Was Pierre de Fermat Born?», cited in https://en.wikipedia.org/w/index.php?title=Pierre_de_Fermat&action=raw).

OLD:
```
Ο Pierre de Fermat γεννήθηκε στην Τουλούζη της Γαλλίας. Σπούδασε νομικά στην Ορλεάνη και ξεκίνησε την καριέρα του ως δικηγόρος στην πατρίδα του. Το 1631 διορίστηκε σύμβουλος στο τοπικό κοινοβούλιο (Parlement de Toulouse), θέση που διατήρησε έως το τέλος της ζωής του.
```
NEW:
```
Ο Pierre de Fermat γεννήθηκε στο Beaumont-de-Lomagne, κοντά στην Τουλούζη. Σπούδασε νομικά στην Ορλεάνη και πήρε το πτυχίο του το 1626. Το 1630 αγόρασε το αξίωμα του συμβούλου στο Parlement της Τουλούζης, που ήταν ανώτατο δικαστήριο και όχι κοινοβούλιο με τη σημερινή έννοια. Ορκίστηκε τον Μάιο του 1631 και κράτησε τη θέση ως το τέλος της ζωής του.
```
Evidence: «Fermat was born in 1601 in Beaumont-de-Lomagne»; «bachelor in civil law in 1626»; «In 1630, he bought the office of a councilor at the Parlement de Toulouse, one of the High Courts of Judicature in France, and was sworn in … in May 1631. He held this office for the rest of his life»: https://en.wikipedia.org/w/index.php?title=Pierre_de_Fermat&action=raw

OLD:
```
<span style="text-align: left;">a</span><span style="text-align: left;">n</span><span style="text-align: left;">+</span><span style="text-align: left;">b</span><span style="text-align: left;">n</span><span style="text-align: left;">=</span><span style="text-align: left;">c</span><span style="text-align: left;">n</span>
```
NEW:
```
\(a^n+b^n=c^n\)
```
Evidence: The exponents had been lost: the reader saw «an+bn=cn».

OLD:
```
για $<span style="text-align: left;">n</span><span style="text-align: left;">&gt;</span><span style="text-align: left;">2$</span>
```
NEW:
```
για \(n&gt;2\)
```
Evidence: Math broken by tags inside the dollar signs.

OLD:
```
Παράλληλα και ανεξάρτητα από τους Newton και Leibniz, ο Fermat ανέπτυξε
```
NEW:
```
Δεκαετίες πριν από τους Newton και Leibniz, ο Fermat ανέπτυξε
```
Evidence: He did it about 1629–1638; Newton was born in 1642/43, Leibniz in 1646. «Newton wrote that his own early ideas about calculus came directly from Fermat's way of drawing tangents»: same page.

OLD:
```
γνωστή ως «ισότητα» (<em
```
NEW:
```
γνωστή ως «παρισότητα» (<em
```
Evidence: Adequality translates Diophantus' παρισότης (approximate equality), not «equality»: https://en.wikipedia.org/w/index.php?title=Adequality&action=raw

OLD:
```
Ο Viète ανακάλυψε τις σχέσεις μεταξύ των ριζών ενός πολυωνύμου και των συντελεστών του. Για παράδειγμα, για
```
NEW:
```
Ο Viète συνέδεσε τις θετικές ρίζες μιας εξίσωσης με τους συντελεστές της. Στη σημερινή γενική μορφή, για
```
Evidence: «He knew the connection between the positive roots of equations and the coefficients of the different powers of the unknown quantity»: https://mathshistory.st-andrews.ac.uk/Biographies/Viete/

OLD:
```
συνέβαλε στην αποκρυπτογράφηση κωδίκων που χρησιμοποιούσαν οι εχθροί της Γαλλίας, ιδιαίτερα οι Ισπανοί.
```
NEW:
```
έσπασε το 1590 έναν ισπανικό κώδικα με περισσότερους από 500 χαρακτήρες, και οι Γάλλοι μπορούσαν να διαβάζουν τις επιστολές που έπεφταν στα χέρια τους.
```
Evidence: «In 1590, Viète broke the key to a Spanish cipher, consisting of more than 500 characters»: https://en.wikipedia.org/w/index.php?title=Fran%C3%A7ois_Vi%C3%A8te&action=raw

OLD:
```
<p data-end="4874" data-start="4641"></p><div style="text-align: justify;"><strong data-end="4677" data-start="4641">Πίστη στην Αρμονία του Σύμπαντος</strong></div><div style="text-align: justify;">Ο Viète πίστευε βαθιά ότι τα μαθηματικά αποκαλύπτουν την αρμονία και την τάξη του σύμπαντος. Η μελέτη των μαθηματικών σχέσεων ήταν για αυτόν όχι μόνο επιστημονική, αλλά και φιλοσοφική αναζήτηση.
```
NEW:
```
<div style="text-align: justify;">Και οι δύο έζησαν ως νομικοί και άφησαν στα μαθηματικά έργο πρώτης γραμμής.
```
Evidence: Paragraph «Πίστη στην Αρμονία του Σύμπαντος»: no source found for this belief of Viète (Wikipedia and MacTutor biographies searched).


## 36 — Regulae
OLD:
```
που γράφτηκε μεταξύ <strong>1628 και 1629</strong> αλλά παρέμεινε ανέκδοτη μέχρι το 1701.
```
NEW:
```
που ο Descartes ξεκίνησε γύρω στο <strong>1620</strong> και εγκατέλειψε το <strong>1628</strong>. Το λατινικό κείμενο τυπώθηκε μετά τον θάνατό του, το 1701.
```
Evidence: «in 1620, he began looking for this new method … including drafts of the first eleven rules of Rules for the Direction of the Mind. Descartes worked on and off on it for years until it was finally abandoned for good in 1628»: https://iep.utm.edu/rene-descartes/ ; «Amsterdam printing (1701)»: https://plato.stanford.edu/archives/spr2015/entries/descartes-works/

OLD:
```
της διαίσθησης και της λογικής επαγωγής
```
NEW:
```
της ενόρασης (intuitus) και της λογικής παραγωγής (deductio)
```
Evidence: Descartes names intuition and deduction; «επαγωγή» is induction. Rule 3 of the Regulae.

OLD:
```
<strong>21 κανόνες</strong>, οι οποίοι
```
NEW:
```
<strong>21 κανόνες</strong> από τους 36 που είχαν προγραμματιστεί (οι τρεις τελευταίοι μόνο ως τίτλοι), οι οποίοι
```
Evidence: «originally intended to contain three parts, each comprising twelve rules. The second set … ending at Rule Twenty-one, and only the headings of Rules Nineteen to Twenty-one are given» (Cottingham, translator's preface, WebSearch excerpt, https://www.cambridge.org/core/product/identifier/CBO9780511805042A012/type/BOOK_PART )

OLD:
```
αποτέλεσαν τη βάση για το γνωστότερο έργο του, τον
```
NEW:
```
προετοίμασαν ένα από τα γνωστότερα έργα του, τον
```
Evidence: Softened.

OLD:
```
<h1 style="text-align: justify;"><span style="color: #990000; font-size: large;">Σκοπός του Έργου</span></h1>
```
NEW:
```
<h2 style="text-align: justify;"><span style="color: #990000; font-size: large;">Σκοπός του Έργου</span></h2>
```
Evidence: Second H1 on the page.


## 37 — Langlands
OLD:
```
alt="🔗 Ο Άνθρωπος που Ένωσε τα Μαθηματικά: Robert Langlands"
```
NEW:
```
alt="Ο Robert Langlands μπροστά σε μαυροπίνακα με σχήμα για τη θεωρία Galois και τις αυτομορφικές μορφές"
```
Evidence: Alt text without emoji.

OLD:
```
στη Βρετανική Κολομβία.
```
NEW:
```
στο New Westminster της Βρετανικής Κολομβίας, στον Καναδά.
```
Evidence: «born in New Westminster, British Columbia, Canada, in 1936»: https://en.wikipedia.org/w/index.php?title=Robert_Langlands&action=raw

OLD:
```
«Εάν είστε πρόθυμος να διαβάσετε τον προβληματισμό μου πάνω σε αυτά τα θέματα, θα το εκτιμούσα. Αν όχι, είμαι σίγουρος ότι έχετε το κατάλληλο καλάθι αχρήστων για να πετάξετε την επιστολή μου.»
```
NEW:
```
«Αν είστε πρόθυμος να τη διαβάσετε ως καθαρή εικοτολογία, θα το εκτιμούσα. Αν όχι, είμαι βέβαιος ότι έχετε πρόχειρο ένα καλάθι αχρήστων.»
```
Evidence: «If you are willing to read it as pure speculation I would appreciate that. If not - I am sure you have a waste basket handy»: https://mathshistory.st-andrews.ac.uk/Biographies/Langlands/

OLD:
```
αποκαλύπτοντας τους στενούς δεσμούς
```
NEW:
```
προτείνοντας στενούς δεσμούς
```
Evidence: «it suggested deep links between two areas, number theory and harmonic analysis»: same page. They were conjectures.

OLD:
```
εδώ και πενήντα χρόνια
```
NEW:
```
εδώ και σχεδόν εξήντα χρόνια
```
Evidence: 1967 to 2026: 59 years.

OLD:
```
εργάστηκε στο Princeton και στο Institute for Advanced Study
```
NEW:
```
εργάστηκε στο Princeton, στο Yale και στο Institute for Advanced Study
```
Evidence: «professor at Yale University from 1967 to 1972»: https://en.wikipedia.org/w/index.php?title=Robert_Langlands&action=raw

OLD:
```
το κορυφαίο διεθνές βραβείο μαθηματικών
```
NEW:
```
ένα από τα κορυφαία διεθνή βραβεία μαθηματικών
```
Evidence: The Fields Medal exists too.

OLD:
```
με χρηματικό έπαθλο 630.000 ευρώ
```
NEW:
```
με χρηματικό έπαθλο τότε 6 εκατομμύρια νορβηγικές κορώνες (περίπου 623.000 ευρώ)
```
Evidence: «The Abel Prize carries a cash award of 6 million NOK (about 623,000 Euro)»: https://www.lms.ac.uk/news-entry/20032018-1108/lms-honorary-member-awarded-2018-abel-prize


## 38 — Gauss last entry
OLD:
```
Όταν οι διτετραγωνικές σχέσεις και οι&nbsp;<em data-end="1334" data-start="1321"><b>lemniscatic</b></em>&nbsp;<b>συναρτήσεις</b> άνοιγαν δρόμους στο μέλλον…</em>
```
NEW:
```
Όταν τα διτετραγωνικά κατάλοιπα και οι λημνισκατικές συναρτήσεις άνοιγαν δρόμους στο μέλλον…</em>
```
Evidence: English «lemniscatic» stood in the Greek text; the notion is διτετραγωνικά κατάλοιπα.

OLD:
```
🗓️ Το <strong data-end="491" data-start="483">1814</strong>
```
NEW:
```
Στις <strong>9 Ιουλίου 1814</strong>
```
Evidence: «Entry 146, 9 July 1814 is on page 33» (Klein's edition 1903), https://webspace.science.uu.nl/~oort0109/EigArt-LE.pdf

OLD:
```
<div style="text-align: justify;">Το θέμα;</div><div style="text-align: justify;">👉 <strong data-end="647" data-start="620">Διτετραγωνικά κατάλοιπα</strong> και οι&nbsp;<strong data-end="681" data-start="655"><em data-end="1334" data-start="1321" style="font-weight: 400;"><b>lemniscatic</b></em>&nbsp;συναρτήσεις</strong>.</div><p></p><p data-end="804" data-start="684" style="text-align: justify;">Μπορεί να μην φαίνεται εντυπωσιακό με την πρώτη ματιά, αλλά αυτή η τελευταία καταγραφή σηματοδότησε ένα σημείο καμπής:</p><blockquote data-end="971" data-start="805">
<p data-end="971" data-start="807" style="text-align: justify;">Έβαλε τα θεμέλια για μια πορεία σκέψης που, έναν αιώνα αργότερα, θα οδηγήσει στις περίφημες <strong data-end="926" data-start="899">εικασίες του <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Andr%C3%A9+Weil&amp;bbid=7136655045781905113&amp;bpid=5035366259400447016" target="_blank">André Weil</a></strong>, πυλώνα της σύγχρονης αλγεβρικής γεωμετρίας.</p>
</blockquote>
```
NEW:
```
<p style="text-align: justify;">Είναι η καταχώρηση με αριθμό 146, η τελευταία του ημερολογίου. Συνδέει τα <strong>διτετραγωνικά κατάλοιπα</strong> με τις <strong>λημνισκατικές συναρτήσεις</strong> και γράφτηκε ως εμπειρική παρατήρηση, χωρίς απόδειξη.</p>
<p style="text-align: justify;">Με σημερινή διατύπωση: παίρνουμε έναν πρώτο \(p=a^2+b^2\), με \(b\) άρτιο και \(a-1\equiv b \pmod 4\), και μετράμε τις λύσεις της</p>
\[x^2+y^2+x^2y^2\equiv 1 \pmod p\]
<p style="text-align: justify;">μαζί με τέσσερις λύσεις «στο άπειρο». Ο Gauss πρόβλεψε ότι είναι ακριβώς \((a-1)^2+b^2\). Για \(p=5\) είναι \(a=-1\), \(b=2\) και οι λύσεις 8. Για \(p=17\) είναι \(a=1\), \(b=4\) και οι λύσεις 16.</p>
<blockquote><p style="text-align: justify;">Πολύ αργότερα η σημείωση αυτή διαβάστηκε ως προοίμιο της «υπόθεσης Riemann» για καμπύλες πάνω σε πεπερασμένα σώματα και των <strong>εικασιών του André Weil</strong>.</p></blockquote>
```
Evidence: Statement and p = 5 → 8, p = 17 → 16 in Oort, https://webspace.science.uu.nl/~oort0109/EigArt-LE.pdf : «Suppose … equals (a−1)²+bb»; «the pre-history and a prelude of the Riemann hypothesis in positive characteristic as developed by E. Artin, F. K. Schmidt, Hasse, Deuring, Weil and many others». Python count (solutions + 4) for p = 5, 13, 17, 29, 37, 41 gives 8, 8, 16, 40, 40, 32 = (a−1)²+b² each time. «Laid the foundations» was wrong: Oort calls this «history upside down».

OLD:
```
🔁 Οι λημνισικές συναρτήσεις
```
NEW:
```
🔁 Οι λημνισκατικές συναρτήσεις
```
Evidence: Typo.

OLD:
```
Ο Gauss εξερευνούσε τις&nbsp;<em data-end="1334" data-start="1321"><b>lemniscatic</b></em>&nbsp;συναρτήσεις, που σχετίζονται με το <strong data-end="1389" data-start="1371">μήκος καμπυλών</strong> και <strong data-end="1418" data-start="1394">ακτινικές επεκτάσεις</strong> των ελλειπτικών συναρτήσεων — λειτουργίες που, πολύ αργότερα, θα αποδειχθούν θεμελιώδεις στη μελέτη καμπυλών πάνω από πεπερασμένα σώματα.
```
NEW:
```
Προέρχονται από το μήκος τόξου του λημνίσκου του Bernoulli, δηλαδή από το ολοκλήρωμα \(\int \frac{dt}{\sqrt{1-t^4}}\), όπως το ημίτονο προέρχεται από τον κύκλο και το \(\int \frac{dt}{\sqrt{1-t^2}}\). Το λημνισκατικό ημίτονο και συνημίτονο ικανοποιούν τη σχέση \(\mathrm{sl}^2u+\mathrm{cl}^2u+\mathrm{sl}^2u\,\mathrm{cl}^2u=1\), την ίδια εξίσωση που εμφανίζεται στην παρατήρηση του Gauss.
```
Evidence: The old sentence had no meaning («ακτινικές επεκτάσεις … λειτουργίες»). mpmath (sl u = sn(u | m = −1), cl u = cd(u | m = −1)) at u = 0.3 and 0.9: sl²+cl²+sl²cl² = 1.0 to 20 digits.

OLD:
```
<p data-end="1704" data-start="1595" style="text-align: justify;">Ο <strong data-end="1611" data-start="1597">André Weil</strong>, το 20ό αιώνα, γενικεύει έννοιες όπως το θεώρημα του Riemann στη θεωρία αριθμών, και ενώνει:</p><ul data-end="1749" data-start="1706">
<li data-end="1719" data-start="1706">
<p data-end="1719" data-start="1708"><strong data-end="1719" data-start="1708">Ανάλυση</strong></p>
</li>
<li data-end="1733" data-start="1720">
<p data-end="1733" data-start="1722"><strong data-end="1733" data-start="1722">Άλγεβρα</strong></p>
</li>
<li data-end="1749" data-start="1734">
<p data-end="1749" data-start="1736"><strong data-end="1749" data-start="1736">Γεωμετρία</strong></p>
</li>
</ul><p data-end="2040" data-start="1751" style="text-align: justify;">Χρησιμοποιώντας μεθόδους που βασίζονται, εν μέρει, στις <strong data-end="1869" data-start="1807">σκέψεις του Gauss για&nbsp;<em data-end="1334" data-start="1321" style="font-weight: 400;"><b>lemniscatic</b></em>&nbsp;συναρτήσεις και κατάλοιπα</strong>, ο Weil διατυπώνει το 1940 τις <strong data-end="1918" data-start="1901">εικασίες Weil</strong> – οι οποίες θα οδηγήσουν στην απόδειξη του <strong data-end="2015" data-start="1962">θεμελιώδους θεωρήματος της αριθμητικής γεωμετρίας</strong> από τον Deligne το 1974.</p>
```
NEW:
```
<p style="text-align: justify;">Τον 20ό αιώνα οι μαθηματικοί μελέτησαν συστηματικά πόσες λύσεις έχει μια εξίσωση πάνω σε ένα πεπερασμένο σώμα. Για τις ελλειπτικές καμπύλες, όπως αυτή του Gauss, το γενικό αποτέλεσμα το απέδειξε ο Hasse, και για όλες τις καμπύλες ο André Weil.</p>
<p style="text-align: justify;">Το <strong>1949</strong> ο Weil διατύπωσε τις <strong>εικασίες</strong> που φέρουν το όνομά του, για εξισώσεις με οσεσδήποτε μεταβλητές. Ο ίδιος σχολίασε αργότερα την τελευταία καταχώρηση του Gauss και τη σχέση των διτετραγωνικών καταλοίπων με αυτά τα προβλήματα. Το δυσκολότερο μέρος των εικασιών, το ανάλογο της υπόθεσης Riemann, το απέδειξε ο Pierre Deligne το 1974.</p>
```
Evidence: «proposals by André Weil (1949)», «the analogue of the Riemann hypothesis by Deligne (1974)»: https://en.wikipedia.org/w/index.php?title=Weil_conjectures&action=raw . The post had 1940 and an inexistent «fundamental theorem of arithmetic geometry». «On page 106 of [17] André Weil comments on the Last Entry»; «for elliptic curves [Hasse], generalized by Weil for curves»: https://webspace.science.uu.nl/~oort0109/EigArt-LE.pdf

OLD:
```
📚 Περισσότερα για το θέμα μπορείτε να δείτε στο <a class="cursor-pointer" data-end="2372" data-start="2339" rel="noopener" target="_new">MathDL</a> και σε έργα που μελετούν το «<a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Mathematisches+Tagebuch+Gauss&amp;bbid=7136655045781905113&amp;bpid=5035366259400447016" target="_blank">Mathematisches Tagebuch</a>» του Gauss.
```
NEW:
```
Περισσότερα: <a href="https://webspace.science.uu.nl/~oort0109/EigArt-LE.pdf" target="_blank" rel="noopener">Frans Oort, «Gauss: The Last Entry»</a> (PDF, στα αγγλικά), με το λατινικό κείμενο, παραδείγματα και απόδειξη.
```
Evidence: «MathDL» was an empty link (no href); replaced by the paper used here.


## 40 — Argand
OLD:
```
<div class="separator" style="clear: both; margin-bottom: 20px; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhGrS7fCQGh5mwFzFjOVr-0wqyFHMc22xAFFS6mVUTzGP2EXNDTWU6d2jD0kbmO82YXF2N5-vRGV7TWHxHrYXwKTZONH7Q7DsltP06zkjHn1DutP3LO22tTRBpe_epfy0oN3vpWiwPmdmsMCBIYf-1tX5xPGYjHYAjvxfq3YUNUNWCAD5DmggFY7u55IFs/s1280/image%20(8).jpg" style="margin-left: 1em; margin-right: 1em;"><img alt="Ιστορικό κολάζ σε παλαιωμένο περγαμηνόχαρτο: πάνω αριστερά, οβάλ χρυσό πλαίσιο με κλασικό πορτρέτο του Jean-Robert Argand (ηλικιωμένος άνδρας με αραιά γκρίζα μαλλιά, ψηλό μέτωπο, σοβαρή έκφραση, σκούρο ψηλογιακά ένδυμα του 18ου/19ου αιώνα)· κάτω δεξιά, ο πρωτότυπος χειρόγραφος μαθηματικός τύπος του Argand για τους αριθμούς Stirling δεύτερου είδους" border="0" data-original-height="720" data-original-width="1280" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhGrS7fCQGh5mwFzFjOVr-0wqyFHMc22xAFFS6mVUTzGP2EXNDTWU6d2jD0kbmO82YXF2N5-vRGV7TWHxHrYXwKTZONH7Q7DsltP06zkjHn1DutP3LO22tTRBpe_epfy0oN3vpWiwPmdmsMCBIYf-1tX5xPGYjHYAjvxfq3YUNUNWCAD5DmggFY7u55IFs/s1600/image%20(8).jpg" style="height: auto; max-width: 100%;" /></a>
</div>
```
NEW:
```

```
Evidence: AI-made picture: no portrait of Argand is known to the sources (even his first name is doubtful, https://mathshistory.st-andrews.ac.uk/Biographies/Argand/), so the old man in the frame is invented; the formula has a wrong last denominator («(p−2)/2», in the original (D), p. 26, it is (p−2)/3) and is not the formula of the numbers S(c,p). The correct formulas are typed in the text below.

OLD:
```
Το πιο εκπληκτικό: <strong>
```
NEW:
```
Το παράδοξο είναι ότι <strong>
```
Evidence: Tone.

OLD:
```
Σύμφωνα με τη «στάνταρ» βιογραφία
```
NEW:
```
Σύμφωνα με την καθιερωμένη βιογραφία
```
Evidence: Style.

OLD:
```
Το 1806, ο Argand δημοσίευσε ιδιωτικά, <strong>
```
NEW:
```
Το 1806 ή λίγο αργότερα, ο Argand κυκλοφόρησε ιδιωτικά σε ελάχιστα αντίτυπα, <strong>
```
Evidence: «All that is certain is Argand's own statement that he privately distributed a very small number of copies some time between 1806 and 1813», https://mathshistory.st-andrews.ac.uk/Biographies/Argand/

OLD:
```
Ένα αντίγραφο έφτασε στα χέρια του μαθηματικού <strong>Adrien-Marie Legendre</strong>, ο οποίος το προώθησε στον <strong>François Français</strong>· κανείς τους δεν γνώριζε την ταυτότητα του συγγραφέα.
```
NEW:
```
Ο <strong>Adrien-Marie Legendre</strong> έγραψε ότι του το έφερε να το διαβάσει ένας «νεαρός», και περιέγραψε τις ιδέες του σε γράμμα προς τον <strong>François Français</strong> το 1806. Κανείς από τους δύο δεν γνώριζε το όνομα του συγγραφέα.
```
Evidence: Legendre's letter of 2 November 1806: «Recently I saw a young man who asked me to read a work he had done on imaginary numbers»; «neither knew the identity of the author», https://mathshistory.st-andrews.ac.uk/Biographies/Argand/

OLD:
```
βρήκε το βιβλιαράκι ανάμεσα στα χαρτιά του.
```
NEW:
```
βρήκε τις ιδέες αυτές στο γράμμα του Legendre, ανάμεσα στα χαρτιά του.
```
Evidence: Jacques Français himself: «I found them in a letter from M Legendre to my late brother», https://mathshistory.st-andrews.ac.uk/Biographies/Argand/

OLD:
```
Μια απόδειξη που ξεπέρασε τον Gauss σε πληρότητα
```
NEW:
```
Η απόδειξη του Θεμελιώδους Θεωρήματος της Άλγεβρας
```
Evidence: Overstated: MacTutor calls the proof «a beautiful proof (with small gaps)».

OLD:
```
όπου έδωσε την <strong>πρώτη πλήρη και αυστηρή απόδειξη</strong> του
```
NEW:
```
όπου ξαναέδωσε, βελτιωμένη, μια απόδειξη που είχε δημοσιεύσει ήδη στο έργο του 1806 και θεωρείται συχνά η <strong>πρώτη αυστηρή απόδειξη</strong> (με μικρά κενά, κατά το MacTutor) του
```
Evidence: «He gave a beautiful proof (with small gaps) of the fundamental theorem of algebra in his work of 1806, and again … in 1813», https://mathshistory.st-andrews.ac.uk/Biographies/Argand/ ; «The first rigorous proof was published by Argand … in 1806 (and revisited in 1813)», https://en.wikipedia.org/w/index.php?title=Fundamental_theorem_of_algebra&action=raw

OLD:
```
Ήταν μάλιστα η πρώτη απόδειξη που γενίκευε το θεώρημα ώστε να καλύπτει και πολυώνυμα με <strong>μιγαδικούς συντελεστές</strong>, όχι μόνο πραγματικούς — κάτι που οι προηγούμενες αποδείξεις, συμπεριλαμβανομένων αυτών του ίδιου του Gauss, δεν είχαν καλύψει πλήρως.
```
NEW:
```
Ήταν μάλιστα ο πρώτος που διατύπωσε το θεώρημα και για πολυώνυμα με <strong>μιγαδικούς συντελεστές</strong>, όχι μόνο πραγματικούς.
```
Evidence: «Certainly Argand was the first to state the theorem in the case where the coefficients were complex numbers», https://mathshistory.st-andrews.ac.uk/Biographies/Argand/

OLD:
```
ο Δανός γεωδέτης <strong>Caspar Wessel</strong> είχε δημοσιεύσει σχεδόν πανομοιότυπη ιδέα ήδη το 1799
```
NEW:
```
ο Νορβηγός, εγκατεστημένος στη Δανία, τοπογράφος <strong>Caspar Wessel</strong> είχε παρουσιάσει την ίδια βασική ιδέα το 1797 στη Βασιλική Ακαδημία της Δανίας (δημοσιεύτηκε το 1799)
```
Evidence: «Caspar Wessel, a Norwegian», https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/argand-jean-robert ; «submitted a paper to a meeting of the Royal Danish Academy of Sciences on 10 March 1797. The paper was published in 1799», https://mathshistory.st-andrews.ac.uk/Biographies/Argand/

OLD:
```
Ανακάλυψε αρκετούς τύπους για τους
```
NEW:
```
Σε <a href="http://www.numdam.org/item/AMPA_1815-1816__6__21_1/" target="_blank" rel="noopener">άρθρο του στα Annales του Gergonne (τόμος 6, 1815–1816)</a> έδωσε πίνακα και τύπο για τους
```
Evidence: The article: Argand, «Solution du problème de combinaisons proposé à la page 328 du V.e volume de ce recueil», p. 21–27, http://www.numdam.org/item/AMPA_1815-1816__6__21_1/ ; table of Z(c,p) on p. 23 with 1, 7, 6, 1 for c = 4.

OLD:
```
<p>Ο ρητός τύπος που εμφανίζεται στο χειρόγραφό του (και φαίνεται στην εικόνα) είναι ισοδύναμος με τη γνωστή σήμερα κλειστή έκφραση:</p>
```
NEW:
```
<p>Τον βρήκε «με επαγωγή», παρατηρώντας τον πίνακα, και μετά τον επαλήθευσε. Με σημερινό συμβολισμό είναι η γνωστή κλειστή έκφραση:</p>
```
Evidence: Formula (B), p. 24: Z(c,p) = 1/(1·2·3…p) {p^c − p/1 (p−1)^c + p/1·(p−1)/2 (p−2)^c − …}, «par une induction assez facile», http://www.numdam.org/item/AMPA_1815-1816__6__21_1/

OLD:
```
να χωριστεί ένα σύνολο 4 στοιχείων σε 2 μη κενά υποσύνολα. Αυτό το κομμάτι
```
NEW:
```
να χωριστεί ένα σύνολο 4 στοιχείων σε 2 μη κενά υποσύνολα.</p>
<p>Στο ίδιο άρθρο ο Argand απάντησε και στην ερώτηση όταν επιτρέπονται κενά μέρη. Το πλήθος είναι τότε το άθροισμα</p>
\[ Y(c,p)=\sum_{k=1}^{p} S(c,k) \]
<p>και το έγραψε ως</p>
\[ Y(c,p)=\frac{1}{p!}\sum_{j=0}^{p} D_j\binom{p}{j}(p-j)^c \]
<p>με συντελεστές \(D_j\) διαδοχικά 1, 0, 1, 2, 9, 44, 265, …, τους αριθμούς που σήμερα λέμε υποπαραγοντικά (μεταθέσεις χωρίς σταθερό σημείο). Για 4 αντικείμενα και 2 μέρη βγαίνει \(Y(4,2)=8\): οι 7 παραπάνω τρόποι και ένας με κενό μέρος.</p>
<p>Αυτό το κομμάτι
```
Evidence: Formulas (C), (D), (E), p. 24–26: «les coefficiens 0, 1, 2, 9, 44, 265, …», a_n = n·a_{n−1} + (−1)^n; table of Y: Y(4,2) = 8. Python: 1/p! Σ D_j C(p,j)(p−j)^c = Σ_{k≤p} S(c,k) for all c, p from 1 to 7; S(4,2) = 7, Y(4,2) = 8. http://www.numdam.org/item/AMPA_1815-1816__6__21_1/


## 41 — de Moivre
OLD:
```
alt="Abraham de Moivre: Ο μαθηματικός που πρόβλεψε τον θάνατό του με αριθμούς"
```
NEW:
```
alt="Πορτρέτο του Abraham de Moivre, έργο του Joseph Highmore"
```
Evidence: File name of the picture: Abraham_de_Moivre_by_Joseph_Highmore.jpg.

OLD:
```
η πιο εντυπωσιακή του συμβολή ίσως να ήταν η εφαρμογή των μαθηματικών στην πρόβλεψη του ανθρώπινου βίου — ακόμα και του δικού του.
```
NEW:
```
μια από τις πιο πρακτικές συμβολές του ήταν ένας απλός μαθηματικός νόμος για τη διάρκεια της ανθρώπινης ζωής.
```
Evidence: The post claimed that he predicted his death with mortality tables; no source says so.

OLD:
```
το 1712 δημοσίευσε ένα από τα πρώτα συστηματικά έργα για τη μέτρηση της διάρκειας ζωής και τον υπολογισμό των πιθανοτήτων επιβίωσης.
```
NEW:
```
το 1725 τύπωσε το <em>Annuities upon Lives</em>, ένα από τα πρώτα συστηματικά έργα για τις ισόβιες προσόδους και τις πιθανότητες επιβίωσης.
```
Evidence: The first edition is of 1725 (Maty wrote 1724; the editors' note gives 1725): https://arxiv.org/pdf/0708.3965

OLD:
```
Το μοντέλο θνησιμότητας και η πρόβλεψη του θανάτου
```
NEW:
```
Το μοντέλο θνησιμότητας
```
Evidence: Heading follows the corrected text.

OLD:
```
έναν τομέα πρωτοποριακό για την εποχή: την πρόβλεψη της διάρκειας ζωής των ανθρώπων. Βασίστηκε σε πίνακες θνησιμότητας που έδειχναν την πιθανότητα θανάτου σε κάθε ηλικία, ένα εργαλείο που άρχιζε τότε να χρησιμοποιείται κυρίως από ασφαλιστικές εταιρείες.
```
NEW:
```
έναν τομέα νέο για την εποχή: τη διάρκεια ζωής των ανθρώπων. Βασίστηκε στον πίνακα θνησιμότητας που είχε δημοσιεύσει το 1693 ο φίλος του Edmond Halley, από πέντε χρόνια στοιχείων της πόλης Μπρεσλάου (σημερινό Βρότσλαβ).
```
Evidence: «mortality tables, based on five years of data, for the city of Breslau which he published in 1693 … His contribution, based mostly on Halley's data», https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/

OLD:
```
Μάλιστα, ο ίδιος ο ντε Μουάβρ χρησιμοποίησε αυτές τις μεθόδους για να εκτιμήσει τον δικό του χρόνο ζωής, καταλήγοντας σε μια πρόβλεψη που αποδείχτηκε εντυπωσιακά ακριβής.
```
NEW:
```
Παρατήρησε ότι από τα 12 ως τα 86 χρόνια οι θάνατοι κατανέμονται σχεδόν ισόποσα στις ηλικίες: από 74 δωδεκάχρονους πεθαίνει περίπου ένας κάθε χρόνο. Αν λοιπόν κάποιος είναι \(x\) ετών, η πιθανότητα να ζήσει ακόμη \(t\) χρόνια είναι περίπου \(1-\frac{t}{86-x}\) και ο μέσος χρόνος που του απομένει \(\frac{86-x}{2}\). Για έναν πενηντάρη της εποχής: 18 χρόνια κατά μέσο όρο και πιθανότητα \(\frac{26}{36}\approx 0{,}72\) να φτάσει τα 60. Ο ίδιος το θεωρούσε χρήσιμη υπόθεση για υπολογισμούς, όχι ακριβή νόμο.
```
Evidence: «The first term of this progression may be set at age 12, and the last one at age 86. Of 74 adolescents of the former age, one must die every year»: https://arxiv.org/pdf/0708.3965 ; «De Moivre himself did not consider his law (he called it a hypothesis) to be a true description»: https://en.wikipedia.org/wiki/De_Moivre%27s_law (WebSearch excerpt). Python: (86-50)/2 = 18, 26/36 = 0.7222.

OLD:
```
Ουσιαστικά, το μοντέλο βασίζεται σε δύο βασικές έννοιες:
```
NEW:
```
Οι σημερινοί πίνακες θνησιμότητας χρησιμοποιούν δύο βασικές έννοιες:
```
Evidence: The notation q_x, p_x is modern, not de Moivre's.

OLD:
```
Χρησιμοποιώντας αυτούς τους πίνακες, ο ντε Μουάβρ υπολόγιζε την πιθανότητα να ζήσει κάποιος έως μια συγκεκριμένη ηλικία, πολλαπλασιάζοντας
```
NEW:
```
Η πιθανότητα να ζήσει κάποιος έως μια συγκεκριμένη ηλικία βρίσκεται πολλαπλασιάζοντας
```
Evidence: Same: de Moivre used the straight line instead of such products.

OLD:
```
Με αυτό τον τρόπο μπορούσε να εκτιμήσει το
```
NEW:
```
Έτσι εκτιμάται το
```
Evidence: Same.

OLD:
```
είχε ακόμα να ζήσει ένα άτομο σε συγκεκριμένη ηλικία.
```
NEW:
```
έχει ακόμα να ζήσει ένα άτομο σε συγκεκριμένη ηλικία.
```
Evidence: Same.

OLD:
```
αποτέλεσε τη βάση για τη σύγχρονη αναλυτική μελέτη
```
NEW:
```
ανήκει στα θεμέλια της σύγχρονης αναλυτικής μελέτης
```
Evidence: Softened: Graunt, de Witt and Halley came before.

OLD:
```
Μέσα από τα μαθηματικά μοντέλα θνησιμότητας που ανέπτυξε, κατάφερε να προβλέψει με εντυπωσιακή ακρίβεια τον δικό του θάνατο, δημιουργώντας ένα σπουδαίο έργο που ακόμα επηρεάζει πολλούς τομείς της επιστήμης και της ζωής μας.
```
NEW:
```
Λέγεται ότι προέβλεψε και την ημέρα του θανάτου του, παρατηρώντας ότι κοιμόταν κάθε μέρα 15 λεπτά περισσότερο. Ο φίλος και βιογράφος του Matthew Maty δεν αναφέρει τέτοια πρόβλεψη. Γράφει μόνο ότι στα τελευταία του κοιμόταν ως και είκοσι ώρες την ημέρα και ότι πέθανε στον ύπνο του στις 27 Νοεμβρίου 1754. Ήταν 87 ετών, δηλαδή είχε ήδη ξεπεράσει το όριο των 86 του δικού του νόμου. Περισσότερα για τον θρύλο: <a href="https://www.eisatopon.gr/2026/08/blog-post_123.html">Ο μαθηματικός που υπολόγισε την ημερομηνία του θανάτου του</a>.
```
Evidence: «Although he came to need twenty hours sleep …»; «After being confined to bed for seven or eight days, he died in his sleep on November 27, 1754»: Maty's biography, annotated by Bellhouse and Genest, https://arxiv.org/pdf/0708.3965 (the text has no prediction). «It is a common claim that…»: https://en.wikipedia.org/w/index.php?title=Abraham_de_Moivre&action=raw . Born 26 May 1667: 87 years old.


## 42 — fireflies
OLD:
```
ολόκληρη η αποικία να αναβοσβήνει
```
NEW:
```
ολόκληρο το σμήνος να αναβοσβήνει
```
Evidence: Fireflies do not form colonies.

OLD:
```
Αυτά τα φαινόμενα μπορούν να περιγραφούν με <strong data-end="1248" data-start="1211">διαφορικές εξισώσεις συγχρονισμού</strong>, ένα πεδίο των μαθηματικών που μελετά την αλληλεπίδραση πολλών περιοδικών συστημάτων.
```
NEW:
```
Οι μαθηματικοί περιγράφουν τον συγχρονισμό με μοντέλα <strong>συζευγμένων ταλαντωτών</strong>. Στο μοντέλο του Kuramoto κάθε ταλαντωτής έχει φάση \(\theta_i\) και δικό του ρυθμό \(\omega_i\), και έλκεται από τη φάση των άλλων:</p>
\[\frac{d\theta_i}{dt}=\omega_i+\frac{K}{N}\sum_{j=1}^{N}\sin(\theta_j-\theta_i)\]
<p>Όταν η σύζευξη \(K\) ξεπεράσει μια κρίσιμη τιμή, ένα μέρος των ταλαντωτών αρχίζει να κινείται μαζί. Για τις πυγολαμπίδες, που επικοινωνούν με στιγμιαίες λάμψεις, οι Renato Mirollo και Steven Strogatz απέδειξαν το 1990 ότι στο απλό τους μοντέλο, όπου όλοι οι ταλαντωτές είναι όμοιοι και βλέπουν όλους τους άλλους, ο συγχρονισμός έρχεται σχεδόν από κάθε αρχική κατάσταση. Τα κοπάδια ψαριών και τα σμήνη πουλιών περιγράφονται με άλλα, συγγενικά μοντέλα συλλογικής κίνησης.
```
Evidence: Kuramoto equation: https://en.wikipedia.org/w/index.php?title=Kuramoto_model&action=raw ; Mirollo & Strogatz, «Synchronization of Pulse-Coupled Biological Oscillators», SIAM J. Appl. Math. 50 (1990) 1645–1662, https://sites.me.ucsb.edu/~mjfield/research/networks/sync/index_files/mirollo-strogatz.pdf ; Quanta: they «proved that a very simple set of firefly-like oscillators would almost always synchronize». The old sentence promised mathematics and gave none.


## 43 — Volterra fish
OLD:
```
, ο οποίος ήταν και γαμπρός του.
```
NEW:
```
, ο οποίος έγινε και γαμπρός του.
```
Evidence: «In 1926 he married Luisa Volterra»: https://en.wikipedia.org/w/index.php?title=Umberto_D%27Ancona&action=raw

OLD:
```
Ο D'Ancona μελετούσε στατιστικά δεδομένα σχετικά με τις μεταβολές στη σύνθεση των αλιευμάτων της Αδριατικής και αναζητούσε έναν μαθηματικό τρόπο για να ερμηνεύσει αυτές τις διακυμάνσεις σε σχέση με την αλιευτική δραστηριότητα.
```
NEW:
```
Ο D'Ancona είχε στατιστικά στοιχεία των ετών 1905–1923 από τις ψαραγορές της Τεργέστης, του Φιούμε (σημερινή Ριέκα) και της Βενετίας. Γύρω στα χρόνια του πολέμου, όταν η αλιεία είχε περιοριστεί, το ποσοστό των αρπακτικών ψαριών (κυρίως σελαχιών) είχε αυξηθεί. Ζητούσε μια μαθηματική εξήγηση.
```
Evidence: «the percentage of predatory fish (Selachians) caught in three Italian ports, Trieste, Fiume and Venice, during the period 1905-1923 … during the period 1915-1920, when fishing was less intense because of the war, there had been a relative increase in the Selachians»: https://arxiv.org/pdf/1808.05117

OLD:
```
Στη δεκαετία του 1920 συνέβαλε στην ίδρυση του
```
NEW:
```
Το 1923 συνέβαλε στην ίδρυση και έγινε ο πρώτος πρόεδρος του
```
Evidence: Royal decree 18 November 1923, Volterra first president: https://acs.cultura.gov.it/1923-2023100-anni-di-cnr/ (WebSearch excerpt).

OLD:
```
<h3 style="color: #39758d;">📊 Ένα από τα πρώτα μοντέλα δυναμικής πληθυσμών</h3>
```
NEW:
```
<h3 style="margin-top:28px;">🧮 Οι εξισώσεις και η απάντηση στον D'Ancona</h3>
<p>Αν \(x\) είναι τα θηράματα και \(y\) οι θηρευτές, με θετικές σταθερές \(\alpha,\beta,\gamma,\delta\), το μοντέλο γράφεται</p>
\[\begin{aligned}\frac{dx}{dt}&=\alpha x-\beta xy\\ \frac{dy}{dt}&=\delta xy-\gamma y\end{aligned}\]
<p>Ο Volterra έδειξε ότι σε έναν πλήρη κύκλο ο μέσος αριθμός των θηραμάτων είναι \(\gamma/\delta\) και των θηρευτών \(\alpha/\beta\), όποιοι και αν ήταν οι αρχικοί πληθυσμοί. Αν τώρα ψαρεύουμε και τα δύο είδη με ένταση \(\varepsilon\) (μικρότερη από \(\alpha\)), το \(\alpha\) γίνεται \(\alpha-\varepsilon\) και το \(\gamma\) γίνεται \(\gamma+\varepsilon\). Οι μέσοι όροι γίνονται</p>
\[\bar x=\frac{\gamma+\varepsilon}{\delta},\qquad \bar y=\frac{\alpha-\varepsilon}{\beta}\]
<p>Η αλιεία λοιπόν ευνοεί τα θηράματα και μειώνει τους θηρευτές. Όταν στον πόλεμο η αλιεία λιγόστεψε, έγινε το αντίθετο: αυξήθηκε το ποσοστό των αρπακτικών, όπως ακριβώς έδειχναν οι αγορές.</p>
<h3 style="color: #39758d;">📊 Ένα από τα πρώτα μοντέλα δυναμικής πληθυσμών</h3>
```
Evidence: The post asked how the change of fishing explains the data and never answered; the equations are those of the picture. Law of the perturbation of the means in https://arxiv.org/pdf/1808.05117 (sections 1.4 and 4). sympy/numerical check: ar5B_lv.py, means over one period equal γ/δ and α/β with and without ε.


## 44 — Lotka–Volterra
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgwoGZPaomzkwXB0juuCerEdYip9yktGSc7N0Qn2GtBpqKfGk_NDolN3X_SUr73EJe36wT_4Xwzuuvu6NVuFiLP2d3eGjHWnT-GD1FLa5c2Ja9UyWH5LBUQiHkXMkl3sgplmI4zPKaffoTgiYlDEb5DBFW9buHpx-jy14bjmlV-EYodUJfEWk0HfGezBK8/s1020/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="980" data-original-width="1020" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgwoGZPaomzkwXB0juuCerEdYip9yktGSc7N0Qn2GtBpqKfGk_NDolN3X_SUr73EJe36wT_4Xwzuuvu6NVuFiLP2d3eGjHWnT-GD1FLa5c2Ja9UyWH5LBUQiHkXMkl3sgplmI4zPKaffoTgiYlDEb5DBFW9buHpx-jy14bjmlV-EYodUJfEWk0HfGezBK8/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" alt="🌱 Μαθηματική Οικολογία: Ο Ρυθμικός Χορός της Ζωής"/></a></div>
```
NEW:
```
<div style="margin:20px auto;max-width:520px;"><svg aria-label="Δύο περιοδικές καμπύλες στον χρόνο: πρώτα κορυφώνονται τα θηράματα και λίγο αργότερα οι θηρευτές." role="img" style="display:block;height:auto;max-width:100%;width:100%;" viewBox="0 0 400 290" xmlns="http://www.w3.org/2000/svg">
<rect width="400" height="290" rx="10" fill="#f5f7f9"></rect>
<g stroke="#455a64" stroke-width="1.5"><line x1="40" y1="230" x2="385" y2="230"></line><line x1="40" y1="230" x2="40" y2="22"></line></g>
<polyline points="40,60 44,64 48,74 53,91 57,112 61,132 65,149 69,164 74,175 78,182 82,188 86,192 90,194 95,195 99,195 103,195 107,194 111,192 116,189 120,185 124,181 128,176 132,170 137,162 141,154 145,145 149,134 153,122 158,109 162,96 166,83 170,72 174,63 179,60 183,63 187,74 191,91 195,111 200,131 204,149 208,163 212,174 216,182 221,188 225,192 229,194 233,195 237,195 242,195 246,194 250,192 254,189 258,186 263,181 267,176 271,170 275,163 279,154 284,145 288,134 292,123 296,110 300,97 305,84 309,72 313,64 317,60 321,63 326,73 330,90 334,110 338,130 342,148 347,163 351,174 355,182 359,188 363,191 368,194 372,195 376,195" fill="none" stroke="#1f5f8b" stroke-width="3"></polyline>
<polyline points="40,145 44,126 48,106 53,86 57,71 61,62 65,60 69,65 74,74 78,86 82,99 86,112 90,125 95,136 99,147 103,156 107,164 111,171 116,177 120,182 124,186 128,190 132,192 137,194 141,195 145,195 149,195 153,194 158,191 162,187 166,181 170,172 174,161 179,146 183,127 187,107 191,87 195,71 200,62 204,60 208,65 212,74 216,85 221,98 225,112 229,124 233,136 237,146 242,156 246,164 250,171 254,177 258,182 263,186 267,189 271,192 275,194 279,195 284,195 288,195 292,194 296,191 300,187 305,181 309,173 313,161 317,146 321,128 326,108 330,88 334,72 338,62 342,60 347,64 351,73 355,85 359,98 363,111 368,124 372,135 376,146" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="7 4"></polyline>
<g font-family="Arial,sans-serif" font-size="16" fill="#263238"><text x="48" y="20">πληθυσμός</text><text x="335" y="250">χρόνος</text><line x1="60" y1="269" x2="90" y2="269" stroke="#1f5f8b" stroke-width="3"></line><text x="98" y="274">θηράματα x</text><line x1="215" y1="269" x2="245" y2="269" stroke="#c0392b" stroke-width="3" stroke-dasharray="7 4"></line><text x="253" y="274">θηρευτές y</text></g>
</svg></div><p style="font-size:15px;text-align:center;">Λύση του συστήματος Lotka–Volterra με A = B = C = D = 1 και αρχικές τιμές x = 2, y = 1.</p>
```
Evidence: The AI poster has garbled labels («Weif Population», «Rakitit Popslation») and meaningless formulas, and shows an inward spiral, while the orbits of the system are closed. New curves computed with Runge–Kutta 4 (step 0.01, t from 0 to 16, largest value 2.000).

OLD:
```
<table border="1" cellpadding="8">
<tbody><tr><th>Σχέση</th>
```
NEW:
```
<div style="max-width:100%;overflow-x:auto;"><table border="1" cellpadding="8">
<tbody><tr><th>Σχέση</th>
```
Evidence: At 390 px the four-column table pushed the whole page to 578 px (Chromium); it now scrolls inside its own box.

OLD:
```
<td>Βακτήρια σε δοχείο.</td></tr>
</tbody></table>
```
NEW:
```
<td>Βακτήρια σε δοχείο.</td></tr>
</tbody></table></div>
```
Evidence: Closes the box.

OLD:
```
Κατά τις αρχές του 20ού αιώνα, οι μαθηματικοί <strong>Vito Volterra</strong> και <strong>Alfred Lotka</strong>
```
NEW:
```
Τη δεκαετία του 1920 ο βιομαθηματικός <strong>Alfred Lotka</strong> (1925) και ο μαθηματικός <strong>Vito Volterra</strong> (1926)
```
Evidence: «in 1925 he used the equations to analyse predator–prey interactions … The same set of equations was published in 1926 by Vito Volterra»: https://en.wikipedia.org/w/index.php?title=Lotka%E2%80%93Volterra_equations&action=raw

OLD:
```
ανέπτυξαν ανεξάρτητα το πρώτο επιτυχημένο μοντέλο που περιγράφει
```
NEW:
```
ανέπτυξαν ανεξάρτητα το κλασικό μοντέλο που περιγράφει
```
Evidence: Softened.

OLD:
```
που υπακούει σε αυστηρούς
μαθηματικούς κανόνες.
```
NEW:
```
που μπορούμε
να περιγράψουμε με μαθηματικά.
```
Evidence: Overstated.

OLD:
```
Αυτός ο «χορός ισορροπίας» παρατηρήθηκε ιστορικά στους πληθυσμούς του καναδικού 
<strong>λύγκα</strong> και του <strong>λαγού με χιονοπέδιλα</strong>.
```
NEW:
```
Ανάλογες αυξομειώσεις φαίνονται στα αρχεία γουναρικών της Hudson's Bay Company για τον <strong>λύγκα</strong> του Καναδά και τον <strong>χιονοπόδαρο λαγό</strong> (snowshoe hare), αν και εκεί δρουν και άλλοι παράγοντες.
```
Evidence: «the lynx and snowshoe hare data of the Hudson's Bay Company»: same page (with Gilpin 1973, «Do hares eat lynx?», on the limits of the comparison). «Λαγός με χιονοπέδιλα» is a literal machine translation.

OLD:
```
αποκαλύπτει ότι η ζωή, σε όλα τα επίπεδα,
είναι ένα <strong>σύστημα διαφορικών εξισώσεων</strong> σε συνεχή εξέλιξη — ένας χορός ισορροπίας ανάμεσα στις δυνάμεις της φύσης.
```
NEW:
```
δείχνει ότι και η σχέση ανάμεσα σε ζωντανά είδη μπορεί να περιγραφεί με <strong>διαφορικές εξισώσεις</strong>, απλουστευτικά αλλά διαφωτιστικά.
```
Evidence: «Life at all levels is a system of differential equations» is not a fact.


## 45 — ALAN
OLD:
```
το skyglow και οι έντονες
```
NEW:
```
η ουράνια λάμψη (skyglow) πάνω από τις πόλεις και οι έντονες
```
Evidence: Greek term.

OLD:
```
χρονοδιακόπτες, dimming και αισθητήρες
```
NEW:
```
χρονοδιακόπτες, ρύθμιση της έντασης και αισθητήρες
```
Evidence: Greek term.

OLD:
```
, ενώ για ένα ιδιαίτερα φιλικό προς τη νύχτα οικιακό περιβάλλον προτείνει ακόμη θερμότερες επιλογές, περίπου <strong>2700 K ή χαμηλότερα</strong>.
```
NEW:
```
. Για κατοικίες προτείνονται συχνά ακόμη θερμότερες επιλογές, περίπου <strong>2700 K ή χαμηλότερα</strong>.
```
Evidence: 3000 K: DarkSky certification standard, https://darksky.org/what-we-do/advancing-responsible-outdoor-lighting/our-positions/ (WebSearch excerpt). The 2700 K for homes was found only on third-party guides, not on darksky.org, so it is no longer attributed to DarkSky.

OLD:
```
(Group 2A).
```
NEW:
```
(Group 2A, αξιολόγηση του 2019).
```
Evidence: IARC Monographs vol. 124, June 2019, https://www.ncbi.nlm.nih.gov/books/NBK568195/


## 46 — sleep of mathematicians
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiGEFDmgv0G_6q_Dd-CNI6dz6DvqiKDFeubL7a5hADH28kzjeAlr5hDq1lmEHO1inUkEdMma4Xc9iAYc6-w_L0fO51i6F2-uE6OnsRADjNWfq9p8hVzYCzhEgDez9HHZWk3v1usnlQJ7cMy5WwPMc-9kHPZUiADAZguz3FzMbhgeEammRvZR89tfY2zgKc/s927/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-10-08%20091450.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:560px;max-width:100%;" border="0" data-original-height="492" data-original-width="927" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiGEFDmgv0G_6q_Dd-CNI6dz6DvqiKDFeubL7a5hADH28kzjeAlr5hDq1lmEHO1inUkEdMma4Xc9iAYc6-w_L0fO51i6F2-uE6OnsRADjNWfq9p8hVzYCzhEgDez9HHZWk3v1usnlQJ7cMy5WwPMc-9kHPZUiADAZguz3FzMbhgeEammRvZR89tfY2zgKc/s1600/%CE%A3%CF%84%CE%B9%CE%B3%CE%BC%CE%B9%CF%8C%CF%84%CF%85%CF%80%CE%BF%20%CE%BF%CE%B8%CF%8C%CE%BD%CE%B7%CF%82%202025-10-08%20091450.png" /></a></div>
```
NEW:
```

```
Evidence: AI picture with nonsense on the blackboard («E = 2mc²», «Σ sA¹L−1», «ABB/2»).

OLD:
```
μπορούσε να μείνει ξύπνιος για μέρες, απορροφημένος από τους λογισμούς του για τη βαρύτητα και το φως.
```
NEW:
```
σπάνια πλάγιαζε πριν από τις δύο ή τρεις τη νύχτα, όπως θυμόταν ο βοηθός του Humphrey Newton, και κοιμόταν γύρω στις τέσσερις με πέντε ώρες.
```
Evidence: Testimony of Humphrey Newton for the years of the Principia: «rarely went to bed until two or three in the morning … rose at five or six»; «about four or five a night», https://thecopyjohn.com/isaac-newton-daily-routine/ (WebSearch excerpts). «Awake for days» has no source.

OLD:
```
<li data-end="958" data-start="859">
<p data-end="958" data-start="861"><strong data-end="885" data-start="861">Carl Friedrich Gauss</strong> εργαζόταν συχνά ως αργά τη νύχτα, όταν η ησυχία βοηθούσε τη σκέψη του.</p>
</li>
```
NEW:
```

```
Evidence: No source found for Gauss working late at night; searched «Gauss sleep habits», MacTutor.

OLD:
```
πίστευε ότι έβλεπε μαθηματικούς τύπους στα όνειρά του, αλλά η έλλειψη ύπνου κατέβαλε την υγεία του.
```
NEW:
```
έλεγε ότι έβλεπε μαθηματικούς τύπους στα όνειρά του. Για εκείνον, δηλαδή, ο ύπνος ήταν μέρος της δουλειάς.
```
Evidence: «While asleep … That hand wrote a number of elliptic integrals. They stuck to my mind. As soon as I woke up, I committed them to writing.» His illness is attributed to hepatic amoebiasis, not to lack of sleep: https://en.wikipedia.org/w/index.php?title=Srinivasa_Ramanujan&action=raw

OLD:
```
ζούσε κυριολεκτικά με καφέ και αμφεταμίνες.
```
NEW:
```
έπινε πολύ καφέ και μετά το 1971 έπαιρνε αμφεταμίνες, παρά την ανησυχία των φίλων του.
```
Evidence: «After his mother's death in 1971 he started taking antidepressants and amphetamines, despite the concern of his friends»; «Erdős drank copious quantities» of coffee: https://en.wikipedia.org/w/index.php?title=Paul_Erd%C5%91s&action=raw

OLD:
```
Η ιστορία έχει εντυπωθεί με τις “ρομαντικές” φιγούρες της ιδιοφυΐας που δεν ξεκουράζεται ποτέ, αλλά η επιστήμη σήμερα δείχνει πως αυτός ο τρόπος ζωής είναι <strong data-end="1414" data-start="1378">επιβλαβής για τη δημιουργικότητα</strong>.
```
NEW:
```
Δεν βρήκαμε έρευνα που να συγκρίνει τον ύπνο των μαθηματικών με τον ύπνο άλλων επαγγελμάτων, άρα η φράση του καθηγητή μένει ανέκδοτο. Υπάρχουν όμως μελέτες για το τι προσφέρει ο ύπνος στη σκέψη.
```
Evidence: The title question was not answered; a search for studies on the sleep hours of mathematicians found none.

OLD:
```
Αρκετές μελέτες δείχνουν ότι <strong data-end="1900" data-start="1877">η επαρκής ξεκούραση</strong> αυξάνει τις πιθανότητες να βρεις λύση σε δύσκολα προβλήματα, ειδικά σε αφηρημένα πεδία όπως τα Μαθηματικά.
```
NEW:
```
Σε ένα γνωστό πείραμα (Wagner και συνεργάτες, <em>Nature</em>, 2004) οι συμμετέχοντες έλυναν αριθμητικές ασκήσεις που έκρυβαν έναν συντομότερο κανόνα. Μετά από οκτώ ώρες ύπνου τον ανακάλυψαν 13 από τους 22 (59%), ενώ σε καθεμία από τις δύο ομάδες που έμειναν ξύπνιες μόνο 5 από τους 22 (23%).
```
Evidence: «more than twice as many subjects gained insight into the hidden rule after sleep as after wakefulness», https://www.nature.com/articles/nature02223 ; numbers 13 of 22 and 5 of 22 in the paper (https://pages.ucsd.edu/~achiba/SleepInsightWagnerNature04.pdf , WebSearch excerpt). Python: 0.591, 0.227.

OLD:
```
<p data-end="2277" data-start="2218">Όπως είπε ο <strong data-end="2245" data-start="2230">Terence Tao</strong>, βραβευμένος με Fields Medal:</p><blockquote data-end="2394" data-start="2278">
<p data-end="2394" data-start="2280">«Το μυστικό της παραγωγικότητας δεν είναι να δουλεύεις πολλές ώρες, αλλά να διαχειρίζεσαι σωστά την ενέργειά σου.»</p>
</blockquote>
```
NEW:
```
<p>Ο <strong>Terence Tao</strong>, κάτοχος του μεταλλίου Fields, γράφει <a href="https://terrytao.wordpress.com/2008/08/07/on-time-management/" target="_blank" rel="noopener">στο ιστολόγιό του</a> ότι η ικανότητά του για σοβαρά μαθηματικά αλλάζει πολύ από μέρα σε μέρα: άλλοτε σκέφτεται εντατικά ένα πρόβλημα, άλλοτε κάνει απλές δουλειές, έναν περίπατο ή κοιμάται λίγο, και προσαρμόζει το πρόγραμμά του σε αυτό.</p>
```
Evidence: The quotation is not traceable to Tao. His post of 7 August 2008: «my ability to do any serious mathematics fluctuates greatly from day to day; sometimes I can think hard on a problem for an hour … other times … just to take a walk or even a nap. I find it very helpful to organise my time to match this fluctuation.»


## 47 — TV and sleep
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiA4JaBIYvry_8siV6NX6NjI1bQky05r4fNy6k8OaQSRxdaCF9WDMvaFbp6zGZ-c-NR5sxJC55vYb_Xjn1vfPA98koXfM4ihyt9MN3_l1nek6tJZjzyKjKYoiG575amtHJKefpclJ12nhxU4175IjVMQREzL6mF5SQjumniebR4toQXh3-xVuvRx67o5-g/s1376/Gemini_Generated_Image_20q4os20q4os20q4.jfif" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Εσωτερικό ενός ζεστού και μοντέρνου σαλονιού σε αναλογία 16:9 κατά τη διάρκεια της νύχτας, διακοσμημένο με μια επικάλυψη πληροφοριακών μαθηματικών στοιχείων σε χρωματική παλέτα μπλε και θερμού κεχριμπαρένιου χρώματος." border="0" data-original-height="768" data-original-width="1376" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiA4JaBIYvry_8siV6NX6NjI1bQky05r4fNy6k8OaQSRxdaCF9WDMvaFbp6zGZ-c-NR5sxJC55vYb_Xjn1vfPA98koXfM4ihyt9MN3_l1nek6tJZjzyKjKYoiG575amtHJKefpclJ12nhxU4175IjVMQREzL6mF5SQjumniebR4toQXh3-xVuvRx67o5-g/s1600/Gemini_Generated_Image_20q4os20q4os20q4.jfif" /></a></div>
```
NEW:
```
<div style="margin:20px auto;max-width:520px;"><svg aria-label="Κάτοψη: οθόνη πλάτους 1,44 μέτρων, γωνία θέασης 39,6 μοίρες από τα 2 μέτρα και 27 μοίρες από τα 3 μέτρα." role="img" style="display:block;height:auto;max-width:100%;width:100%;" viewBox="0 0 400 190" xmlns="http://www.w3.org/2000/svg">
<rect width="400" height="190" rx="10" fill="#f5f7f9"></rect>
<path d="M330 95 L30 23 L30 167 Z" fill="#dbe7f0"></path><path d="M230 95 L30 23 L30 167 Z" fill="#f7d9b8" fill-opacity="0.75"></path>
<g fill="none" stroke-width="2"><path d="M330 95 L30 23 M330 95 L30 167" stroke="#1f5f8b"></path><path d="M230 95 L30 23 M230 95 L30 167" stroke="#c06a1a"></path></g>
<rect x="22" y="23" width="8" height="144" fill="#263238"></rect><circle cx="230" cy="95" r="7" fill="#c06a1a"></circle><circle cx="330" cy="95" r="7" fill="#1f5f8b"></circle>
<g font-family="Arial,sans-serif" font-size="17" fill="#263238"><text x="142" y="101">39,6°</text><text x="250" y="101">27,0°</text><text x="214" y="148">2 μ.</text><text x="318" y="122">3 μ.</text><text x="38" y="184">οθόνη 1,44 μ.</text></g>
</svg></div><p style="font-size:15px;text-align:center;">Η ίδια οθόνη 65 ιντσών από τα 2 και από τα 3 μέτρα (κάτοψη υπό κλίμακα).</p>
```
Evidence: The AI picture prescribes «Optimal Viewing Duration ~1-2 hours», «Bedtime Suggested 11:30 PM», «Optimal Viewing Distance 3.0 m», which the article itself refutes («Δεν υπάρχει ένας μαγικός αριθμός»). New figure to scale (100 px = 1 m).

OLD:
```
Δεν χρειάζεται όμως να κάνουμε κανέναν υπολογισμό για να καταλάβουμε
την ιδέα:
```
NEW:
```
Μια οθόνη 65 ιντσών με αναλογία 16:9 έχει πλάτος περίπου 1,44 μέτρα.
Η γωνία είναι 39,6° από τα 2 μέτρα, 27,0° από τα 3 και 20,4° από τα 4. Με απλά λόγια:
```
Evidence: The question of the introduction (65 inches, 2 m, 3 m) had no numbers. Python: width 143.897 cm; 2·arctan(W/2d) = 39.5717°, 26.9729°, 20.3937°.

OLD:
```
Σε μεγάλη μελέτη <strong>122.058 ενηλίκων</strong>, η καθημερινή χρήση
ηλεκτρονικής οθόνης μέσα
```
NEW:
```
Σε μεγάλη αμερικανική μελέτη <strong>122.058 ενηλίκων</strong>, η καθημερινή χρήση
κινητού, tablet ή υπολογιστή (το ερώτημα εξαιρούσε ρητά την τηλεόραση) μέσα
```
Evidence: The question of the study: «how often do you watch or read an electronic screen not including TV (i.e. smartphone, laptop, tablet) in the hour before sleeping?», https://pmc.ncbi.nlm.nih.gov/articles/PMC11950897/ . In an article on television this must be said.

OLD:
```
Δεν είναι όμως όλες οι οθόνες — ούτε όλο το φως — ίδιο
```
NEW:
```
Δεν είναι όμως όλες οι οθόνες ίδιες, ούτε όλο το φως
```
Evidence: Agreement.

OLD:
```
τηλεόρασης από μόνη της επηρεάζει σημαντικά τον μετέπειτα ύπνο.
```
NEW:
```
τηλεόρασης από μόνη της επηρεάζει σημαντικά τον μετέπειτα ύπνο. Οι δύο αυτές μελέτες έδειχναν
πάντως πιθανή καταστολή της μελατονίνης και καθυστέρηση στην ώρα του ύπνου.
```
Evidence: «Two small studies suggest that TV may impact sleep via suppressing melatonin and delaying bedtime. CONCLUSION: There is currently no strong evidence…», https://pubmed.ncbi.nlm.nih.gov/33952532/


## 48 — two-process model
OLD:
```
υπνοδωματίου-"
```
NEW:
```
υπνοδωματίου"
```
Evidence: Stray hyphen in the alt text.

OLD:
```
Για το μεγαλύτερο μέρος της ανθρώπινης ιστορίας, ο ύπνος ήταν «διφασικός»
```
NEW:
```
Κατά τον Rhodes, για το μεγαλύτερο μέρος της ανθρώπινης ιστορίας ο ύπνος ήταν «διφασικός»
```
Evidence: The thesis is his (after A. Roger Ekirch) and is disputed by other historians: https://en.wikipedia.org/w/index.php?title=Polyphasic_sleep&action=raw

OLD:
```
ενδιάμεσο διάστημα αφύπνισης μιάμιση περίπου ώρας, συνήθως
```
NEW:
```
ενδιάμεσο διάστημα αφύπνισης μίας ώρας ή περισσότερο, συνήθως
```
Evidence: «separated by a gap of wakefulness for an hour or more in the middle of the night», article of Darren Rhodes, https://www.sciencealert.com/humans-used-to-sleep-twice-every-night-heres-why-it-vanished

OLD:
```
που θεωρούμε σήμερα «φυσιολογικό».
```
NEW:
```
που θεωρούμε σήμερα «φυσιολογικό». Δεν συμφωνούν όλοι οι ιστορικοί με αυτή την εικόνα.
```
Evidence: Same.

OLD:
```
κρύβεται και ένα συγκεκριμένο, καλά μελετημένο μαθηματικό μοντέλο.
```
NEW:
```
υπάρχει και ένα καλά μελετημένο μαθηματικό μοντέλο που μας βοηθά να το σκεφτούμε.
```
Evidence: The model does not predict an awakening at 3.

OLD:
```
που εξηγεί πότε ακριβώς κοιμόμαστε και πότε ξυπνάμε
```
NEW:
```
που περιγράφει πότε κοιμόμαστε και πότε ξυπνάμε
```
Evidence: Softened.

OLD:
```
και ακολουθεί ένα ημιτονοειδές μοτίβο
```
NEW:
```
και στην απλούστερη μορφή του ακολουθεί ένα ημιτονοειδές μοτίβο
```
Evidence: «Based on empirical data, a skewed sine wave was chosen for the circadian modulation», https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9540767/

OLD:
```
Ο ύπνος ξεκινά και τελειώνει ακριβώς στα σημεία όπου η φθίνουσα καμπύλη \(S(t)\) συναντά ένα κατώφλι που «κυματίζει» σύμφωνα με την \(C(t)\). Προσομοιώσαμε την πίεση ύπνου \(S(t)\) για τις πρώτες οκτώ ώρες μετά την κατάκλιση: ξεκινώντας από την τιμή 1, φθίνει σε περίπου 0,15 μετά από 8 ώρες — μια κλασική εκθετική αποφόρτιση.
```
NEW:
```
Στο μοντέλο υπάρχουν δύο κατώφλια που «κυματίζουν» μαζί με την \(C(t)\). Αποκοιμιόμαστε όταν η πίεση ύπνου, που ανεβαίνει όλη μέρα, φτάσει στο επάνω κατώφλι, και ξυπνάμε όταν η φθίνουσα \(S(t)\) συναντήσει το κάτω. Ένα ενδεικτικό παράδειγμα: με \(S_0=1\) και \(\tau=4{,}2\) ώρες, μετά από 4 ώρες ύπνου η πίεση είναι \(e^{-4/4{,}2}\approx 0{,}39\) και μετά από 8 ώρες \(e^{-8/4{,}2}\approx 0{,}15\).
```
Evidence: «Sleep occurs when the homeostatic Process S approaches the upper threshold of C, and waking is triggered when Process S reaches the lower threshold», Borbély et al. 2016, https://www.chronobiology.ch/wp-content/uploads/2019/05/Borb%C3%A9lyJSR2016.pdf . The text gave 0.15 without the constant; mpmath: exp(-4/4.2) = 0.38582, exp(-8/4.2) = 0.14886.

OLD:
```
Γιατί ακριβώς στη «μέση» της νύχτας
```
NEW:
```
Τι λέει αυτό για τα ξυπνήματα στη μέση της νύχτας
```
Evidence: The model does not give «exactly» the middle of the night.

OLD:
```
Το ενδιαφέρον σημείο είναι ακριβώς αυτό που περιγράφει το ιστορικό φαινόμενο του «διφασικού ύπνου»: καθώς η πίεση ύπνου \(S(t)\) φθίνει εκθετικά, ο ρυθμός πτώσης της είναι πολύ πιο απότομος στην αρχή της νύχτας απ' ό,τι αργότερα — ενώ η κιρκάδια καμπύλη \(C(t)\) περνά από μια τοπική «κοιλάδα» γύρω στη μέση της νυχτερινής περιόδου.&nbsp;</p><p>Το αποτέλεσμα είναι ένα φυσικό «παράθυρο ευαλωτότητας» στον ύπνο, ένα σημείο όπου η ισορροπία ανάμεσα στις δύο διεργασίες γίνεται λιγότερο σταθερή — ακριβώς εκεί όπου, ιστορικά, παρεμβαλλόταν το φυσικό διάλειμμα ανάμεσα στον «πρώτο» και τον «δεύτερο» ύπνο, και όπου, σήμερα, πολλοί από εμάς απλώς ξυπνάμε, χωρίς να γνωρίζουμε γιατί.
```
NEW:
```
Στο παράδειγμα, οι πρώτες 4 ώρες ύπνου ρίχνουν την πίεση κατά 0,61 και οι επόμενες 4 μόνο κατά 0,24. Όποιος κοιμάται στις 11 έχει λοιπόν στις 3 τα ξημερώματα «ξοδέψει» το μεγαλύτερο μέρος της ανάγκης του για ύπνο. Τότε ένας θόρυβος ή μια έγνοια μπορούν να τον ξυπνήσουν πιο εύκολα από ό,τι στη 1.</p><p>Αυτό είναι μια λογική ανάγνωση του μοντέλου, όχι πρόβλεψή του: το μοντέλο των δύο διεργασιών δεν λέει ότι θα ξυπνήσουμε στις 3, και η ώρα διαφέρει από άνθρωπο σε άνθρωπο. Αν τα ξυπνήματα είναι συχνά και μας κουράζουν την ημέρα, το σωστό είναι να μιλήσουμε με γιατρό.
```
Evidence: The «local valley» of C in the middle of the night and the «window of vulnerability» are not in the model or in the sources read (Borbély 2016 and 2022, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9540767/). mpmath: 1 − 0.38582 = 0.61418, 0.38582 − 0.14886 = 0.23696. The slow-wave activity «reflects a monotonically declining sleep process».

OLD:
```
υπακούει τελικά σε μια κομψή, μετρήσιμη μαθηματική λογική.
```
NEW:
```
μπορεί να μελετηθεί με απλά μαθηματικά.
```
Evidence: Softened.


## IMG 25: AI picture with a wrong DFT formula (x(k) for X(k)), a meaningless diagram and AI faces of Cooley and Tukey. Removed by an edit, exact SVG instead.
## IMG 27: the second picture was a screenshot of a table. Removed by an edit, typed as an HTML table. The first picture (portrait of Gauss by Jensen beside a robot) stays.
## IMG 33: invented scene, Fermat and Descartes at one table. Removed by an edit, exact SVG instead.
## IMG 40: invented portrait of Argand, formula with a wrong denominator (2 for 3). Removed by an edit, formulas typed.
## IMG 44: garbled labels and formulas, wrong spiral. Removed by an edit, computed SVG instead.
## IMG 46: nonsense formulas on the blackboard. Removed by an edit, no replacement.
## IMG 47: prescribes viewing hours and bedtime against the text. Removed by an edit, scaled SVG instead.

## TITLE 25: Γρήγορος μετασχηματισμός Fourier (FFT): Από τον Gauss το 1805 στους Cooley και Tukey
## TITLE 27: Μπορεί η τεχνητή νοημοσύνη να αντικαταστήσει τους μαθηματικούς; Υπολογισμός και διαίσθηση
## TITLE 28: Andrew Wiles, 23 Ιουνίου 1993: Η διάλεξη για το τελευταίο θεώρημα του Fermat
## TITLE 30: Η σημείωση του Fermat στο περιθώριο του Διόφαντου: Κείμενο, ιστορία και απόδειξη
## TITLE 32: Φύλλο του Descartes, x³ + y³ = 3axy: Η πρόκληση στον Fermat για την εφαπτομένη (1638)
## TITLE 33: Πώς γεννήθηκε η αναλυτική γεωμετρία: Fermat, Descartes και οι πρόδρομοί τους
## TITLE 34: Fermat και Viète: Δύο νομικοί που άλλαξαν τη θεωρία αριθμών και την άλγεβρα
## TITLE 36: Descartes, «Κανόνες για την καθοδήγηση του νου»: Οι βασικές αρχές της μεθόδου του
## TITLE 37: Robert Langlands: Η επιστολή του 1967 στον André Weil και το πρόγραμμα Langlands
## TITLE 38: Η τελευταία εγγραφή στο ημερολόγιο του Gauss (1814): Λημνίσκος και λύσεις modulo p
## TITLE 40: Jean-Robert Argand: Το μιγαδικό επίπεδο, η άλγεβρα και οι αριθμοί Stirling
## TITLE 41: Abraham de Moivre: Ο νόμος θνησιμότητας του 1725 και ο θρύλος για τον θάνατό του
## TITLE 42: Πώς συγχρονίζονται οι πυγολαμπίδες: Το μοντέλο Kuramoto και οι ταλαντωτές
## TITLE 43: Volterra και D'Ancona: Γιατί αυξήθηκαν τα αρπακτικά ψάρια της Αδριατικής στον πόλεμο
## TITLE 44: Μοντέλο Lotka–Volterra για θηρευτή και θήραμα: Εξισώσεις, όροι και ταλαντώσεις
## TITLE 45: Τεχνητό φως τη νύχτα (ALAN): Επιπτώσεις στον ύπνο, στα ζώα και σωστός φωτισμός
## TITLE 46: Κοιμούνται λιγότερο οι μαθηματικοί; Newton, Ramanujan, Erdős και ένα πείραμα ύπνου
## TITLE 47: Τηλεόραση και ύπνος: Γωνία θέασης, απόσταση και τι δείχνουν οι έρευνες
## TITLE 48: Ξύπνημα στις 3 τη νύχτα: Τι λέει το μοντέλο δύο διεργασιών του ύπνου (Borbély)

## UNVERIFIED
- 33: that Hadamard repeated Descartes' judgement on his geometry. Two searches (Hadamard, Descartes, Mersenne letter, Bell) gave no source: the clause was cut.
- 46: that Gauss often worked late at night. No source found: the line was cut.
- 45: that DarkSky itself recommends 2700 K for homes. darksky.org is behind a bot check, only third-party guides found: attribution removed.
- 48: the time constant 4.2 h was found only on secondary pages; the post now calls it an illustrative value («ενδεικτικό παράδειγμα»).

## NOTES
- 43: the picture is right (x prey, y predators, the prey curve leads); kept.
- 48: the picture has y = e^(−kx) and y = sin(ωt); kept.
- 45: the picture has English labels without errors; kept.
- 36: portrait of Descartes in four colours; kept.
- 28 and 30: the photo of Wiles at the blackboard is genuine; only the alt texts were wrong. The video in 28 plays (oEmbed: plusmathsorg, «Andrew Wiles - What does it feel like to do maths?»).
- 27: the news of 2026 in the last paragraph is dated «Δεκέμβριος 2026».
- After the edits 40 and 46 have no picture (no thumbnail in lists).
- Outside the batch: the live posts 6617436947193244185 (2023/10/blog-post_569) and 6045089997709551390 (2024/03/blog-post_441) have the same title and the same text length («Τα μαθηματικά πριν από τον ύπνο μπορούν να βελτιώσουν τη μνήμη»). Proposal: keep the first, delete 6045089997709551390.

## DESC
- 25: Τι κάνει ο γρήγορος μετασχηματισμός Fourier, γιατί μειώνει τις πράξεις από n² σε n log n και πώς ο Gauss είχε την ίδια ιδέα γύρω στο 1805.
- 26: Διπλή ανάρτηση, διαγράφεται: Gauss, ανθρωπολογία των μαθηματικών και τεχνητή νοημοσύνη (βλ. ar5#27).
- 27: Τι κάνουν τα συστήματα συμβολικής άλγεβρας και τα γλωσσικά μοντέλα στα μαθηματικά, με παραδείγματα το √2, το θεώρημα του Fermat και τα νέα του 2026.
- 28: Η διάλεξη του Andrew Wiles στο Cambridge στις 23 Ιουνίου 1993, το κενό στην απόδειξη και η διόρθωσή του με τον Richard Taylor.
- 29: Διπλή ανάρτηση, διαγράφεται: η σημείωση του Fermat στο περιθώριο του Διόφαντου (βλ. ar5#30).
- 30: Το λατινικό κείμενο της σημείωσης του Fermat, η μετάφρασή του, οι ειδικές περιπτώσεις που αποδείχτηκαν και η τελική απόδειξη του Wiles.
- 31: Διπλή ανάρτηση, διαγράφεται: θρύλος για τον Descartes και τη γέννηση της αναλυτικής γεωμετρίας.
- 32: Η εξίσωση, η ασύμπτωτη, η πολική μορφή και η κλίση του φύλλου του Descartes, με την πρόκληση του 1638 προς τον Fermat.
- 33: Η πορεία της αναλυτικής γεωμετρίας από τον Απολλώνιο και τον Ίππαρχο στον Fermat, τον Descartes και τη διανυσματική ανάλυση.
- 34: Η ζωή και το έργο των Pierre de Fermat και François Viète, δύο νομικών με μεγάλη συμβολή στη θεωρία αριθμών και τη συμβολική άλγεβρα.
- 35: Διπλή ανάρτηση, διαγράφεται: η πρόκληση του Descartes προς τον Fermat το 1638 (βλ. ar5#32).
- 36: Οι βασικές αρχές του ημιτελούς έργου Regulae ad directionem ingenii του Descartes: σαφής γνώση, μέθοδος και ανάλυση στα απλά μέρη.
- 37: Ποιος είναι ο Robert Langlands, τι έγραψε στον André Weil το 1967 και γιατί τιμήθηκε με το βραβείο Abel το 2018.
- 38: Η καταχώρηση του Gauss της 9ης Ιουλίου 1814 για τις λύσεις μιας εξίσωσης modulo p και η σχέση της με τις εικασίες του Weil.
- 39: Διπλή ανάρτηση, διαγράφεται: η επιστολή του André Weil το 1940 για τη Στήλη της Ροζέτας.
- 40: Τι γνωρίζουμε για τον Argand, πώς έγινε γνωστό το διάγραμμά του, η απόδειξή του στην άλγεβρα και οι τύποι του για διαμερίσεις συνόλων.
- 41: Ο απλός νόμος θνησιμότητας του Abraham de Moivre με αριθμητικό παράδειγμα και τι ξέρουμε για τον θρύλο της πρόβλεψης του θανάτου του.
- 42: Πώς οι πυγολαμπίδες αναβοσβήνουν μαζί χωρίς αρχηγό και πώς περιγράφεται ο συγχρονισμός με συζευγμένους ταλαντωτές.
- 43: Πώς τα στοιχεία του D'Ancona για τα ψάρια της Αδριατικής οδήγησαν τον Volterra στις εξισώσεις θηρευτή και θηράματος και στην εξήγησή τους.
- 44: Οι εξισώσεις Lotka–Volterra με εξήγηση κάθε όρου, γράφημα της λύσης και άλλες μορφές αλληλεπίδρασης ειδών, όπως ο ανταγωνισμός.
- 45: Πώς το τεχνητό φως τη νύχτα επηρεάζει το βιολογικό ρολόι, τα πουλιά, τις χελώνες και τα έντομα, και ποιοι κανόνες φωτισμού βοηθούν.
- 46: Ανέκδοτα και μαρτυρίες για τον ύπνο μεγάλων μαθηματικών και το πείραμα του 2004 που συνδέει τον ύπνο με την εύρεση κρυφού κανόνα.
- 47: Πόσο αλλάζει η γωνία θέασης μιας οθόνης 65 ιντσών με την απόσταση και τι δείχνουν οι μελέτες για οθόνες, τηλεόραση και ύπνο.
- 48: Η πίεση ύπνου και ο κιρκάδιος ρυθμός στο μοντέλο του Borbély, με αριθμητικό παράδειγμα για τα ξυπνήματα στη μέση της νύχτας.
