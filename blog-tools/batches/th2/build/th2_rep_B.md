## 17 — Πρώτοι της Sophie Germain: Οι p με 2p + 1 πρώτο και το θεώρημα του Fermat
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i><strong data-end="63" data-start="32">Γαλλικό γραμματόσημο (2016)</strong> αφιερωμένο&nbsp;</i></div><div class="separator" style="clear: both; text-align: center;"><i>στη <strong data-end="109" data-start="79">Sophie Germain (1776–1831)</strong>.</i></div><p></p>
```
NEW:
```
<div style="text-align: center;"><i>Γαλλικό γραμματόσημο (2016) αφιερωμένο στη Sophie Germain (1776–1831)</i></div>
```
Evidence: Διάταξη: κείμενο μέσα σε separator. Η εικόνα γράφει «La Poste 2016», «1776-1831».

OLD:
```
 και έθεσε τα θεμέλια για την τελική απόδειξη που ήρθε αιώνες αργότερα από τον <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Andrew+Wiles&amp;bbid=7136655045781905113&amp;bpid=4841016484481955497" target="_blank">Andrew Wiles</a>.
```
NEW:
```
 και έδωσε ένα από τα πρώτα αποτελέσματα που αφορούσαν πολλούς εκθέτες μαζί. Για τους πρώτους που σήμερα φέρουν το όνομά της λέει (και αυτό γράφει χειρόγραφα το γραμματόσημο): αν ο \(p\) είναι περιττός πρώτος και ο \(2p+1\) είναι επίσης πρώτος, τότε για ακέραιους \(x,y,z\)
\[x^p+y^p=z^p\;\Rightarrow\; p\mid xyz.\]
Η πλήρης απόδειξη του θεωρήματος ήρθε πολύ αργότερα, με άλλες μεθόδους, από τον Andrew Wiles (1994–1995).
```
Evidence: Στην εικόνα: «Soit p premier impair tel que 2p+1∈P. Alors x^p+y^p=z^p ⇒ p|xyz». Wikipedia Sophie_Germain: «Then the first case of Fermat's Last Theorem holds true for p». Wikipedia Fermat's_Last_Theorem: «first proof date = Released 1994, Published 1995», με ελλειπτικές καμπύλες («Modular elliptic curves and Fermat's Last Theorem») — όχι πάνω στα «θεμέλια» της Germain.

OLD:
```
Εισήγαγε την έννοια των <strong data-end="608" data-start="590">πρώτων Germain</strong>:
```
NEW:
```
Από αυτή τη δουλειά πήραν το όνομά τους οι <strong data-end="608" data-start="590">πρώτοι αριθμοί της Sophie Germain</strong>:
```
Evidence: Wikipedia Safe_and_Sophie_Germain_primes: οι αριθμοί ονομάστηκαν από εκείνη· η διατύπωση «εισήγαγε την έννοια» δεν τεκμηριώνεται.

OLD:
```
Ορισμός Germain Primes
```
NEW:
```
Ορισμός των πρώτων της Sophie Germain
```
Evidence: Αγγλικό υπόλειμμα στην επικεφαλίδα.

OLD:
```
Η θεωρία της βοήθησε να αποδειχθεί το Θεώρημα του Fermat για πολλές περιπτώσεις εκθετών.
```
NEW:
```
Με το γενικότερο θεώρημά της απέδειξε την «πρώτη περίπτωση» του Τελευταίου Θεωρήματος (κανένας από τους \(x,y,z\) δεν διαιρείται με τον \(p\)) για κάθε περιττό πρώτο \(p\lt 100\).
```
Evidence: Wikipedia Sophie_Germain: «Germain used this result to prove the first case of Fermat's Last Theorem for all odd primes p < 100». Δεν αποδείχθηκε έτσι το πλήρες θεώρημα για τους εκθέτες αυτούς.

OLD:
```
(π.χ. στο πρωτόκολλο Diffie–Hellman)
```
NEW:
```
(π.χ. στο πρωτόκολλο Diffie–Hellman, όπου χρησιμοποιούνται πρώτοι της μορφής \(2p+1\))
```
Evidence: Wikipedia Safe_and_Sophie_Germain_primes: «Safe primes are also important in cryptography because of their use in discrete logarithm-based techniques like Diffie–Hellman key exchange».

## 18 — Παραγοντοποίηση σε πρώτους: Μέθοδοι, ΜΚΔ, ΕΚΠ και το θεμελιώδες θεώρημα
OLD:
```
$$n = p_1^{a_1} · p_2^{a_2} · ... · p_k^{a_k}$$
```
NEW:
```
$$n = p_1^{a_1} \cdot p_2^{a_2} \cdots p_k^{a_k}$$
```
Evidence: Σωστή LaTeX αντί για «·» και «...» μέσα στον τύπο.

OLD:
```
<strong>Πρώτος ή σύνθετος</strong>: Αν έχει μόνο έναν πρώτο παράγοντα με εκθέτη 1
```
NEW:
```
<strong>Πρώτος ή σύνθετος</strong>: Είναι πρώτος ακριβώς όταν η ανάλυσή του έχει έναν μόνο πρώτο παράγοντα, με εκθέτη 1· αλλιώς είναι σύνθετος
```
Evidence: Ημιτελής πρόταση· προκύπτει από τον ορισμό.

OLD:
```
<li><strong>Ευκλείδης</strong> (300 π.Χ.): Πρώτη μελέτη της μοναδικότητας</li>
```
NEW:
```
<li><strong>Ευκλείδης</strong> (γύρω στο 300 π.Χ.): Στο βιβλίο VII των <em>Στοιχείων</em> αποδεικνύει ότι κάθε σύνθετος έχει πρώτο διαιρέτη και ότι, αν ένας πρώτος διαιρεί ένα γινόμενο a·b, τότε διαιρεί τον a ή τον b (<strong>λήμμα του Ευκλείδη</strong>). Σε αυτό το λήμμα στηρίζεται η απόδειξη της μοναδικότητας</li>
```
Evidence: Wikipedia Fundamental_theorem_of_arithmetic: VII.30 «Euclid's lemma, and it is the key in the proof», VII.31· υποσημείωση Weil: «Even in Euclid, we fail to find a general statement about the uniqueness». Καλύπτει και ό,τι έχει δικό του το #43.

OLD:
```
<li><strong>Gauss</strong> (1801): Επίσημη διατύπωση του θεωρήματος</li>
```
NEW:
```
<li><strong>Gauss</strong> (1801): Στις <em>Disquisitiones Arithmeticae</em> (άρθρο 16) βρίσκεται, όπως φαίνεται, η πρώτη πλήρης απόδειξη της μοναδικότητας</li>
```
Evidence: Ίδια πηγή: «Article 16 of Gauss's Disquisitiones Arithmeticae seems to be the first proof of the uniqueness part of the theorem.» Η διατύπωση αποδίδεται νωρίτερα στον al-Fārisī.

OLD:
```
Αριθμοί με 300+ ψηφία μπορεί να χρειάζονται αιώνες για παραγοντοποίηση
```
NEW:
```
Ο RSA-896 (270 ψηφία) παραγοντοποιήθηκε μόλις τον Σεπτέμβριο του 2026· ο RSA-2048, με 617 ψηφία, δεν έχει παραγοντοποιηθεί
```
Evidence: Wikipedia RSA_numbers (ανάγνωση 25.12.2026): «RSA-896 has 270 decimal digits (896 bits), and was factored by Stephen A. Weis on September 19, 2026»· «RSA-2048 has 617 decimal digits». Υπολογισμός: ο αριθμός RSA-896 έχει 270 ψηφία και ο δημοσιευμένος παράγοντας των 135 ψηφίων τον διαιρεί ακριβώς (True). Το «300+ ψηφία, αιώνες» ήταν αόριστο και χωρίς πηγή.

OLD:
```
στους κβαντικούς υπολογιστές μπορεί να παραγοντοποιήσει μεγάλους αριθμούς εκθετικά πιο γρήγορα, απειλώντας την τρέχουσα κρυπτογραφία.
```
NEW:
```
μπορεί θεωρητικά να παραγοντοποιεί μεγάλους αριθμούς σε πολυωνυμικό χρόνο. Αν κατασκευαστεί αρκετά μεγάλος και αξιόπιστος κβαντικός υπολογιστής, το RSA δεν θα είναι πια ασφαλές.
```
Evidence: Wikipedia Shor's_algorithm: «On a quantum computer, to factor an integer n, Shor's algorithm runs in polynomial time», «it might be feasible to defeat RSA by constructing a large enough quantum computer»· οι παραγοντοποιήσεις RSA-260/896 έγιναν με κλασικούς υπολογιστές (number field sieve).

OLD:
```
αποτελούν τον <strong>πυρήνα</strong> των μαθηματικών.
```
NEW:
```
βρίσκονται στη <strong>βάση</strong> της θεωρίας αριθμών.
```
Evidence: Υπερβολικός ισχυρισμός.

OLD:
```
ένα από τα θεμέλια πάνω στα οποία στηρίζονται τα μαθηματικά και η σύγχρονη τεχνολογία, από τα στοιχειώδη μαθηματικά μέχρι την προστασία των ψηφιακών μας δεδομένων.
```
NEW:
```
ένα αποτέλεσμα που χρησιμοποιούμε παντού, από τα κλάσματα του σχολείου μέχρι την προστασία των ψηφιακών μας δεδομένων.
```
Evidence: Υπερβολή, επανάληψη.

OLD:
```
alt="Παραγοντοποίηση Αριθμών: Το Θεμελιώδες Θεώρημα της Αριθμητικής"
```
NEW:
```
alt="Επιγραφή «The Fundamental Theorem of Arithmetic»"
```
Evidence: Περιγραφή της εικόνας.

## 19 — Θεώρημα του σάντουιτς στο επίπεδο: Μία ευθεία διχοτομεί δύο σχήματα
OLD:
```
 αναφέρει ότι, για δύο στοίβες αντικειμένων (π.χ. δύο τηγανίτες τοποθετημένες η μία πάνω στην άλλη), <strong data-end="240" data-start="207">υπάρχει πάντα μία ευθεία τομή</strong> που τις χωρίζει <strong data-end="289" data-start="257">και τις δύο ακριβώς στη μέση</strong> ως προς το εμβαδόν τους.
```
NEW:
```
 λέει στο επίπεδο ότι, για δύο οποιαδήποτε φραγμένα σχήματα με εμβαδόν (π.χ. δύο τηγανίτες, ακόμη κι αν η μία βρίσκεται πάνω στην άλλη), <strong data-end="240" data-start="207">υπάρχει πάντα μία ευθεία</strong> που χωρίζει <strong data-end="289" data-start="257">και τις δύο ακριβώς στη μέση</strong> ως προς το εμβαδόν τους. Στον χώρο, ένα επίπεδο μπορεί να διχοτομήσει συγχρόνως τρία στερεά: τις δύο φέτες του ψωμιού και το ζαμπόν.
```
Evidence: Wikipedia Ham_sandwich_theorem: «given n measurable "objects" in n-dimensional Euclidean space, it is possible to divide each one of them in half ... with a single (n−1)-dimensional hyperplane. This is possible even if the objects overlap»· «In two dimensions, the theorem is known as the pancake theorem». Τα «δύο στοίβες αντικειμένων» ήταν λάθος διατύπωση.

OLD:
```
<strong data-end="436" data-start="412">εξωτερική διχοτόμηση</strong> μετακινεί τη γραμμή έτσι ώστε να χωρίζει την <strong data-end="500" data-start="482">πρώτη τηγανίτα</strong> ακριβώς στα δύο.
```
NEW:
```
<strong data-end="436" data-start="412">εσωτερική διχοτόμηση</strong> κρατά σταθερή τη διεύθυνση της ευθείας και τη μετατοπίζει παράλληλα, μέχρι να χωρίσει την <strong data-end="500" data-start="482">πρώτη τηγανίτα</strong> ακριβώς στα δύο.
```
Evidence: Οι ρόλοι ήταν αντεστραμμένοι. Wikipedia, rotating-knife proof: «For each angle α ... translate along its normal ... bisect pancake #1 ... We now turn the knife, and translate it as described above ... there must be an angle in which p(α)=1/2». Αν μετά το πρώτο βήμα μόνο περιστραφεί η ευθεία, η πρώτη τηγανίτα παύει να διχοτομείται.

OLD:
```
Στη συνέχεια, η <strong data-end="562" data-start="538">εσωτερική διχοτόμηση</strong> περιστρέφει τη γραμμή μέχρι να χωρίσει <strong data-end="612" data-start="602">εξίσου</strong> και τη <strong data-end="640" data-start="620">δεύτερη τηγανίτα</strong>.
```
NEW:
```
Η <strong data-end="562" data-start="538">εξωτερική διχοτόμηση</strong> αλλάζει τη γωνία της ευθείας (και κάθε φορά επαναλαμβάνεται το πρώτο βήμα), μέχρι να χωριστεί <strong data-end="612" data-start="602">εξίσου</strong> και η <strong data-end="640" data-start="620">δεύτερη τηγανίτα</strong>. Τέτοια γωνία υπάρχει πάντα: όταν η ευθεία στραφεί κατά 180°, οι δύο πλευρές της ανταλλάσσονται, άρα το μερίδιο της δεύτερης τηγανίτας περνά κάπου από το 1/2.
```
Evidence: Ίδια πηγή· υπολογισμός (δύο σχήματα, 400000 σημεία): g(0)=0.25893, g(π)=−0.25893· η φωλιασμένη διχοτόμηση δίνει γωνία 25.58° με μερίδια 0.49999840672489554 και 0.5000013375457106.

OLD:
```
Στις εικόνες βλέπουμε παραδείγματα τέτοιων <strong data-end="723" data-start="699">ισομεριζόμενων τομών</strong>.
```
NEW:
```
Στην κινούμενη εικόνα βλέπουμε πέντε ζεύγη σχημάτων, το καθένα με τη διακεκομμένη ευθεία που διχοτομεί και τα δύο.
```
Evidence: GIF 70 καρέ, πέντε ζεύγη (κίτρινο, μπορντό, πορτοκαλί, γαλάζιο, ροζ). Καταμέτρηση pixel: μερίδια 0.498–0.506 όπου η κατάτμηση πέτυχε για το ίδιο σχήμα. «ισομεριζόμενων» άστοχη λέξη.

OLD:
```
alt="Το Θεώρημα του Σάντουιτς με Ζαμπόν"
```
NEW:
```
alt="Κινούμενη εικόνα: πέντε ζεύγη κλειστών καμπυλών και η ευθεία που διχοτομεί και τις δύο"
```
Evidence: Περιγραφή εικόνας.

## 20 — Θεώρημα Pólya–Redfield: Χρωματισμοί τετραέδρου ως προς τις στροφές του
OLD:
```
<div style="text-align: justify;">The 1937 rediscovery by <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=George+Polya&amp;bbid=7136655045781905113&amp;bpid=388235833697536854" target="_blank">George Polya</a> of this neglected 1927 result of <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=J.+Howard+Redfield&amp;bbid=7136655045781905113&amp;bpid=388235833697536854" target="_blank">J. Howard Redfield</a> turne ´ d it into a <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=classic+results+in+combinatorics&amp;bbid=7136655045781905113&amp;bpid=388235833697536854" target="_blank">classic of combinatorics</a>.</div><div style="text-align: justify;"><i>Click on the image.</i></div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;">Το θεώρημα μετρά με πόσους ουσιαστικά διαφορετικούς τρόπους χρωματίζεται ένα πεπερασμένο σύνολο \(\Omega\), όταν δύο χρωματισμοί που μεταβαίνουν ο ένας στον άλλο με συμμετρία μιας ομάδας \(G\) θεωρούνται ίδιοι.</p><p style="text-align: justify;"><strong>Θεώρημα.</strong> Έστω \(Z(G,\Omega;s_1,\dots,s_t)\) ο δείκτης κύκλων της ομάδας μεταθέσεων \(G\) του \(\Omega\), δηλαδή ο μέσος όρος, για όλα τα \(g\in G\), των γινομένων που έχουν έναν παράγοντα \(s_i\) για κάθε κύκλο μήκους \(i\) του \(g\). Για χρώματα \(x_1,\dots,x_n\) θέτουμε</p>\[s_k=x_1^k+x_2^k+\cdots+x_n^k .\]<p style="text-align: justify;">Τότε ο συντελεστής κάθε μονωνύμου του \(Z\) δίνει το πλήθος των διαφορετικών χρωματισμών που χρησιμοποιούν κάθε χρώμα όσες φορές δείχνει ο εκθέτης του.</p><p style="text-align: justify;"><strong>Η εικόνα.</strong> Στις κορυφές του κανονικού τετραέδρου οι 12 στροφές δίνουν</p>\[\begin{aligned}Z&amp;=\tfrac1{12}\left(s_1^4+3s_2^2+8s_1s_3\right)\\&amp;=r^4+r^3b+r^2b^2+rb^3+b^4\end{aligned}\]<p style="text-align: justify;">για κόκκινο \(r\) και μπλε \(b\): ο χρωματισμός με δύο κόκκινες και δύο μπλε κορυφές (αριστερά) είναι μοναδικός. Αν χρωματίσουμε τις ακμές, τρεις κόκκινες και τρεις μπλε (δεξιά), οι δυνατότητες είναι τέσσερις.</p><p style="text-align: justify;">Το αποτέλεσμα δημοσιεύτηκε από τον J. Howard Redfield το 1927, έμεινε απαρατήρητο και το ξαναβρήκε ο George Pólya το 1937.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/CombinatorialTheory/PRET/TotDPRET.pdf: «Then the number of different ways in which Ω may be labelled ... is enumerated by Z(G,Ω; x, x(2),…,x(t))», «The 1937 rediscovery by George Pólya of this neglected 1927 result of J. Howard Redfield». Δεύτερη πηγή: Wikipedia Pólya_enumeration_theorem («first published by J. Howard Redfield in 1927. In 1937 it was independently rediscovered by George Pólya»). Υπολογισμός με τις 12 άρτιες μεταθέσεις: κορυφές b^4+b^3r+b^2r^2+br^3+r^4· ακμές …+4*b**3*r**3+…. Διορθώθηκε και το «turne ´ d».

OLD:
```
alt="THEOREM OF THE DAY: The Polya–Redfield Enumeration Theorem"
```
NEW:
```
alt="Δύο τετράεδρα: στο ένα χρωματισμένες οι κορυφές (δύο κόκκινες, δύο μπλε), στο άλλο οι ακμές (τρεις κόκκινες, τρεις μπλε)"
```
Evidence: Περιγραφή εικόνας.

## 21 — Θεωρήματα μη πληρότητας του Gödel: Διατύπωση και η εργασία του Świerczkowski
OLD:
```
<strong data-end="784" data-start="747">1. Η παρουσίαση του Świerczkowski</strong>
```
NEW:
```
<strong data-end="784" data-start="747">1. Η εργασία του Świerczkowski</strong>
```
Evidence: Ομοιομορφία με το κείμενο που ακολουθεί.

OLD:
```
Μια <strong data-end="826" data-start="789">συναρπαστική αυτοτελής παρουσίαση</strong> των δύο θεωρημάτων προσφέρεται από τον 
```
NEW:
```
Πλήρεις αποδείξεις και των δύο θεωρημάτων δίνει ο 
```
Evidence: Σελίδα IMPAN: «We give complete proofs of the two famous incompleteness theorems of Gödel.»

OLD:
```
"A Shorter Proof of Gödel’s Incompleteness Theorems via the Theory of Hereditarily Finite Sets"
```
NEW:
```
Finite sets and Gödel’s incompleteness theorems
```
Evidence: Ο τίτλος στην ανάρτηση είναι ανύπαρκτος. Σελίδα του εκδότη (ο ίδιος σύνδεσμος της ανάρτησης, 200): «citation_title: Finite sets and Gödel's incompleteness theorems», «S. Swierczkowski, Dissertationes Mathematicae 422 (2003), 1-58, DOI: 10.4064/dm422-0-1».

OLD:
```
, 422, 2003)
```
NEW:
```
, τόμος 422, 2003, σελ. 1–58)
```
Evidence: Ίδια σελίδα.

OLD:
```
<strong data-end="1096" data-start="1076">δωρεάν διαθέσιμο</strong> ([POBIERZ ZA DARMO])</a>
```
NEW:
```
<strong data-end="1096" data-start="1076">ελεύθερα διαθέσιμο</strong> στη σελίδα του εκδότη</a>
```
Evidence: Πολωνικό υπόλειμμα («λήψη δωρεάν»)· η σελίδα γράφει «Pobierz zgodnie z CC-BY».

OLD:
```
(<em data-end="1218" data-start="1192">
```
NEW:
```
αντί για τη συνηθισμένη αριθμητική Peano (<em data-end="1218" data-start="1192">
```
Evidence: IMPAN: «instead of the usual choice of Peano Arithmetic, we take the theory of hereditarily finite sets as the basis for the presentation».

OLD:
```
<div style="text-align: justify;">Αυτή η προσέγγιση προσφέρει έναν <strong data-end="1266" data-start="1257">κομψό</strong> και <strong data-end="1279" data-start="1271">απλό</strong> τρόπο παρουσίασης των θεωρημάτων,</div><div style="text-align: justify;">καθιστώντας την ιδανική για όσους θέλουν να τα κατανοήσουν <strong data-end="1397" data-start="1375">χωρίς να βυθιστούν</strong> σε υπερβολικά τεχνικές λεπτομέρειες.</div>
```
NEW:
```
<div style="text-align: justify;">Πρόκειται για επιστημονική εργασία 58 σελίδων με πλήρεις αποδείξεις, όχι για εκλαϊκευτικό άρθρο.</div>
```
Evidence: Το «ιδανική για όσους θέλουν … χωρίς τεχνικές λεπτομέρειες» δεν στηρίζεται πουθενά· είναι εργασία με πλήρεις αποδείξεις, σελ. 1-58 (IMPAN).

OLD:
```
Σε κάθε συνεπές, επαρκώς ισχυρό τυπικό σύστημα που περιγράφει την αριθμητική,
```
NEW:
```
Σε κάθε συνεπές τυπικό σύστημα που περιέχει τη στοιχειώδη αριθμητική και του οποίου τα αξιώματα μπορεί να τα απαριθμήσει ένας αλγόριθμος,
```
Evidence: Έλειπε η υπόθεση. Wikipedia Gödel's_incompleteness_theorems: «no consistent system of axioms whose theorems can be listed by an effective procedure (i.e. an algorithm) is capable of proving all truths about the arithmetic of natural numbers».

OLD:
```
υπάρχουν αληθείς προτάσεις οι οποίες δεν
```
NEW:
```
υπάρχουν αληθείς προτάσεις για τους φυσικούς αριθμούς οι οποίες δεν
```
Evidence: Ίδια πηγή: «there will always be statements about natural numbers that are true, but that are unprovable within the system».

OLD:
```
Όσο ισχυρό κι αν είναι ένα τυπικό μαθηματικό σύστημα, 
```
NEW:
```
Όσο ισχυρό κι αν είναι ένα τέτοιο σύστημα, 
```
Evidence: Χωρίς τις υποθέσεις ο ισχυρισμός είναι λάθος (π.χ. το σύνολο όλων των αληθών αριθμητικών προτάσεων, ή ένα αντιφατικό σύστημα).

OLD:
```
alt="📜 Τα Θεωρήματα Μη Πληρότητας του Gödel — Μια Συναρπαστική Αυτοτελής Παρουσίαση"
```
NEW:
```
alt="Ο Kurt Gödel και η επιγραφή «Gödel’s Incompleteness Theorems»"
```
Evidence: Emoji και παλιός τίτλος στο alt.

## 22 — Θεώρημα Beardwood–Halton–Hammersley: Η συντομότερη διαδρομή από n τυχαία σημεία
OLD:
```
<div style="text-align: justify;"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Jillian+Beardwood&amp;bbid=7136655045781905113&amp;bpid=5161520566807151771" target="_blank">Jillian Beardwood</a> and <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=John+H.+Halton&amp;bbid=7136655045781905113&amp;bpid=5161520566807151771" target="_blank">John H. Halton</a> were D.Phil. students of <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=John+M.+Hammersley&amp;bbid=7136655045781905113&amp;bpid=5161520566807151771" target="_blank">John M. Hammersley</a> (1920–2004) at <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Oxford&amp;bbid=7136655045781905113&amp;bpid=5161520566807151771" target="_blank">Oxford</a> during the <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Oxford+1950s&amp;bbid=7136655045781905113&amp;bpid=5161520566807151771" target="_blank">1950s</a>.</div><div style="text-align: justify;"><i>Click on the image.</i></div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;">Πόσο μήκος έχει η συντομότερη κλειστή διαδρομή που περνά από \(n\) τυχαία σημεία; Το θεώρημα απαντά για μεγάλα \(n\).</p><p style="text-align: justify;"><strong>Θεώρημα.</strong> Έστω \(X_1,\dots,X_n\) ανεξάρτητα και ισόνομα τυχαία σημεία του \(\mathbb R^d\), \(d\ge 2\), με φραγμένο φορέα, και \(L_n\) το μήκος της συντομότερης κλειστής διαδρομής από όλα τα σημεία. Τότε, με πιθανότητα 1,</p>\[\frac{L_n}{n^{(d-1)/d}}\;\longrightarrow\;\beta_d\int_{\mathbb R^d} f(x)^{(d-1)/d}\,dx ,\]<p style="text-align: justify;">όπου \(f\) η πυκνότητα του απολύτως συνεχούς μέρους της κατανομής και \(\beta_d\) σταθερά που εξαρτάται μόνο από τη διάσταση.</p><p style="text-align: justify;">Για ομοιόμορφα σημεία στο μοναδιαίο τετράγωνο το ολοκλήρωμα είναι 1, άρα \(L_n\approx\beta_2\sqrt n\). Η ακριβής τιμή του \(\beta_2\) δεν δίνεται από το θεώρημα· οι προσομοιώσεις δείχνουν περίπου 0,712.</p><p style="text-align: justify;"><strong>Η εικόνα.</strong> Οι 214 κουκκίδες είναι πρώτοι αριθμοί σε πλέγμα \(210\times210\) διαδοχικών ακεραίων και η βέλτιστη διαδρομή, από το πρόγραμμα Concorde, έχει μήκος 2287. Παρότι τα σημεία δεν είναι τυχαία, \(2287/(210\sqrt{214})\approx0{,}74\).</p><p style="text-align: justify;">Οι Jillian Beardwood και John H. Halton ήταν διδακτορικοί φοιτητές του John M. Hammersley (1920–2004) στην Οξφόρδη· η κοινή εργασία τους εκδόθηκε το 1959.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/OR/BHH/TotDBHH.pdf: «Ln/n^(d−1)/d → βd ∫ f(x)^(d−1)/d dx, with probability 1», «The grid displays 210² consecutive integers ... 214 are prime numbers ... It has length 2287 units», «best current estimates, based on simulations, range from 0.7119 to 0.7124». Δεύτερη πηγή: Wikipedia Travelling_salesman_problem («In 1959, Jillian Beardwood, J.H. Halton, and John Hammersley published ... The Shortest Path Through Many Points»). Υπολογισμός: 2287/(210*sqrt 214)=0.744457626240668972776574231028. Η εικόνα γράφει «The tour contains 214 edges with a combined length of 2287». d≥2: για d=1 ο εκθέτης είναι 0.

OLD:
```
alt="THEOREM OF THE DAY: The Beardwood–Halton–Hammersley Theorem"
```
NEW:
```
alt="Παράθυρο του προγράμματος Concorde με τη συντομότερη κλειστή διαδρομή από 214 σημεία"
```
Evidence: Περιγραφή εικόνας.

## 23 — Μικρό θεώρημα του Fermat: aᵖ⁻¹ ≡ 1 (mod p) με κύβους του Rubik
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">If p is a <a href="https://www.google.com/search?ved=1t:260882&amp;q=define+prime+number&amp;bbid=7136655045781905113&amp;bpid=7864833077722915388">prime number</a>, then $$a^{p −1} ≡ 1 (mod p )$$ for any <a href="https://www.google.com/search?ved=1t:260882&amp;q=define+positive+integer&amp;bbid=7136655045781905113&amp;bpid=7864833077722915388">positive integer</a> a not divisible by p.</div>
```
NEW:
```
<p style="text-align: justify;"><strong>Θεώρημα.</strong> Αν ο \(p\) είναι πρώτος αριθμός και ο θετικός ακέραιος \(a\) δεν διαιρείται με τον \(p\), τότε</p>\[a^{p-1}\equiv 1\pmod p .\]
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/NumberTheory/FermatsLittle/TotDLittleFermat.pdf: «If p is a prime number, then a^(p−1) ≡ 1 (mod p) for any positive integer a not divisible by p.» Επιβεβαίωση Wikipedia Fermat's_little_theorem. Το «(mod p )» μέσα στα $$ έβγαινε με πλάγια m·o·d.

OLD:
```
<div style="text-align: center;"><i>Click on the image.</i></div><div style="text-align: justify;"><a href="https://www.google.com/search?ved=1t:260882&amp;q=Fermat&amp;bbid=7136655045781905113&amp;bpid=7864833077722915388">Fermat</a> announced this result in <a href="https://www.google.com/search?ved=1t:260882&amp;q=1640+Fermat%27s+Last+Theorem&amp;bbid=7136655045781905113&amp;bpid=7864833077722915388">1640</a>, in a letter to a fellow civil servant <a href="https://www.google.com/search?ved=1t:260882&amp;q=Frenicle+de+Bessy&amp;bbid=7136655045781905113&amp;bpid=7864833077722915388">Frenicle de Bessy</a>. As with his ‘<a href="https://www.google.com/search?ved=1t:260882&amp;q=Fermat%27s+Last+Theorem&amp;bbid=7136655045781905113&amp;bpid=7864833077722915388">Last Theorem</a>’ he ´ claimed that he had a proof but that it was too long to supply. In this case, however, the challenge was more tractable: Leonhard Euler supplied a proof almost 100 years later which, as a matter of fact, echoed one in an unpublished manuscript of Gottfried Wilhelm von Leibniz, dating from around 1680</div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Η εικόνα.</strong> Για \(p=5\): ένας κύβος του Rubik \(3\times3\times3\), αν τον φανταστούμε συμπαγή, έχει \(3^3=27\) μικρά κυβάκια. Οι τρεις κύβοι μαζί έχουν \(3^4=81=16\cdot5+1\)· αν τα πάρουμε ανά πέντε, περισσεύει ακριβώς ένα. Το ίδιο συμβαίνει με δύο κύβους \(2\times2\times2\) (\(2^4=16\)) και με τέσσερις \(4\times4\times4\) (\(4^4=256\)), όχι όμως για \(a=5\), όπου το υπόλοιπο είναι 0.</p><p style="text-align: justify;"><strong>Το αντίστροφο δεν ισχύει:</strong> για τον σύνθετο \(561=3\cdot11\cdot17\) είναι \(a^{560}\equiv1\pmod{561}\) για κάθε \(a\) πρώτο προς τον 561.</p><p style="text-align: justify;">Ο Fermat διατύπωσε το θεώρημα το 1640 σε επιστολή προς τον Frénicle de Bessy, λέγοντας ότι έχει απόδειξη αλλά είναι πολύ μεγάλη για να τη στείλει. Την πρώτη δημοσιευμένη απόδειξη έδωσε ο Euler το 1736· παρόμοια υπήρχε σε ανέκδοτο χειρόγραφο του Leibniz, γύρω στο 1680.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/NumberTheory/FermatsLittle/TotDLittleFermat.pdf: «For three standard 3×3 cubes ... we will eventually be left with precisely one little cube remaining», «Fermat announced this result in 1640, in a letter to a fellow civil servant Frénicle de Bessy ... claimed that he had a proof but that it was too long to supply ... unpublished manuscript of ... Leibniz, dating from around 1680». Wikipedia: «Euler provided the first published proof in 1736», «letter dated October 18, 1640». Υπολογισμός: a^4 mod 5 = 1,1,1,1,0 για a=1..5· 81 mod 5 = 1· ο μικρότερος σύνθετος n με a^(n−1)≡1 για όλα τα a πρώτα προς αυτόν είναι ο 561. Διορθώθηκε το «he ´ claimed».

OLD:
```
alt="THEOREM OF THE DAY: Theorem (Fermat’s Little Theorem)"
```
NEW:
```
alt="Τρεις κύβοι του Rubik 3×3×3"
```
Evidence: Περιγραφή εικόνας.

## 24 — Θεώρημα Hanani–Tutte: Επίπεδοι γράφοι και άρτιο πλήθος τομών των ακμών
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=planar+graph+definition&amp;bbid=7136655045781905113&amp;bpid=7713372410528611186" target="_blank">A graph is planar</a> if and only if it has a drawing in which all pairs of <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+vertex-disjoint+edges&amp;bbid=7136655045781905113&amp;bpid=7713372410528611186" target="_blank">vertex-disjoint edges</a> cross an even number of times.</div>
```
NEW:
```
<p style="text-align: justify;"><strong>Θεώρημα.</strong> Ένας (πεπερασμένος) γράφος είναι επίπεδος, δηλαδή σχεδιάζεται χωρίς να τέμνονται οι ακμές του, αν και μόνο αν έχει ένα σχέδιο στο επίπεδο όπου κάθε δύο ακμές <em>χωρίς κοινό άκρο</em> τέμνονται άρτιο πλήθος φορών (0, 2, 4, …).</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/CombinatorialTheory/HananiTutte/TotDHananiTutte.pdf: «A graph is planar if and only if it has a drawing in which all pairs of vertex-disjoint edges cross an even number of times.» Ίδια διατύπωση στη Wikipedia, Hanani–Tutte_theorem.

OLD:
```
<div style="text-align: center;"><i>Click on the image.</i></div><div style="text-align: justify;">The theorem is named after Haim Hanani (1934) and Bill Tutte (1970) who rediscovered it and invented the <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=algebraic+setting+graph+theory&amp;bbid=7136655045781905113&amp;bpid=7713372410528611186" target="_blank">algebraic setting</a>.</div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;">Το ένα σκέλος είναι προφανές, αφού το 0 είναι άρτιος. Για το άλλο: σε κάθε σχέδιο του \(K_5\) και του \(K_{3,3}\) υπάρχουν δύο ακμές χωρίς κοινό άκρο που τέμνονται περιττές φορές, και από το θεώρημα του Kuratowski αυτό μεταφέρεται σε κάθε μη επίπεδο γράφο. Για παράδειγμα, στο \(K_5\) ως πεντάγωνο με τις διαγωνίους του υπάρχουν 5 ζεύγη διαγωνίων χωρίς κοινό άκρο και το καθένα τέμνεται μία φορά.</p><p style="text-align: justify;"><strong>Η εικόνα</strong> δείχνει ένα σχέδιο με τις ακμές \(e,f,g,h\). Μια «κίνηση» \((f,\alpha)\) τραβά την ακμή \(f\) ώστε να περάσει πάνω από την κορυφή \(\alpha\): έτσι αλλάζει η ισοτιμία των τομών της \(f\) μόνο με τις ακμές που ξεκινούν από την \(\alpha\). Από εδώ προκύπτει ένα αλγεβρικό κριτήριο: ο γράφος είναι επίπεδος ακριβώς όταν έχει λύση ένα γραμμικό σύστημα modulo 2.</p><p style="text-align: justify;">Το θεώρημα φέρει τα ονόματα του Haim Hanani (1934) και του Bill Tutte, που το διατύπωσε ρητά το 1970.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/CombinatorialTheory/HananiTutte/TotDHananiTutte.pdf: «any drawing of K5 or K33 must contain a pair of vertex-disjoint edges which cross an odd number of times ... by Kuratowski's theorem», «add one, modulo 2, to iD(e,f) if and only if edge f is incident with v», «G is planar if and only the system of equations ... have a solution modulo 2». Wikipedia: «Haim Hanani, who proved in 1934 that every drawing of ... K5 and K3,3 has a pair of edges with an odd number of crossings, and after W. T. Tutte, who stated the full theorem explicitly in 1970». Υπολογισμός K5: ζεύγη ακμών χωρίς κοινό άκρο που τέμνονται = 5, από μία φορά το καθένα.

OLD:
```
alt="THEOREM OF THE DAY: The Hanani–Tutte Theorem"
```
NEW:
```
alt="Σχέδιο γράφου με κορυφές α, β, γ, δ, ε, ζ, ακμές e, f, g, h και τις κινήσεις (f,α), (g,γ), (h,α)"
```
Evidence: Περιγραφή εικόνας.

## 25 — Θεώρημα του Cameron: Πεπερασμένοι οι γράφοι με συμμετρία ως προς την απόσταση
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">For any integer k &gt; 2 there exist only finitely many finite distance-transitive k-regular graphs.</div>
```
NEW:
```
<p style="text-align: justify;"><strong>Θεώρημα (Cameron, 1982).</strong> Για κάθε ακέραιο \(k\gt 2\) υπάρχουν μόνο πεπερασμένοι το πλήθος πεπερασμένοι συνεκτικοί γράφοι που είναι \(k\)-κανονικοί και μεταβατικοί ως προς την απόσταση (distance-transitive).</p><p style="text-align: justify;"><strong>Τι σημαίνουν οι όροι.</strong> Στον \(k\)-κανονικό γράφο κάθε κορυφή έχει ακριβώς \(k\) γείτονες. Μεταβατικός ως προς την απόσταση σημαίνει: αν οι κορυφές \(a,b\) απέχουν όσο και οι \(c,d\), υπάρχει συμμετρία του γράφου που στέλνει την \(a\) στη \(c\) και τη \(b\) στη \(d\). Τέτοιος είναι ο γράφος του κύβου. Η υπόθεση \(k\gt2\) χρειάζεται: για \(k=2\) κάθε πολύγωνο (κύκλος) έχει αυτή την ιδιότητα, άρα υπάρχουν άπειροι.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/CombinatorialTheory/DTransitive/TotDDTransitive.pdf: «For any integer k > 2 there exist only finitely many finite distance-transitive k-regular graphs»· ορισμός στην ίδια σελίδα. Συνεκτικότητα: Wikipedia Distance-transitive_graph, «there are only 12 finite connected trivalent distance-transitive graphs». Υπολογισμός για k=2: κύκλοι C3–C12 μεταβατικοί ως προς την απόσταση: True.

OLD:
```
<div style="text-align: center;"><i>Click on the image.</i></div><div style="text-align: justify;"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Norman+Biggs&amp;bbid=7136655045781905113&amp;bpid=1420750853968546788" target="_blank">Norman Biggs</a> and <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Derek+H.+Smith&amp;bbid=7136655045781905113&amp;bpid=1420750853968546788" target="_blank">Derek H. Smith</a> proved in 1971 that there are exactly twelve 3-regular distance transitive graphs. It is at first
sight very surprising that even a strong condition on symmetry should defeat the variety available in arbitrarily large graphs.
<a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Peter+Cameron+mathematician&amp;bbid=7136655045781905113&amp;bpid=1420750853968546788" target="_blank">Peter Cameron</a>’s deep theorem (1982) shows that this defeat applies even when arbitrarily many adjacencies are allowed.</div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Η εικόνα</strong> δείχνει τον γράφο των Biggs και Smith: 102 κορυφές σε έξι κύκλους των 17, με τρεις γείτονες η καθεμία. Είναι ο μεγαλύτερος από τους 3-κανονικούς γράφους αυτού του είδους· οι Norman Biggs και Derek H. Smith απέδειξαν το 1971 ότι αυτοί είναι ακριβώς δώδεκα. Το θεώρημα του Peter Cameron δείχνει ότι το πλήθος μένει πεπερασμένο και για οποιονδήποτε μεγαλύτερο αριθμό γειτόνων.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/CombinatorialTheory/DTransitive/TotDDTransitive.pdf: «The Biggs–Smith graph in the centre is the largest. It has 102 vertices», «Norman Biggs and Derek H. Smith proved in 1971 that there are exactly twelve 3-regular distance transitive graphs», «Peter Cameron's deep theorem (1982)». Υπολογισμός (networkx): 102 κορυφές, βαθμός 3, διάμετρος 7, πίνακας τομών {3,2,2,2,1,1,1;1,1,1,1,1,1,3}, ίδιος με της Wikipedia.

OLD:
```
alt="THEOREM OF THE DAY: Cameron’s Theorem on Distance Transitive Graphs"
```
NEW:
```
alt="Ο γράφος Biggs–Smith με 102 κορυφές σε έξι ομόκεντρους κύκλους"
```
Evidence: Περιγραφή εικόνας.

## 26 — Κανόνας του Cramer: Λύση γραμμικού συστήματος με ορίζουσες και ένα τετράπλευρο
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><i>Click on the image.</i></div><div style="text-align: justify;"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Gabriel+Cramer&amp;bbid=7136655045781905113&amp;bpid=3809435111260888997" target="_blank">Gabriel Cramer</a>, a Swiss mathematician contemporary with <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Leonhard+Euler&amp;bbid=7136655045781905113&amp;bpid=3809435111260888997" target="_blank">Leonhard Euler</a>, invented this rule in the form of a method for writing down explicit solutions of <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+sets+of+linear+equations&amp;bbid=7136655045781905113&amp;bpid=3809435111260888997" target="_blank">sets of linear equations</a>. It first appeared as an appendix to <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Cramer%27s+Introduction+a+l%27analyse+des+lignes+courbes+algebraiques&amp;bbid=7136655045781905113&amp;bpid=3809435111260888997" target="_blank">Cramer’s influential 1750 text</a> <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Introduction+a+l%27analyse+des+lignes+courbes+algebraiques+Gabriel+Cramer&amp;bbid=7136655045781905113&amp;bpid=3809435111260888997" target="_blank">Introduction `a l’analyse des lignes courbes alg´ebraique</a> and has remained textbook material every since.</div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Ο κανόνας.</strong> Έστω το γραμμικό σύστημα \(Ax=b\) με \(n\) εξισώσεις, \(n\) αγνώστους και \(\det A\ne0\). Τότε έχει μοναδική λύση</p>\[x_j=\frac{\det A_j}{\det A},\qquad j=1,\dots,n,\]<p style="text-align: justify;">όπου ο πίνακας \(A_j\) προκύπτει από τον \(A\) αν στη θέση της \(j\)-οστής στήλης βάλουμε τη στήλη \(b\). Η σελίδα του Theorem of the Day δίνει την ισοδύναμη ταυτότητα \(XC^{T}=(\det X)\,I_n\), με \(C\) τον πίνακα των αλγεβρικών συμπληρωμάτων του \(X\).</p><p style="text-align: justify;"><strong>Παράδειγμα.</strong> Για το σύστημα \(2x+y=5,\ x+3y=10\) οι τρεις ορίζουσες είναι \(5,\ 5,\ 15\), άρα \(x=1,\ y=3\).</p><p style="text-align: justify;"><strong>Η εικόνα.</strong> Από την ταυτότητα προκύπτει μια γεωμετρική σχέση για κάθε κυρτό τετράπλευρο \(ABCD\), όπου \(x_0,x_1,x_2,x_3\) οι τετμημένες των \(A,B,C,D\) και \(|\cdot|\) το εμβαδόν:</p>\[\begin{aligned}&amp;x_0|BCD|+x_2|ABD|\\&amp;\quad=x_1|ACD|+x_3|ABC| .\end{aligned}\]<p style="text-align: justify;">Ο Ελβετός Gabriel Cramer δημοσίευσε τον κανόνα το 1750, σε παράρτημα του βιβλίου του <em>Introduction à l’analyse des lignes courbes algébriques</em>. Ειδικές περιπτώσεις είχε δημοσιεύσει ο Colin Maclaurin το 1748.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/Algebra/Cramer/TotDCramer.pdf: «XC^T = In det X», «x0|BCD| + x2|ABD| = x1|ACD| + x3|ABC|», «It first appeared as an appendix to Cramer's influential 1750 text». Wikipedia Cramer's_rule: «published the rule for an arbitrary number of unknowns in 1750, although Colin Maclaurin also published special cases of the rule in 1748»· τίτλος «Introduction à l'Analyse des lignes Courbes algébriques». Υπολογισμός sympy: ταυτότητα 4×4 True· για A(0,0),B(4,1),C(3,4),D(−2,5) τα εμβαδά BCD,ABD,ACD,ABC είναι 7, 11, 23/2, 13/2 και οι δύο διαφορές (x και y) είναι 0· ορίζουσες 5, 5, 15. Χαλασμένοι χαρακτήρες «`a l’», «alg´ebraique», «every since» φεύγουν.

OLD:
```
alt="THEOREM OF THE DAY: Cramer’s Rule"
```
NEW:
```
alt="Τετράπλευρο ABCD με τις συντεταγμένες των κορυφών και τις δύο διαγωνίους του"
```
Evidence: Περιγραφή εικόνας.

## 27 — Θεώρημα του Lochs: Πόσα δεκαδικά ψηφία δίνει κάθε όρος ενός συνεχούς κλάσματος
OLD:
```
<h2>Το Θεώρημα Lochs: Continued Fractions vs Δεκαδική Ανάπτυξη</h2>
```
NEW:
```
<h2>Το θεώρημα του Lochs: Συνεχή κλάσματα και δεκαδικά ψηφία</h2>
```
Evidence: Αγγλικά μέσα σε ελληνική επικεφαλίδα.

OLD:
```
Το <strong>Lochs’ theorem</strong> αφορά την ταχύτητα με την οποία η συνέχιση
continued fraction ενός τυπικού πραγματικού αριθμού αποδίδει δεκαδικά ψηφία.
```
NEW:
```
Το <strong>θεώρημα του Lochs</strong> (Gustav Lochs, 1964) συγκρίνει δύο τρόπους γραφής ενός «τυπικού» πραγματικού αριθμού: πόσους όρους του συνεχούς κλάσματός του χρειαζόμαστε για να βρούμε τα πρώτα δεκαδικά του ψηφία.
```
Evidence: Ασύντακτη πρόταση. Wikipedia Lochs's_theorem: «A proof of the theorem was published in 1964 by Gustav Lochs».

OLD:
```
είναι οι όροι continued fraction
που απαιτούνται για να καθορίσουν τις πρώτες \(n\) δεκαδικές θέσεις, τότε:
```
NEW:
```
είναι το πλήθος των όρων του συνεχούς κλάσματος που απαιτούνται για να καθοριστούν τα πρώτα \(n\) δεκαδικά ψηφία, τότε:
```
Evidence: Αγγλικό υπόλειμμα· το m είναι πλήθος.

OLD:
```
Για σχεδόν όλους τους \(x \in (0,1)\)
```
NEW:
```
Για σχεδόν όλους τους αριθμούς \(x \in (0,1)\)
```
Evidence: Γλωσσικό.

OLD:
```
\approx 0.97027014
```
NEW:
```
\approx 0{,}97027011
```
Evidence: mpmath: 6 ln2 ln10/π² = 0.97027011439203392574. OEIS A086819: 0.97027011439203392574025601921…, MathWorld LochsTheorem: 0.970270114392... Το 0.97027014 είναι τυπογραφικό λάθος (υπάρχει και στη Wikipedia).

OLD:
```
Αυτό σημαίνει ότι κατά μέσο όρο, κάθε όρος continued fraction προσθέτει
περίπου **ένα ακόμα δεκαδικό ψηφίο ακρίβειας**.
```
NEW:
```
Αυτό σημαίνει ότι κατά μέσο όρο κάθε όρος του συνεχούς κλάσματος δίνει περίπου <strong>ένα ακόμη σωστό δεκαδικό ψηφίο</strong>.
```
Evidence: Ωμό markdown «**», αγγλικά. 1/0,97027011… ≈ 1,03 ψηφία ανά όρο (Wikipedia: ≈ 1.03064083).

OLD:
```
<h3>🌟 Εξαίρεση: Η Χρυσή Τομή</h3>
```
NEW:
```
<h3>Εξαίρεση: Η χρυσή τομή</h3>
```
Evidence: Emoji.

OLD:
```
Η χρυσή τομή \( \phi = [1;1,1,1,\dots] \) απαιτεί περίπου **2,39 συνεχείς κλάσεις**
για κάθε δεκαδικό ψηφίο — δηλαδή πολύ πιο αργή σύγκλιση από τη γενική περίπτωση :contentReference[oaicite:7]{index=7}.
```
NEW:
```
Η χρυσή τομή \( \varphi = [1;1,1,1,\dots] \) απαιτεί κατά μέσο όρο περίπου <strong>2,39 όρους</strong> για κάθε δεκαδικό ψηφίο (ακριβέστερα \( \frac{\ln 10}{2\ln\varphi}\approx 2{,}3925 \)). Συγκλίνει δηλαδή πολύ πιο αργά από την τυπική περίπτωση, επειδή όλοι οι όροι της είναι ίσοι με 1, τη μικρότερη δυνατή τιμή.
```
Evidence: Υπόλειμμα «:contentReference[oaicite:7]», «συνεχείς κλάσεις». mpmath: ln10/(2 ln φ)=2.3924859833908329857· Wikipedia: 1/log10(1+φ) ≈ 2.39248598, «whose continued fraction terms are all ones, the smallest possible».

OLD:
```
target="_blank">Wikipedia: Lochs’ theorem</a>
```
NEW:
```
target="_blank">Wikipedia: Lochs’s theorem (στα αγγλικά)</a>
```
Evidence: Γλώσσα του συνδέσμου.

OLD:
```
target="_blank">MathWorld: Lochs’ Theorem</a>
```
NEW:
```
target="_blank">MathWorld: Lochs’ Theorem (στα αγγλικά)</a>
```
Evidence: Γλώσσα του συνδέσμου.

OLD:
```
alt="Το Θεώρημα Lochs: Continued Fractions vs Δεκαδική Ανάπτυξη"
```
NEW:
```
alt="Επιγραφή «Continued Fractions» και ένα συνεχές κλάσμα με όρους a₀, a₁, a₂"
```
Evidence: Περιγραφή εικόνας.

## 28 — Πρωτόγονες Πυθαγόρειες τριάδες: Έξι ιδιότητες για πλευρές και εμβαδόν
OLD:
```
μπορεί να εκφραστεί με τη μορφή:
```
NEW:
```
μπορεί να εκφραστεί (αν χρειαστεί, αλλάζοντας τη σειρά των \(a\) και \(b\)) με τη μορφή:
```
Evidence: Με b=2mn ο b είναι πάντα άρτιος, άρα η (4, 3, 5) θέλει εναλλαγή των καθέτων.

OLD:
```
σχετικώς πρώτοι ακέραιοι</strong>
```
NEW:
```
σχετικώς πρώτοι θετικοί ακέραιοι</strong> με \(m\gt n\)
```
Evidence: Χωρίς m>n>0 βγαίνουν μη θετικές πλευρές (π.χ. m=1, n=2: a=−3).

OLD:
```
απέδειξε ότι το εμβαδόν ενός Πυθαγορείου τριγώνου
```
NEW:
```
απέδειξε ότι το εμβαδόν ενός Πυθαγορείου τριγώνου (πρωτόγονου ή όχι)
```
Evidence: Wikipedia Fermat's_right_triangle_theorem: «published in 1670 among the works of Pierre de Fermat ... It is the only complete proof given by Fermat». Έλεγχος m<150: ιδιότητες 1–6 όλες True.

OLD:
```
με δύο πλευρές που να έχουν μήκη τέλειων τετραγώνων.
```
NEW:
```
με δύο πλευρές που να έχουν μήκη τέλεια τετράγωνα.</p><p>Παράδειγμα: για \(m=2,\ n=1\) παίρνουμε την τριάδα \((3,4,5)\) με εμβαδόν \(6\) και για \(m=3,\ n=2\) την \((5,12,13)\) με εμβαδόν \(30\). Οι πρωτόγονες τριάδες είναι άπειρες, αφού υπάρχουν άπειρα τέτοια ζεύγη \(m,n\).
```
Evidence: Γλωσσικό· προστέθηκε παράδειγμα (3²+4²=5², 3·4/2=6· 5²+12²=13², 5·12/2=30) και η μόνη επιπλέον πληροφορία της διπλής ανάρτησης.

OLD:
```
alt="Πυθαγόρειες Τριάδες - Βασικές Ιδιότητες"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο με κάθετες 2mn και m²−n² και υποτείνουσα m²+n²"
```
Evidence: Περιγραφή εικόνας.

## 29 — Θεώρημα του Pick: Εμβαδόν πολυγώνου σε πλέγμα με τον τύπο I + B/2 − 1
OLD:
```
Το θεώρημα του Pick δίνει έναν κομψό τύπο για το εμβαδόν τους,
```
NEW:
```
Το θεώρημα του Pick (Georg Pick, 1899) δίνει έναν κομψό τύπο για το εμβαδόν των απλών πολυγώνων πλέγματος, δηλαδή όσων δεν έχουν τρύπες και οι πλευρές τους δεν τέμνονται,
```
Evidence: Έλειπε η υπόθεση «απλό». Wikipedia Pick's_theorem: «a formula for the area of a simple polygon with integer vertex coordinates ... first described by Georg Alexander Pick in 1899».

OLD:
```
πάνω στο περίγραμμα του πολυγώνου</p>
```
NEW:
```
πάνω στο περίγραμμα του πολυγώνου (μαζί με τις κορυφές)</p>
```
Evidence: Ίδια πηγή: «including both vertices and points along the sides».

OLD:
```
📌 <b>Παράδειγμα:</b>
```
NEW:
```
<b>Παράδειγμα:</b>
```
Evidence: Emoji.

OLD:
```
Αν ένα πολύγωνο έχει&nbsp;
```
NEW:
```
Το πολύγωνο της εικόνας έχει&nbsp;
```
Evidence: Μέτρηση στην εικόνα: κορυφές (0,0),(1,1),(3,2),(4,5),(5,6),(7,1),(6,0)· shoelace A=19, B=12, I=14.

OLD:
```
<mo>I=</mo><mn>14</mn></mrow><annotation encoding="application/x-tex">I = 5</annotation>
```
NEW:
```
<mi>I</mi><mo>=</mo><mn>14</mn></mrow><annotation encoding="application/x-tex">I = 14</annotation>
```
Evidence: Κρυφό κείμενο MathML έγραφε I = 5 αντί για 14 (το διαβάζουν αναγνώστες οθόνης και η αντιγραφή).

OLD:
```
<strong data-end="463" data-start="448">19 μονάδες²</strong>
```
NEW:
```
<strong data-end="463" data-start="448">19 τετραγωνικές μονάδες</strong>
```
Evidence: Γλωσσικό· A=19 επιβεβαιωμένο με shoelace.

OLD:
```
alt="Το Θεώρημα Pick: Υπολογισμός Εμβαδού Πολυγώνων σε Πλέγμα"
```
NEW:
```
alt="Επτάγωνο με κορυφές σε σημεία πλέγματος: 14 εσωτερικά σημεία και 12 στο περίγραμμα"
```
Evidence: Περιγραφή εικόνας.

## 30 — Γράφος που περιέχει όλα τα δέντρα με n κορυφές: Πόσες ακμές χρειάζεται;
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">Denote by <b>s(n) the minimum number </b>of edges a graph G on n vertices can have so that any tree on n vertices is isomorphic to some spanning tree of G. Then <b>s(n) ∼ cn log n</b> where c is a constant satisfying <b>1/2 ≤ c ≤ 5/ log 4</b>.</div>
```
NEW:
```
<p style="text-align: justify;">Πόσες ακμές χρειάζεται τουλάχιστον ένας γράφος με \(n\) κορυφές, για να περιέχει ως υπογράφο <em>κάθε</em> δέντρο με \(n\) κορυφές; Αν \(s(n)\) είναι αυτός ο ελάχιστος αριθμός, η τάξη μεγέθους του είναι \(n\ln n\): υπάρχουν σταθερές \(c_1,c_2\gt0\) ώστε για μεγάλα \(n\)</p>\[c_1\,n\ln n\le s(n)\le c_2\,n\ln n .\]<p style="text-align: justify;">Το κάτω φράγμα με \(c_1\) οσοδήποτε κοντά στο \(\tfrac12\) και το δυσκολότερο άνω φράγμα είναι των Fan Chung και Ron Graham.</p>
```
Evidence: Η ανάρτηση έγραφε «s(n) ∼ cn log n, 1/2 ≤ c ≤ 5/log 4», όπως το PDF (https://www.theoremoftheday.org/CombinatorialTheory/Panarboreal/TotDPanarboreal.pdf). Το άνω φράγμα είχε σφάλμα στην απόδειξη: arXiv 2511.22358 «Frati, Hoffmann and Tóth [2023] discovered an error in the proof ... bringing the number of edges in G to 7/2 n log2 n + O(n)». Κάτω φράγμα: arXiv 2311.01488 «They showed that such a graph has at least ½ n log n edges»· απόδειξη στο PDF.

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Η εικόνα.</strong> Υπάρχουν 23 διαφορετικά δέντρα με 8 κορυφές. Ο πράσινος γράφος στο κέντρο έχει μόνο 13 ακμές και τα περιέχει όλα, άρα \(s(8)\le13\)· μάλιστα \(s(8)=13\).</p><p style="text-align: justify;"><strong>Νεότερα.</strong> Η σελίδα γράφει για τη σταθερά \(\tfrac12\le c\le 5/\ln4\approx3{,}61\), όμως στην απόδειξη του άνω φράγματος βρέθηκε αργότερα σφάλμα, που διορθώθηκε με κάπως μεγαλύτερη σταθερά. Το 2023 οι Győri, Li, Salia και Tompkins ανέβασαν το κάτω φράγμα σε \(n\ln n\) (για τον κύριο όρο). Τον Δεκέμβριο του 2026 οι He, Salia και Tompkins ανακοίνωσαν σε προδημοσίευση στο arXiv ότι \(s(n)=(1+o(1))\,n\ln n\)· η αξιολόγησή της συνεχίζεται.</p>
```
Evidence: PDF: «There are 23 unlabelled trees having 7 edges». Υπολογισμός (networkx): 23 δέντρα, ο γράφος της εικόνας έχει 13 ακμές και περιέχει και τα 23 (όλα True)· OEIS A004401: 0,1,2,4,6,8,11,13,… δηλαδή s(8)=13. arXiv 2311.01488: «we improve this lower estimate to n log n». arXiv 2612.11535 (7 Dec 2026), He, Salia, Tompkins: «We prove s(n)=(1+o(1)) n ln n». Τιμές mpmath: 5/ln4=3.6067376022224085184, 7/(2 ln2)=5.0494326431113719258.

OLD:
```
alt="THEOREM OF THE DAY: The Panarboreal Formula"
```
NEW:
```
alt="Τα 23 δέντρα με 8 κορυφές σε σπείρα και στο κέντρο ένας γράφος με 13 ακμές που τα περιέχει όλα"
```
Evidence: Περιγραφή εικόνας.

## 31 — Φράγμα του Schur: Πόσοι ανεξάρτητοι n×n πίνακες αντιμετατίθενται ανά δύο;
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">Over any field, a collection of linearly independent, mutually commuting <b>n × n matrices</b> can have cardinality at most <b>⌊n2/4⌋ + 1</b>.</div>
```
NEW:
```
<p style="text-align: justify;"><strong>Θεώρημα.</strong> Πάνω από οποιοδήποτε σώμα, ένα σύνολο γραμμικά ανεξάρτητων \(n\times n\) πινάκων που αντιμετατίθενται ανά δύο (\(AB=BA\)) έχει το πολύ</p>\[\left\lfloor\frac{n^2}{4}\right\rfloor+1\]<p style="text-align: justify;">στοιχεία, και το φράγμα αυτό επιτυγχάνεται για κάθε \(n\).</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/Algebra/SchurMatrix/TotDSchurMatrix.pdf: «Over any field, a collection of linearly independent, mutually commuting n × n matrices can have cardinality at most ⌊n2/4⌋ + 1» και κατασκευή που το πετυχαίνει. Δεύτερη πηγή arXiv 1608.04562. Το «n2/4» είχε χάσει τον εκθέτη.

OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Πώς επιτυγχάνεται.</strong> Παίρνουμε τους πίνακες που έχουν μία μόνο μονάδα κάπου στο πάνω δεξιά τμήμα διαστάσεων \(\lceil n/2\rceil\times\lfloor n/2\rfloor\) και παντού αλλού 0. Είναι \(\lfloor n^2/4\rfloor\), όλα τα γινόμενά τους είναι ο μηδενικός πίνακας, και μαζί με τον μοναδιαίο δίνουν \(\lfloor n^2/4\rfloor+1\).</p><p style="text-align: justify;"><strong>Η εικόνα.</strong> Ο κόκκινος πίνακας \(X\) και ο μπλε \(Y\) αντιμετατίθενται και περιγράφουν τις κόκκινες και τις μπλε ακμές ενός γράφου. Η ισότητα \(XY=YX\) σημαίνει ότι από μια κορυφή σε μια άλλη οι διαδρομές «κόκκινη, μετά μπλε» είναι όσες και οι «μπλε, μετά κόκκινη». Μαζί με τον \(I_3\) είναι τρεις ανεξάρτητοι πίνακες, όσους ακριβώς επιτρέπει το θεώρημα για \(n=3\).</p><p style="text-align: justify;">Το αποτέλεσμα το απέδειξε ο Issai Schur το 1905 και ο Nathan Jacobson το επέκτεινε το 1944 σε κάθε σώμα.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/Algebra/SchurMatrix/TotDSchurMatrix.pdf: κατασκευή με template, «two commuting matrices, X and Y, are interpreted as adjacency matrices», «Nathan Jacobson extended this to arbitrary fields in 1944». arXiv 1608.04562: «a classical theorem of Schur (1905), later generalized by Jacobson (1944) to all fields». Υπολογισμός: XY==YX True, τάξη {I,X,Y}=3, ⌊9/4⌋+1=3.

OLD:
```
alt="THEOREM OF THE DAY: Schur’s Commuting Matrices Bound"
```
NEW:
```
alt="Δύο πίνακες 3×3, κόκκινος και μπλε, και ο γράφος τριών κορυφών με τις αντίστοιχες ακμές"
```
Evidence: Περιγραφή εικόνας.

## 32 — Θεώρημα Heine–Borel: Γιατί το διάστημα [0, 1] είναι συμπαγές και το (0, 1) όχι
OLD:
```
<div style="text-align: justify;"><b>Theorem</b></div><div style="text-align: justify;">The interval [0, 1] is compact.</div>
```
NEW:
```
<p style="text-align: justify;"><strong>Θεώρημα.</strong> Το διάστημα \([0,1]\) είναι συμπαγές: από κάθε οικογένεια ανοικτών συνόλων που το καλύπτει μπορούμε να επιλέξουμε <em>πεπερασμένα</em> που το καλύπτουν επίσης. Γενικότερα, ένα υποσύνολο του \(\mathbb R^n\) είναι συμπαγές αν και μόνο αν είναι κλειστό και φραγμένο.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/Analysis/HeineBorel/TotDHeineBorel.pdf: «The interval [0, 1] is compact», «X is compact if any open cover contains a finite sub-collection of its open sets which still covers X», «by extension, any closed and bounded subset of Rn is compact». Το «αν και μόνο αν»: Wikipedia Heine–Borel_theorem.

OLD:
```
<div style="text-align: justify;"><i>Click on the image.</i></div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Γιατί χρειάζονται τα άκρα.</strong> Για το ανοικτό \((0,1)\) το θεώρημα δεν ισχύει. Τα διαστήματα</p>\[\left(\tfrac1n,\;1-\tfrac1n\right),\qquad n=3,4,5,\dots\]<p style="text-align: justify;">το καλύπτουν όλα μαζί, αλλά αν κρατήσουμε πεπερασμένα από αυτά, η ένωσή τους είναι το μεγαλύτερο από αυτά και αφήνει ακάλυπτα σημεία κοντά στο 0 και στο 1.</p><p style="text-align: justify;"><strong>Η εικόνα</strong> παρουσιάζει τα ανοικτά σύνολα σαν σύννεφα, χωρίς ακριβές περίγραμμα: ένα ροζ πάνω στον άξονα, από το 0 ως το 1, και πολλά γκρίζα που καλύπτουν ένα ορθογώνιο κουτί στον τρισδιάστατο χώρο.</p><p style="text-align: justify;">Την πρώτη μορφή του θεωρήματος απέδειξε ο Émile Borel το 1895, για αριθμήσιμες καλύψεις. Ο Eduard Heine είχε χρησιμοποιήσει νωρίτερα παρόμοιες τεχνικές, όπως πριν από αυτόν ο Dirichlet, στη μελέτη της ομοιόμορφης συνέχειας.</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/Analysis/HeineBorel/TotDHeineBorel.pdf: «The collection of open intervals (1/n, 1 − 1/n) covers (0, 1) but has no finite covering subcollection», «Think of an open set as like a cloud», «proved by Emile Borel in 1895». Wikipedia: «Émile Borel in 1895 was the first to state and prove a form of what is now called the Heine–Borel theorem. His formulation was restricted to countable covers», «Later Eduard Heine ... used similar techniques». n≥3 γιατί για n=1,2 το διάστημα είναι κενό.

OLD:
```
alt="THEOREM OF THE DAY: The Heine–Borel Theorem"
```
NEW:
```
alt="Σύννεφα που καλύπτουν ένα κουτί στον χώρο και ένα ροζ σύννεφο πάνω στο διάστημα από 0 ως 1"
```
Evidence: Περιγραφή εικόνας.

## 33 — Αρχή εγκλεισμού–αποκλεισμού: Ο τύπος και το πρόβλημα με τους 5 δεινόσαυρους
OLD:
```
<div style="text-align: justify;">This principle, almost self-evident but immensely versatile, traces back to <b>Abraham De Moivre in 1718</b>.</div><div style="text-align: justify;"><i>Click on the image.</i></div>
```
NEW:
```
<div style="text-align: center;"><i>Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</i></div><p style="text-align: justify;"><strong>Η αρχή.</strong> Για πεπερασμένα σύνολα \(A_1,\dots,A_n\) το πλήθος των στοιχείων της ένωσης είναι</p>\[\begin{aligned}&amp;|A_1\cup\cdots\cup A_n|\\&amp;\quad=\sum_i|A_i|-\sum_{i\lt j}|A_i\cap A_j|\\&amp;\quad+\sum_{i\lt j\lt k}|A_i\cap A_j\cap A_k|-\cdots\\&amp;\quad+(-1)^{n-1}|A_1\cap\cdots\cap A_n| .\end{aligned}\]<p style="text-align: justify;">Προσθέτουμε τα πλήθη των συνόλων, αφαιρούμε των τομών ανά δύο, προσθέτουμε των τομών ανά τρία και ούτω καθεξής. Για δύο σύνολα: \(|A\cup B|=|A|+|B|-|A\cap B|\).</p><p style="text-align: justify;"><strong>Η εικόνα.</strong> Κάθε πακέτο δημητριακών περιέχει τυχαία έναν από 5 δεινόσαυρους. Ανοίξαμε 10 πακέτα και ο δεινόσαυρος 3 δεν βρέθηκε ακόμη. Η πιθανότητα να έχουμε και τους πέντε μετά από 10 πακέτα είναι</p>\[\begin{aligned}&amp;\frac1{5^{10}}\sum_{k=0}^{4}(-1)^k\binom5k(5-k)^{10}\\&amp;\quad=\frac{5103000}{9765625}\approx 0{,}5225 .\end{aligned}\]<p style="text-align: justify;">Η ιδέα αποδίδεται στον Abraham de Moivre (1718).</p>
```
Evidence: Theorem of the Day PDF (WebFetch + pdftotext) https://www.theoremoftheday.org/CombinatorialTheory/InclExcl/TotDInclExcl.pdf: διατύπωση, «number of surjections = Σ(−1)^k C(n,k)(n−k)^m», «traces back to Abraham De Moivre in 1718». Wikipedia Inclusion–exclusion_principle: «This concept is attributed to Abraham de Moivre (1718)». Υπολογισμός: 5103000, 5^10=9765625, πηλίκο 0.5225472000· έλεγχος τύπου με απαρίθμηση 5→3: 150=150. Εικόνα: 1,2,4→1· 3,6,8→2· 5,9→5· 7,10→4.

OLD:
```
alt="THEOREM OF THE DAY: The Inclusion-Exclusion Principle"
```
NEW:
```
alt="Δέκα κουτιά με βέλη προς πέντε δεινόσαυρους· κανένα βέλος δεν δείχνει τον τρίτο"
```
Evidence: Περιγραφή εικόνας.

## TITLE 17: Πρώτοι της Sophie Germain: Οι p με 2p + 1 πρώτο και το θεώρημα του Fermat
## TITLE 18: Παραγοντοποίηση σε πρώτους: Μέθοδοι, ΜΚΔ, ΕΚΠ και το θεμελιώδες θεώρημα
## TITLE 19: Θεώρημα του σάντουιτς στο επίπεδο: Μία ευθεία διχοτομεί δύο σχήματα
## TITLE 20: Θεώρημα Pólya–Redfield: Χρωματισμοί τετραέδρου ως προς τις στροφές του
## TITLE 21: Θεωρήματα μη πληρότητας του Gödel: Διατύπωση και η εργασία του Świerczkowski
## TITLE 22: Θεώρημα Beardwood–Halton–Hammersley: Η συντομότερη διαδρομή από n τυχαία σημεία
## TITLE 23: Μικρό θεώρημα του Fermat: aᵖ⁻¹ ≡ 1 (mod p) με κύβους του Rubik
## TITLE 24: Θεώρημα Hanani–Tutte: Επίπεδοι γράφοι και άρτιο πλήθος τομών των ακμών
## TITLE 25: Θεώρημα του Cameron: Πεπερασμένοι οι γράφοι με συμμετρία ως προς την απόσταση
## TITLE 26: Κανόνας του Cramer: Λύση γραμμικού συστήματος με ορίζουσες και ένα τετράπλευρο
## TITLE 27: Θεώρημα του Lochs: Πόσα δεκαδικά ψηφία δίνει κάθε όρος ενός συνεχούς κλάσματος
## TITLE 28: Πρωτόγονες Πυθαγόρειες τριάδες: Έξι ιδιότητες για πλευρές και εμβαδόν
## TITLE 29: Θεώρημα του Pick: Εμβαδόν πολυγώνου σε πλέγμα με τον τύπο I + B/2 − 1
## TITLE 30: Γράφος που περιέχει όλα τα δέντρα με n κορυφές: Πόσες ακμές χρειάζεται;
## TITLE 31: Φράγμα του Schur: Πόσοι ανεξάρτητοι n×n πίνακες αντιμετατίθενται ανά δύο;
## TITLE 32: Θεώρημα Heine–Borel: Γιατί το διάστημα [0, 1] είναι συμπαγές και το (0, 1) όχι
## TITLE 33: Αρχή εγκλεισμού–αποκλεισμού: Ο τύπος και το πρόβλημα με τους 5 δεινόσαυρους

## DUP 28 6702775379657343345
KEEP #28 (8572119696057170091) / DELETE 6702775379657343345 (https://www.eisatopon.gr/2025/03/blog-post_7868.html, ζωντανό). Ίδιος τύπος με m, n και οι ίδιες ιδιότητες (άρτια πλευρά, 3, 5, εμβαδόν πολλαπλάσιο του 6, όχι τετράγωνο, όχι δύο πλευρές τετράγωνα). Το #28 είναι νεότερο και πιο ακριβές («κάθετη πλευρά» για το 2 και το 3, Fermat). Το μόνο δικό του παλιού («οι τριάδες είναι άπειρες») μεταφέρθηκε με edit στο #28.

## DUP 20 th8#8
KEEP #20 (388235833697536854) / DELETE th8#8 (4582952932669724575, https://www.eisatopon.gr/2024/03/theorem-of-day-polyaredfield.html, ζωντανό). Μόνο εικόνα και «Κάντε κλικ στην εικόνα» με σύνδεσμο στο ίδιο PDF (TotDPRET.pdf).

## DUP 23 th4#1
KEEP #23 (7864833077722915388) / DELETE th4#1 (2037252385485081880, https://www.eisatopon.gr/2024/12/theorem-of-day-fermats-little-theorem.html, ζωντανό). Μόνο εικόνα και «Click on the image» με σύνδεσμο στο ίδιο PDF (TotDLittleFermat.pdf).

## DUP 18 th2#43
KEEP #18 (4171240678055392440) / DELETE th2#43 (655144023589134749, https://www.eisatopon.gr/2025/07/blog-post_1203.html). Το #43 έχει τη διατύπωση, το παράδειγμα 24 και την ερώτηση για το 504, που βρίσκεται λυμένη στο #18. Το λήμμα του Ευκλείδη, το μόνο δικό του, μπήκε με edit στα ιστορικά του #18. Το #43 ανήκει στην άλλη ομάδα: να συμφωνήσει και η αναφορά της.

## IMG 28: κομμένη κάτω άκρη
Η εικόνα (444×269) είναι κομμένη: από την ετικέτα «2mn» κάτω από την οριζόντια κάθετη φαίνεται μόνο το πάνω μισό. Πρέπει να φαίνεται ολόκληρο το 2mn· τα m²−n² (κατακόρυφη κάθετη) και m²+n² (υποτείνουσα) είναι σωστά. Θέλει νέο σχήμα με λίγο χώρο κάτω από το τρίγωνο.

## UNVERIFIED
- Κανένα σημείο που να θέλει διόρθωση δεν έμεινε ανοιχτό.

## NOTES
- Οι OLD βγήκαν με πρόγραμμα από το ακατέργαστο 'content'. Μερικές (#17, #20, #22–#26, #33) περιέχουν ολόκληρους συνδέσμους google.com/search, επειδή το αγγλικό κείμενο αντικαθίσταται μαζί τους: τα edits πρέπει να εφαρμοστούν ΠΡΙΝ από την αφαίρεση των συνδέσμων Google.
- Και τα δέκα PDF του theoremoftheday.org ανοίγουν (20, 22, 23, 24, 25, 26, 30, 31, 32, 33): κανένα DEADLINK.
- #30: η εικόνα και το «s(8) ≤ 13» είναι σωστά. Το PDF έχει ξεπερασμένο φράγμα (5/log 4)· η σχέση c = 1 στηρίζεται μόνο στην προδημοσίευση arXiv 2612.11535 της 7.12.2026, γι' αυτό η προσεκτική διατύπωση.
- #18: ο RSA-896 παραγοντοποιήθηκε τον Σεπτέμβριο του 2026 (πηγή Wikipedia· ο παράγοντας ελέγχθηκε με διαίρεση).
- #18, άλλες αναρτήσεις: th1#49 (Gauss, ιστορικό), th9#27 (σύντομη, με το 1 και το λήμμα του Ευκλείδη) έχουν δικό τους περιεχόμενο. Τα th4#30 (δύο αγγλικές προτάσεις) και th8#24 (μόνο εικόνα) είναι φτωχά· να τα κρίνει όποιος έχει το th4/th8.
- #17: th6#40 (Germain's Theorem, εικόνα + σύνδεσμος), th5#7 (ταυτότητα), th1#47 (a⁴+4) και τα βιογραφικά είναι άλλο περιεχόμενο.
- #19: το 8171457638771744253 (2026/08/blog-post_400.html) αφορά τρία στερεά και την ιστορία (Steinhaus, Banach)· κρατάμε και τα δύο.
- #20: το th2#11 είναι η αναλυτική θεωρία, το #20 το παράδειγμα με το τετράεδρο· κρατάμε και τα δύο.
- #21: υπάρχουν πολλές αναρτήσεις για τον Gödel (th1#1, th1#4, th3#7, th3#26, th9#6, th9#7 …). Το #21 έχει μόνο δικό του την εργασία του Świerczkowski· κρατιέται γι' αυτό, γιατί οι διατυπώσεις υπάρχουν πληρέστερα στο th1#1.
- #23: πολλές ελληνικές αναρτήσεις για το μικρό θεώρημα του Fermat, αλλά καμία με το παράδειγμα των κύβων στον τίτλο της.
- #29: 5016046198633278418 (I=40), 1729508551292245251 (I=13, με ασκήσεις) και th8#35 έχουν άλλα σχήματα· τα th4#36, th8#27, th8#33 είναι μόνο εικόνες.
- #19 GIF: 70 καρέ, πέντε ζεύγη, όλα εντάξει. #20: το GIF έχει ένα καρέ.
- Οι εικόνες #18, #21, #27 είναι απλές αγγλικές επιγραφές, χωρίς λάθος.

## DESC
- 17: Ποιοι είναι οι πρώτοι αριθμοί της Sophie Germain, παραδείγματα και η σχέση τους με το Τελευταίο Θεώρημα του Fermat και την κρυπτογραφία.
- 18: Το θεμελιώδες θεώρημα της αριθμητικής, δέντρο παραγόντων, διαδοχικές διαιρέσεις, ΜΚΔ, ΕΚΠ, ιστορικά στοιχεία και η σχέση με το RSA.
- 19: Για δύο σχήματα στο επίπεδο υπάρχει πάντα ευθεία που τα διχοτομεί και τα δύο· πώς τη βρίσκουμε με δύο φωλιασμένες διχοτομήσεις.
- 20: Το θεώρημα απαρίθμησης Pólya–Redfield με τον δείκτη κύκλων και παράδειγμα τους χρωματισμούς κορυφών και ακμών του τετραέδρου.
- 21: Τα δύο θεωρήματα μη πληρότητας του Gödel με τις υποθέσεις τους και η ελεύθερα διαθέσιμη εργασία του Świerczkowski με πλήρεις αποδείξεις.
- 22: Πώς μεγαλώνει το μήκος της συντομότερης κλειστής διαδρομής από n τυχαία σημεία και τι δείχνει ένα παράδειγμα με 214 πρώτους αριθμούς.
- 23: Διατύπωση του μικρού θεωρήματος του Fermat, εξήγηση για p = 5 με κύβους του Rubik, ο αριθμός 561 και η ιστορία της απόδειξης.
- 24: Ένας γράφος είναι επίπεδος αν και μόνο αν σχεδιάζεται έτσι ώστε οι ακμές χωρίς κοινό άκρο να τέμνονται άρτιες φορές.
- 25: Για κάθε k > 2 υπάρχουν πεπερασμένοι μόνο k-κανονικοί γράφοι μεταβατικοί ως προς την απόσταση· στην εικόνα ο γράφος Biggs–Smith.
- 26: Ο κανόνας του Cramer για γραμμικά συστήματα, αριθμητικό παράδειγμα και μια σχέση εμβαδών σε κυρτό τετράπλευρο.
- 27: Κατά μέσο όρο κάθε όρος του συνεχούς κλάσματος δίνει περίπου ένα δεκαδικό ψηφίο· εξαίρεση είναι η χρυσή τομή.
- 28: Ο τύπος με τα m και n για τις πρωτόγονες Πυθαγόρειες τριάδες και έξι ιδιότητες για τη διαιρετότητα των πλευρών και το εμβαδόν.
- 29: Ο τύπος του Pick για το εμβαδόν απλού πολυγώνου πλέγματος, με εφαρμογή σε επτάγωνο με 14 εσωτερικά και 12 οριακά σημεία.
- 30: Ο ελάχιστος αριθμός ακμών ενός γράφου που περιέχει κάθε δέντρο με n κορυφές, το παράδειγμα n = 8 και τα νεότερα αποτελέσματα.
- 31: Το πολύ ⌊n²/4⌋ + 1 γραμμικά ανεξάρτητοι n×n πίνακες αντιμετατίθενται ανά δύο· κατασκευή και παράδειγμα με γράφο τριών κορυφών.
- 32: Η έννοια της συμπάγειας, το θεώρημα Heine–Borel για το [0, 1] και γιατί το ανοικτό διάστημα (0, 1) δεν είναι συμπαγές.
- 33: Ο τύπος εγκλεισμού–αποκλεισμού και η πιθανότητα να μαζέψουμε και τους πέντε δεινόσαυρους σε δέκα πακέτα δημητριακών.
