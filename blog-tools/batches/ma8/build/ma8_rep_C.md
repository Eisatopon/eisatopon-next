# ma8 group C: posts 52–77

## DUP ma8#58 7870193962928993479 ma8#57 3135331384396935042
KEEP ma8#58 7870193962928993479, DELETE ma8#57 3135331384396935042. Same news item (Zeki et al. 2014, brain scans of 15 mathematicians looking at 60 formulas); ma8#58 is longer and its picture works, the picture of ma8#57 is a 404. The only extra of ma8#57 (which formulas were rated most beautiful) goes into ma8#58 by an edit.

## DUP ma8#73 1771292507820889282 ma8#74 2357988396411282043
KEEP ma8#73 1771292507820889282, DELETE ma8#74 2357988396411282043. Same subject (Neptune found by calculation, 1846); ma8#74 has three sentences, all contained in ma8#73.

## DUP live 3881211711378644762 ma8#70 4438963792511965922
KEEP the live post 3881211711378644762 (https://www.eisatopon.gr/2012/02/blog-post_1209.html, curl 200), DELETE ma8#70 4438963792511965922. Same subject (Newton–Leibniz priority dispute); the live post is seven times longer and contains every point of ma8#70 (1684 paper without mention of Newton, the 1676 letters, independent discovery, isolation of British mathematics, funeral of Leibniz). Corrections for the live post are in ma8_live_C.md.

## DUP Leibniz group (first post in the index: ma8#76, therefore decided here)
DELETE ma8#76 2454805660019594613 (only a small photo of the Oxford statue, name misspelt).
DELETE ma8#82 3126624777447211547 (funeral of Leibniz: the same facts and the same quotation are in the live post 3881211711378644762; it also calls the secretary a woman).
DELETE ma8#83 2578544834603045153 (list of highlights, all of them in ma8#80 and ma8#79).
KEEP ma8#77 7555604443300123370 (magazine cover, own subject), ma8#78 421060540719770984 (a video, alive: own content, group D describes it), ma8#79 8474330983957016416 (life and offices), ma8#80 5413669691469981307 (works and ideas), ma8#81 7014381674647503555 (comparison with Newton), ma8#84 6282234383358917147 (manuscript).

Not duplicates: ma8#68 / live 2647719448416462882 (only the folium problem), ma8#71 / live 6545046993300045385 (only the printing of the Principia), ma8#66 / live 2058698592299036392 (distance teaching in general; one paragraph on the same study).
ma8#51 4061084677480994782 / ma8#52 7081198495527528379 are the same service of the University of Crete: group B decides (first post is ma8#51). My proposal: KEEP ma8#51, DELETE ma8#52, whose text is quoted in ma8#51. Edits for ma8#52 are given below in case it stays.

## DEADLINK 63
The lecture exists only behind www.psc.edu.gr (main link, nothing else in the post): the host no longer resolves (dns.google: «Status 2, Lame delegation at psc.edu.gr»; curl «Could not resolve host»). Post 7075068486803714146.

## 52 — the service «Λύση»
OLD:
```
<a href="http://fourier.math.uoc.gr/tmem">Μαθηματικών και Εφαρμοσμένων Μαθηματικών</a>&nbsp;στην
```
NEW:
```
Μαθηματικών και Εφαρμοσμένων Μαθηματικών του Πανεπιστημίου Κρήτης&nbsp;στην
```
Evidence: The link is dead in fact: https://fourier.math.uoc.gr/tmem/ answers «Nothing here.» (15 bytes). The university is named only in the last line of the post.

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
<span style="text-align: start;"><i><b><span style="color: #990000;">Κάντε κλικ στην εικόνα.</span></b></i></span></div>
```
NEW:
```
<div style="text-align: justify;">Η υπηρεσία λέγεται «<a href="http://lysi.math.uoc.gr/">Λύση</a>» και προσφέρεται δωρεάν. Περιγράφετε το πρόβλημα με email και η ομάδα αναζητεί κάποιον καθηγητή ή ερευνητή του Τμήματος που μπορεί να βοηθήσει. Δεν λύνει ασκήσεις.</div>
```
Evidence: lysi.math.uoc.gr (200, today): «Η υπηρεσία "λύση" προσφέρεται δωρεάν», «Στείλτε με email …», «θα προσπαθήσει να αντιστοιχίσει το πρόβλημά σας σε κάποιο καθηγητή ή ερευνητή του Τμήματος», «αυτή η υπηρεσία δεν είναι για τη λύση ασκήσεων». Text inside div.separator is moved out.

OLD:
```
alt="Έχετε ... μαθηματικά προβλήματα στη δουλειά σας;"
```
NEW:
```
alt="Λογότυπο της υπηρεσίας Λύση"
```
Evidence: Seen in the picture.

## 53 — Cyprus curriculum 2011
OLD:
```
<div style="text-align: left;"><span class="Apple-style-span" style="font-size: large;">Το Περιεχόμενο Αναλυτικού προγράμματος</span></div>
```
NEW:
```
<div style="text-align: left;"><span class="Apple-style-span" style="font-size: large;">Το περιεχόμενο του αναλυτικού προγράμματος (2011)</span></div>
```
Evidence: Post of 21 Sept 2011; date added because the programmes have been revised since.

OLD:
```
<div style="text-align: left;">Κάντε κλικ&nbsp;<a href="http://www.box.net/shared/syb9dkikdngpc1d013cd">εδώ</a>.</div>
```
NEW:
```
<div style="text-align: left;">Το πλήρες κείμενο του 2011 είναι σε <a href="https://app.box.com/s/syb9dkikdngpc1d013cd">αρχείο PDF</a>. Τα προγράμματα που ισχύουν σήμερα βρίσκονται στη <a href="https://www.moec.gov.cy/analytika_programmata/programmata_spoudon.html">σελίδα του Υπουργείου Παιδείας της Κύπρου</a>.</div>
```
Evidence: The old link redirects to app.box.com/s/syb9dkikdngpc1d013cd (200, file «ektenes_programma_mathimatika.pdf»). moec.gov.cy/analytika_programmata/programmata_spoudon.html answers 200, title «Αναλυτικά Προγράμματα | Δείκτες Επιτυχίας – Επάρκειας».

OLD:
```
<div style="text-align: justify;">• Να αναπτύξουν την κατανόηση των αριθμών, τον τρόπο με τον οποίο αναπαριστάνονται και τις ποσότητες που αντιπροσωπεύουν.</div><div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Αριθμοί</span></div>
```
NEW:
```
<div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Αριθμοί</span></div><div style="text-align: justify;">• Να αναπτύξουν την κατανόηση των αριθμών, τον τρόπο με τον οποίο αναπαριστάνονται και τις ποσότητες που αντιπροσωπεύουν.</div>
```
Evidence: The headings are shifted by one bullet all through the list: this aim speaks of the next unit. The heading now stands before it.

OLD:
```
<div style="text-align: justify;">• Να κατανοήσουν τα συστήματα μέτρησης, να τα ερμηνεύουν και να τα χρησιμοποιούν</div><div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Μέτρηση</span></div>
```
NEW:
```
<div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Μέτρηση</span></div><div style="text-align: justify;">• Να κατανοήσουν τα συστήματα μέτρησης, να τα ερμηνεύουν και να τα χρησιμοποιούν</div>
```
Evidence: The headings are shifted by one bullet all through the list: this aim speaks of the next unit. The heading now stands before it.

OLD:
```
<div style="text-align: justify;">• Να αποκτήσουν γνώσεις για τις σχέσεις μεταξύ δισδιάστατων και τρισδιάστατων σχημάτων.</div><div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Γεωμετρία</span></div>
```
NEW:
```
<div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Γεωμετρία</span></div><div style="text-align: justify;">• Να αποκτήσουν γνώσεις για τις σχέσεις μεταξύ δισδιάστατων και τρισδιάστατων σχημάτων.</div>
```
Evidence: The headings are shifted by one bullet all through the list: this aim speaks of the next unit. The heading now stands before it.

OLD:
```
<div style="text-align: justify;">• Να αναγνωρίζουν μοτίβα και σχέσεις στα μαθηματικά και στον πραγματικό κόσμο και να αποκτήσουν την ικανότητα να γενικεύουν μοτίβα και σχέσεις.</div><div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Άλγεβρα</span></div>
```
NEW:
```
<div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Άλγεβρα</span></div><div style="text-align: justify;">• Να αναγνωρίζουν μοτίβα και σχέσεις στα μαθηματικά και στον πραγματικό κόσμο και να αποκτήσουν την ικανότητα να γενικεύουν μοτίβα και σχέσεις.</div>
```
Evidence: The headings are shifted by one bullet all through the list: this aim speaks of the next unit. The heading now stands before it.

OLD:
```
<div style="text-align: justify;">• Να αναπτύξουν την ικανότητα να συλλέγουν και να οργανώνουν δεδομένα, να παρουσιάζουν μικρές έρευνες και να συνοψίζουν αποτελέσματα.</div><div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Στατιστική - Πιθανότητες</span></div>
```
NEW:
```
<div style="text-align: justify;"><span class="Apple-style-span" style="font-size: large;">Στατιστική - Πιθανότητες</span></div><div style="text-align: justify;">• Να αναπτύξουν την ικανότητα να συλλέγουν και να οργανώνουν δεδομένα, να παρουσιάζουν μικρές έρευνες και να συνοψίζουν αποτελέσματα.</div>
```
Evidence: The headings are shifted by one bullet all through the list: this aim speaks of the next unit. The heading now stands before it.

OLD:
```
alt="▪ Κύπρος: Νέο Αναλυτικό Πρόγραμμα Μαθηματικών"
```
NEW:
```
alt="Επικεφαλίδα του Υπουργείου Παιδείας της Κύπρου για το εκπαιδευτικό υλικό Μέσης Εκπαίδευσης"
```
Evidence: Seen in the picture.

OLD:
```
alt="▪ Κύπρος: Νέο Αναλυτικό Πρόγραμμα Μαθηματικών - Εικόνα 2"
```
NEW:
```
alt="Εξώφυλλο με τον τίτλο Πρόγραμμα Σπουδών Μαθηματικών"
```
Evidence: Seen in the picture.

## 54 — Guardian, Kangaroo, World Olympiads Bank
OLD:
```
<p>Στον διεθνή μαθηματικό διαγωνισμό <strong>Kangaroo</strong> είναι
```
NEW:
```
<p style="font-size: 14px; text-align: center;"><i>Εικαστική σύνθεση, όχι σελίδα της εφημερίδας.</i></p>

<p>Στον διεθνή μαθηματικό διαγωνισμό <strong>Kangaroo</strong> είναι
```
Evidence: The first picture shows an invented newspaper headline «Alex Bellos writes about the World Olympiads Bank»; the real title, given in the post, is «Can you solve it? The multi-choice maths quiz taking over the world».

OLD:
```
<h2><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgM35a-zYiTtXJZoHDi3ZhZ4evTQ05L22OIuTrlcXLpg7JBX851M8WO2VU-Vf0KZeGup0UITGq8i_gMgVTxeOS8Q81_AKha_gdoIGTkfEXhftCYsU4O5dj-MRTixNZYOJOPgUfUR-JY0P83Bp9zren_UOyQJh6k2QU0YXutAHTg_hyphenhyphenuxwdmOFPbDmCCRY/s1344/Gemini_Generated_Image%20(8).jpeg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="756" data-original-width="1344" height="360" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgM35a-zYiTtXJZoHDi3ZhZ4evTQ05L22OIuTrlcXLpg7JBX851M8WO2VU-Vf0KZeGup0UITGq8i_gMgVTxeOS8Q81_AKha_gdoIGTkfEXhftCYsU4O5dj-MRTixNZYOJOPgUfUR-JY0P83Bp9zren_UOyQJh6k2QU0YXutAHTg_hyphenhyphenuxwdmOFPbDmCCRY/w640-h360/Gemini_Generated_Image%20(8).jpeg" width="640" /></a></div>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgM35a-zYiTtXJZoHDi3ZhZ4evTQ05L22OIuTrlcXLpg7JBX851M8WO2VU-Vf0KZeGup0UITGq8i_gMgVTxeOS8Q81_AKha_gdoIGTkfEXhftCYsU4O5dj-MRTixNZYOJOPgUfUR-JY0P83Bp9zren_UOyQJh6k2QU0YXutAHTg_hyphenhyphenuxwdmOFPbDmCCRY/s1344/Gemini_Generated_Image%20(8).jpeg" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Εικαστική σύνθεση: εφημερίδα, στιγμιότυπο της World Olympiads Bank και παγκόσμιος χάρτης" border="0" data-original-height="756" data-original-width="1344" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgM35a-zYiTtXJZoHDi3ZhZ4evTQ05L22OIuTrlcXLpg7JBX851M8WO2VU-Vf0KZeGup0UITGq8i_gMgVTxeOS8Q81_AKha_gdoIGTkfEXhftCYsU4O5dj-MRTixNZYOJOPgUfUR-JY0P83Bp9zren_UOyQJh6k2QU0YXutAHTg_hyphenhyphenuxwdmOFPbDmCCRY/w640-h360/Gemini_Generated_Image%20(8).jpeg" style="height: auto; max-width: 100%; width: 640px;" /></a></div>
<p style="font-size: 14px; text-align: center;"><i>Εικαστική σύνθεση με αφορμή το άρθρο.</i></p>

<h2>
```
Evidence: The picture stood inside the h2 heading, without alt text and with fixed 640×360 px (wider than a phone). It also shows a drawn front page of the Guardian, therefore the caption.

## 55 — Palatine Anthology
OLD:
```
&nbsp;Tου Α. Τριανταφύλλου
```
NEW:
```
&nbsp;Του Α. Τριανταφύλλου
```
Evidence: Latin T inside a Greek word.

OLD:
```
είναι μια συλλογή 3.700 επιγραμμάτων -ποιημάτων από την αρχαία ελληνική αλλά και βυζαντινή γραμματεία, ποικίλης θεματολογίας, αποτελούμενη από 16 βιβλία.&nbsp;
```
NEW:
```
είναι μια συλλογή περίπου 3.700 επιγραμμάτων από την αρχαία ελληνική και τη βυζαντινή γραμματεία, με ποικίλα θέματα. Έχει 15 βιβλία. Στις σύγχρονες εκδόσεις της Ελληνικής Ανθολογίας προστίθεται ένα 16ο, με επιγράμματα που σώζει μόνο η Ανθολογία του Πλανούδη.&nbsp;
```
Evidence: el.wikipedia «Παλατινή Ανθολογία»: «3.700 επιγράμματα 370 και πλέον ποιητών καταχωρισμένων σε δεκαπέντε κεφάλαια»; en.wikipedia Greek Anthology: «classified according to the contents in 15 books», «an appendix of epigrams only occurring in the Planudean Anthology».

OLD:
```
στο γεγονός ότι ένα χειρόγραφό της σώζεται στην Παλατινή Βιβλιοθήκη της Χαϊδελβέργης.
```
NEW:
```
στην Παλατινή Βιβλιοθήκη της Χαϊδελβέργης, όπου βρέθηκε το χειρόγραφό της το 1606. Το μεγαλύτερο μέρος του χειρογράφου φυλάσσεται σήμερα στη Βιβλιοθήκη του Πανεπιστημίου της Χαϊδελβέργης και το υπόλοιπο στο Παρίσι.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Palatine_Anthology&action=raw : «discovered by Saumaise in 1606 in the Palatine library at Heidelberg»; «Library of the University of Heidelberg … pages 1–614, and the other part, housed in the Bibliothèque nationale de France».

OLD:
```
υπάρχουν και σαράντα έξι (46) επιγράμματα ανωνύμων συγγραφέων που
```
NEW:
```
υπάρχουν και περίπου 45 επιγράμματα που
```
Evidence: https://en.wikipedia.org/w/index.php?title=Metrodorus_(grammarian)&action=raw : «45 mathematical epigrams … book 14 of the Greek Anthology», xiv. 1–4, 6–7, 11–13, 48–51, 116–147 (4+2+3+4+32 = 45). Not all are anonymous there.

OLD:
```
αποδίδονται στον γραμματικό Μητρόδωρο, ο οποίος τα συγκέντρωσε
```
NEW:
```
συνδέονται με τον γραμματικό Μητρόδωρο, ο οποίος τα συγκέντρωσε
```
Evidence: Same source: «it is generally accepted that he collected most of them»; «αποδίδονται» would mean that he wrote them.

OLD:
```
και μείξεως. Να σημειώσουμε
```
NEW:
```
και μείξεως. Το πιο γνωστό είναι <a href="https://www.eisatopon.gr/2012/08/h_20.html">το επίγραμμα για την ηλικία του Διόφαντου</a>. Να σημειώσουμε
```
Evidence: Greek Anthology xiv. 126 (same source: «the famous epigram which reveals the age of Diophantus»). The post has no example; the live post 8325149859380137913 gives the text.

OLD:
```
Για περισσότερ, κάντε κλικ <a href="https://www.box.com/s/8lu4hb43foha8ebf7gcd">εδώ</a>.
```
NEW:
```
Το πλήρες κείμενο, με ένα παράδειγμα από την ποίηση του Μανόλη Ξεξάκη, βρίσκεται <a href="https://www.box.com/s/8lu4hb43foha8ebf7gcd">στο αρχείο του συγγραφέα</a>.
```
Evidence: Typo «περισσότερ»; the Xexakis example named in the old title is only in the document. box.com answers 403 (Cloudflare challenge), not a dead link.

OLD:
```
alt="▪Αναφορά σε μαθηματικά επιγράμματα  της Παλατινής Ανθολογίας και ένα παράδειγμα από την ποίηση του Μανόλη Ξεξάκη"
```
NEW:
```
alt="Σελίδα του χειρογράφου της Παλατινής Ανθολογίας"
```
Evidence: Caption of the picture.

## 56 — beautiful equations: Greek text
OLD:
```
<span style="font-size: large;">General relativity</span></div>
```
NEW:
```
<span style="font-size: large;">Γενική σχετικότητα</span></div><div style="text-align: justify;">Η εξίσωση πεδίου του Einstein (1915). Αριστερά είναι η γεωμετρία του χωροχρόνου, δεξιά η ύλη και η ενέργεια, μαζί με τη σκοτεινή ενέργεια: \(G_{\mu\nu}=8\pi G\,(T_{\mu\nu}+\rho_\Lambda g_{\mu\nu})\), σε μονάδες με \(c=1\).</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: x-large;">Calculus</span></div>
```
NEW:
```
<span style="font-size: large;">Θεμελιώδες θεώρημα του απειροστικού λογισμού</span></div><div style="text-align: justify;">Το ολοκλήρωμα του ρυθμού μεταβολής δίνει τη συνολική μεταβολή: \(\int_a^b f'(x)\,dx=f(b)-f(a)\).</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">Pythagorean theorem</span></div>
```
NEW:
```
<span style="font-size: large;">Πυθαγόρειο θεώρημα</span></div><div style="text-align: justify;">Σε ορθογώνιο τρίγωνο με κάθετες \(a,b\) και υποτείνουσα \(c\) ισχύει \(a^2+b^2=c^2\).</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">Euler's equation</span>
```
NEW:
```
<span style="font-size: large;">Τύπος του Euler για τα πολύεδρα</span><div style="text-align: justify;">Αν χωρίσουμε την επιφάνεια μιας σφαίρας σε \(F\) έδρες με \(E\) ακμές και \(V\) κορυφές, τότε \(V-E+F=2\). Για τον κύβο: \(8-12+6=2\).</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">Special relativity</span></div>
```
NEW:
```
<span style="font-size: large;">Ειδική σχετικότητα: διαστολή του χρόνου</span></div><div style="text-align: justify;">Ένα ρολόι που κινείται με ταχύτητα \(v\) μετρά χρόνο \(t\), ενώ για εμάς περνά χρόνος \(t'=\dfrac{t}{\sqrt{1-v^2/c^2}}\).</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">1 = 0.999999999….</span></div>
```
NEW:
```
<span style="font-size: large;">1 = 0,999…</span></div><div style="text-align: justify;">Τα εννιάρια είναι άπειρα και η ισότητα είναι ακριβής: αν \(x=0{,}999\ldots\), τότε \(10x-x=9\), άρα \(x=1\).</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">Euler–Lagrange equations and Noether's theorem</span></div>
```
NEW:
```
<span style="font-size: large;">Εξισώσεις Euler–Lagrange και θεώρημα της Noether</span></div><div style="text-align: justify;">Από τη συνάρτηση Lagrange \(L\) ενός συστήματος προκύπτει η κίνησή του: \(\dfrac{d}{dt}\left(\dfrac{\partial L}{\partial \dot q}\right)=\dfrac{\partial L}{\partial q}\). Το θεώρημα της Noether λέει ότι σε κάθε συνεχή συμμετρία του συστήματος αντιστοιχεί ένας νόμος διατήρησης.</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">Callan-Symanzik Equation</span></div>
```
NEW:
```
<span style="font-size: large;">Εξίσωση Callan–Symanzik</span></div><div style="text-align: justify;">Εξίσωση της κβαντικής θεωρίας πεδίου (1970). Δείχνει πώς αλλάζει η ένταση των αλληλεπιδράσεων με την κλίμακα στην οποία τις μετράμε.</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">The minimal surface equation</span></div>
```
NEW:
```
<span style="font-size: large;">Εξίσωση των ελαχιστικών επιφανειών</span></div><div style="text-align: justify;">Περιγράφει το σχήμα που παίρνουν οι μεμβράνες σαπουνιού πάνω σε συρμάτινο πλαίσιο: \[\begin{aligned}(1+u_y^2)u_{xx}&amp;-2u_xu_yu_{xy}\\&amp;+(1+u_x^2)u_{yy}=0\end{aligned}\]</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
<span style="font-size: large;">The Euler line</span></div>
```
NEW:
```
<span style="font-size: large;">Η ευθεία του Euler</span></div><div style="text-align: justify;">Σε κάθε μη ισόπλευρο τρίγωνο το περίκεντρο, το βαρύκεντρο και το ορθόκεντρο βρίσκονται πάνω στην ίδια ευθεία.</div>
```
Evidence: Formula read from the picture; meaning from https://www.livescience.com/26681-most-beautiful-mathematical-equations.html (list of the original article). Names were English only.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών"
```
NEW:
```
alt="Εξίσωση πεδίου της γενικής σχετικότητας"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 2"
```
NEW:
```
alt="Θεμελιώδες θεώρημα του απειροστικού λογισμού"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 3"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο και η σχέση a² + b² = c² σε πίνακα"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 4"
```
NEW:
```
alt="Τύπος του Euler V − E + F = 2"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 5"
```
NEW:
```
alt="Τύπος της διαστολής του χρόνου"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 6"
```
NEW:
```
alt="Ισότητα 1 = 0,999…"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 7"
```
NEW:
```
alt="Εξίσωση Euler–Lagrange"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 8"
```
NEW:
```
alt="Εξίσωση Callan–Symanzik"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 9"
```
NEW:
```
alt="Εξίσωση των ελαχιστικών επιφανειών"
```
Evidence: Seen in the picture.

OLD:
```
alt="Οι Πιο Όμορφες Εξισώσεις του Κόσμου των Μαθηματικών - Εικόνα 10"
```
NEW:
```
alt="Τρίγωνο με τον περιγεγραμμένο κύκλο και την ευθεία του Euler"
```
Evidence: Seen in the picture.

OLD:
```
Read the article here:&nbsp;
```
NEW:
```
Το αρχικό άρθρο (στα αγγλικά):&nbsp;
```
Evidence: English leftover.

## 58 — Zeki study
OLD:
```
Τα μαθηματικά μπορεί να είναι πραγματικά ωραία αφού, όπως απέδειξαν Βρετανοί ερευνητές, δημιουργούν στον εγκέφαλο την ίδια αίσθηση που γεννά
```
NEW:
```
Οι μαθηματικοί τύποι που κάποιος θεωρεί όμορφους ενεργοποιούν στον εγκέφαλό του την ίδια περιοχή με εκείνη που ενεργοποιεί
```
Evidence: Softened to the finding: «the experience of mathematical beauty correlates parametrically with activity in the same part of the emotional brain … as the experience of beauty derived from other sources». Zeki, Romaya, Benincasa, Atiyah, Frontiers in Human Neuroscience 8:68 (2014), https://www.frontiersin.org/articles/10.3389/fnhum.2014.00068/full

OLD:
```
ή η σύνθεση κάποιου μεγάλου μουσουργού.</div>
```
NEW:
```
ή μια μουσική σύνθεση. Αυτό έδειξε βρετανική έρευνα που δημοσιεύτηκε το 2014.</div>
```
Evidence: Date of the paper: 2014, same source.

OLD:
```
επέδειξαν σε μαθηματικούς «όμορφες» και «άσχημες» εξισώσεις ενόσω υποβάλλονταν
```
NEW:
```
έδειξαν σε μαθηματικούς «όμορφες» και «άσχημες» εξισώσεις ενόσω αυτοί υποβάλλονταν
```
Evidence: Wording.

OLD:
```
<!--more-->Οπως διαπιστώθηκε
```
NEW:
```
<!--more-->Όπως διαπιστώθηκε
```
Evidence: Accent.

OLD:
```
Οπως αναφέρει ένας
```
NEW:
```
Όπως αναφέρει ένας
```
Evidence: Accent.

OLD:
```
του εγκεφάλου. Οταν όμως
```
NEW:
```
του εγκεφάλου. Όταν όμως
```
Evidence: Accent.

OLD:
```
έναν όμορφο πίνακα. Οσο πιο
```
NEW:
```
έναν όμορφο πίνακα. Όσο πιο
```
Evidence: Accent.

OLD:
```
Στη μελέτη οι περισσότεροι μαθηματικοί επέλεξαν ως «ωραιότερη» την εξίσωση του Οϊλερ καθώς περιλαμβάνει
```
NEW:
```
Την υψηλότερη βαθμολογία ομορφιάς πήρε η ταυτότητα του Όιλερ, \(e^{i\pi}+1=0\), που περιλαμβάνει
```
Evidence: Paper: the formula most consistently rated as beautiful «was Leonhard Euler's identity which links 5 fundamental mathematical constants with three basic arithmetic operations, each occurring once». It was a rating, not a vote. Zeki, Romaya, Benincasa, Atiyah, Frontiers in Human Neuroscience 8:68 (2014), https://www.frontiersin.org/articles/10.3389/fnhum.2014.00068/full

OLD:
```
την πρόσθεση, τον πολλαπλασιασμό και την ύψωση σε δύναμη.</div>
```
NEW:
```
την πρόσθεση, τον πολλαπλασιασμό και την ύψωση σε δύναμη. Ψηλά βαθμολογήθηκαν επίσης η πυθαγόρεια ταυτότητα και οι εξισώσεις Κοσί–Ρίμαν. Ως πιο άσχημη κρίθηκε η άπειρη σειρά του Ραμανούτζαν για το \(1/\pi\).</div>
```
Evidence: Moved from the deleted ma8#57 and checked: «the one most consistently rated as ugly … was Srinivasa Ramanujan's infinite series for 1/π … Other highly rated equations included the Pythagorean identity … and the Cauchy-Riemann equations». Zeki, Romaya, Benincasa, Atiyah, Frontiers in Human Neuroscience 8:68 (2014), https://www.frontiersin.org/articles/10.3389/fnhum.2014.00068/full

OLD:
```
Ο μαθηματικός και καθηγητής Κατανόησης των Επιστημών, Μάρκους ντι Σοτουά επισημαίνει
```
NEW:
```
Ο μαθηματικός Μάρκους ντι Σοτόι, καθηγητής για την κατανόηση της επιστήμης από το κοινό, επισημαίνει
```
Evidence: BBC, https://www.bbc.com/news/science-environment-26151062 : «Mathematician and professor for the public understanding of science, Marcus du Sautoy».

OLD:
```
Ο Ντι Σοτουά, εξάλλου
```
NEW:
```
Ο Ντι Σοτόι, εξάλλου
```
Evidence: Same name.

OLD:
```
Τέλος, η μελέτη, η οποία δημοσιεύεται στην επιθεώρηση Frontiers in Human Neuroscience, αποδεικνύει ότι τα μαθηματικά είναι όμορφα, αλλά πρόσφατα συνάδελφοί τους από το Πανεπιστήμιο του Μάντσεστερ είχαν αποδείξει ότι υπάρχει σχέση που συνδέει τις αριθμητικές αλληλουχίες και την ίδια τη φύση.
```
NEW:
```
Η μελέτη δημοσιεύτηκε στην επιθεώρηση Frontiers in Human Neuroscience. Αφορά μόνο 15 μαθηματικούς και δείχνει μια συσχέτιση: δεν εξηγεί γιατί ένας τύπος φαίνεται όμορφος.
```
Evidence: The study does not «prove that mathematics is beautiful»; Zeki to the BBC: «Neuroscience can't tell you what beauty is». The Manchester sentence comes only from a link title of the BBC page («Maths and nature link is 'proven'», 28 Oct 2012) and is unsupported in this form.

OLD:
```
alt="Το «ωραίον» στα μαθηματικά πλέον εξηγείται"
```
NEW:
```
alt="Η ταυτότητα του Όιλερ: e στην iπ, συν 1, ίσον 0"
```
Evidence: Seen in the picture.

## 59 — optimal control and protein aggregation
OLD:
```
Πληροφορίες για θεραπείες για ασθένειες συσσώρευσης πρωτεϊνών από τη θεωρία ελέγχου και τη χημική κινητική
```
NEW:
```
Τι λένε η θεωρία ελέγχου και η χημική κινητική για τις ασθένειες συσσώρευσης πρωτεϊνών (έρευνα του 2019)
```
Evidence: Original of 15 August 2019: «Insights into treatments for protein aggregation diseases from control theory and chemical kinetics», https://seas.harvard.edu/news/2019/08/using-math-help-treat-alzheimers-parkinsons-and-other-diseases

OLD:
```
(Η εικόνα είναι ευγενική προσφορά του Canva)
```
NEW:
```
(Εικόνα: Canva)
```
Evidence: «Image courtesy of Canva».

OLD:
```
στην οποία οι λανθασμένες πρωτεΐνες συγκεντρώνονται για να σχηματίσουν
```
NEW:
```
στην οποία πρωτεΐνες με λανθασμένη αναδίπλωση συγκεντρώνονται και σχηματίζουν
```
Evidence: «misfolded proteins clump together to form large fibrils».

OLD:
```
Πρόσφατα, ερευνητές από το
```
NEW:
```
Το 2019 ερευνητές από το
```
Evidence: Date of the news item.

OLD:
```
καθηγητής Εφαρμοσμένων Μαθηματικών Lola England de Valpine, του Οργανισμού και της Εξελικτικής Βιολογίας στο Πανεπιστήμιο <a href="https://www.seas.harvard.edu/directory/lm">Harvardys </a>.
```
NEW:
```
κάτοχος της έδρας Lola England de Valpine στα Εφαρμοσμένα Μαθηματικά και καθηγητής Οργανισμικής και Εξελικτικής Βιολογίας και Φυσικής στο <a href="https://www.seas.harvard.edu/directory/lm">Πανεπιστήμιο Harvard</a>.
```
Evidence: «the Lola England de Valpine Professor of Applied Mathematics, of Organismic and Evolutionary Biology, and of Physics at Harvard University».

OLD:
```
πρωτογενής πυρήνα, κατά
```
NEW:
```
πρωτογενής πυρήνωση, κατά
```
Evidence: «primary nucleation».

OLD:
```
Απεικόνιση συσσωμάτωσης πρωτεϊνών. Τα
```
NEW:
```
Σχήμα της συσσωμάτωσης πρωτεϊνών. Primary nucleation: πρωτογενής πυρήνωση. Elongation: επιμήκυνση. Secondary nucleation: δευτερογενής πυρήνωση. Τα
```
Evidence: English words in the picture translated.

OLD:
```
Μόλις επιτευχθεί μια κρίσιμη συγκέντρωση αδρανών, η
```
NEW:
```
Μόλις επιτευχθεί μια κρίσιμη συγκέντρωση συσσωματωμάτων, η
```
Evidence: «critical concentration of aggregates» (mistranslated as «αδρανή»).

OLD:
```
της συγκέντρωσης των αδρανών. (Η εικονογράφηση ευγενική προσφορά του L Mahadevan/Harvard SEAS)
```
NEW:
```
της συγκέντρωσής τους. (Σχήμα: L Mahadevan/Harvard SEAS)
```
Evidence: «leading to exponential growth of aggregate concentration».

OLD:
```
όπου κάποιος μπορεί να προκαλέσει το σχηματισμό του Amyloid b, μιας λανθασμένης αναδίπλωσης πρωτεΐνης που σχετίζεται με τη νόσο του Alzheimer . Η επεξεργασία του πραγματοποιείται με τη χρήση δύο ενώσεων που αναστέλλουν το σχηματισμό του Amyloid b: το Bexarotene και το DesAb29-35.
```
NEW:
```
στον οποίο μπορεί να προκληθεί ο σχηματισμός αμυλοειδούς-β, μιας πρωτεΐνης με λανθασμένη αναδίπλωση που σχετίζεται με τη νόσο Αλτσχάιμερ. Τα σκουλήκια είχαν δεχθεί δύο ουσίες που αναστέλλουν τον σχηματισμό του αμυλοειδούς-β: βηξαροτένιο (Bexarotene) και DesAb29-36.
```
Evidence: «the formation of Amyloid b, a misfolded protein associated with Alzheimer’s disease. Its treatment is carried out using two compounds». The source prints once 29-35 and twice 29-36; DesAb29-36 is the name in the literature (Europe PMC search «DesAb29-36» finds it).

OLD:
```
εξαρτάται από το εάν η ένωση
```
NEW:
```
εξαρτάται από το αν η ουσία
```
Evidence: Wording.

OLD:
```
η συσσώρευση Amyloid-b προκαλεί
```
NEW:
```
η συσσώρευση αμυλοειδούς-β προκαλεί
```
Evidence: Greek name.

OLD:
```
Όταν το Bexarotene χορηγήθηκε κατά
```
NEW:
```
Όταν το βηξαροτένιο χορηγήθηκε κατά
```
Evidence: Greek name.

OLD:
```
είναι κατώτερος αρχηγός της ομάδας Phlex Planys στο Γερμανικό Ινστιτούτο Dr. «Θα επιτρέψει
```
NEW:
```
είναι επικεφαλής ομάδας νέων ερευνητών στο Ινστιτούτο Max Planck για τη Φυσική των Πολύπλοκων Συστημάτων στη Δρέσδη. «Θα επιτρέψει
```
Evidence: «now a junior group leader at the Max Planck Institute for Complex Physical Systems in Dresden, Germany» (garbled machine translation).

OLD:
```
θα μπορούσε να βοηθήσει στην εμφάνιση πιθανών δοκιμών».
```
NEW:
```
θα μπορούσε να αποτελέσει αφετηρία για κλινικές δοκιμές».
```
Evidence: «our work could help seed potential trials».

OLD:
```
Γερμανικό Ίδρυμα Ερευνών.</i></div>
```
NEW:
```
Γερμανικό Ίδρυμα Ερευνών.</i></div><div style="text-align: justify;">Τα αποτελέσματα είναι θεωρητικά και ελέγχθηκαν σε δεδομένα από σκουλήκια, όχι σε ανθρώπους. Το κείμενο δεν αντικαθιστά τη συμβουλή γιατρού.</div>
```
Evidence: PNAS abstract (Michaels, Weber, Mahadevan 2019, «Optimal control strategies for inhibition of protein aggregation»): tested «in the model organism Caenorhabditis elegans». Brief (d).

OLD:
```
alt="Χρήση μαθηματικών για τη θεραπεία της νόσου Αλτσχάιμερ, Πάρκινσον και άλλων"
```
NEW:
```
alt="Χάπια και κάψουλες σε κόκκινο φόντο"
```
Evidence: Seen in the picture.

OLD:
```
alt="Χρήση μαθηματικών για τη θεραπεία της νόσου Αλτσχάιμερ, Πάρκινσον και άλλων - Εικόνα 2"
```
NEW:
```
alt="Σχήμα: πρωτογενής πυρήνωση, επιμήκυνση ινιδίου και δευτερογενής πυρήνωση"
```
Evidence: Seen in the picture.

## 60 — remote synchronisation in brain networks
OLD:
```
Σε δύο πρόσφατα δημοσιευμένες μελέτες, μαθηματικοί από το Πανεπιστήμιο του Λονδίνου Queen Mary φέρνουν
```
NEW:
```
Σε δύο μελέτες που δημοσιεύτηκαν το 2013, μαθηματικοί από το Πανεπιστήμιο Queen Mary του Λονδίνου έφεραν
```
Evidence: The post is of 2024; both papers are of 2013. Nicosia, Valencia, Chavez, Díaz-Guilera, Latora, Remote synchronization reveals network symmetries and functional modules, Phys. Rev. Lett. 110, 174102 (2013), abstract at Europe PMC; Nicosia, Vértes, Schafer, Latora, Bullmore, Phase transition in the economically modeled growth of a cellular nervous system, PNAS 2013, doi 10.1073/pnas.1300753110, abstract at Europe PMC

OLD:
```
περιγράφουν  το πώς διαφορετικές
```
NEW:
```
περιγράφουν πώς διαφορετικές
```
Evidence: Wording.

OLD:
```
τη Παμπλόνα και το Παρίσι, συνδύασαν
```
NEW:
```
την Παμπλόνα και το Παρίσι, συνδύασε
```
Evidence: Grammar.

OLD:
```
της ροής αίματος , γνωστό
```
NEW:
```
της ροής αίματος, γνωστό
```
Evidence: Space.

OLD:
```
η παρουσία συμμετρικών νευρώνων εντός του δικτύου κορμού
```
NEW:
```
η ύπαρξη περιοχών με συμμετρική θέση στο δίκτυο κορμού
```
Evidence: «pairs of nodes with the same network symmetry are fully synchronized»: the nodes are brain regions, not neurons. Nicosia, Valencia, Chavez, Díaz-Guilera, Latora, Remote synchronization reveals network symmetries and functional modules, Phys. Rev. Lett. 110, 174102 (2013), abstract at Europe PMC

OLD:
```
μελέτησαν ένα μαθηματικό μοντέλο Kuramoto στο οποίο οι ταλαντωτές συνδέονται με τους κόμβους ενός πολύπλοκου δικτύου και οι αλληλεπιδράσεις περιλαμβάνουν μια παρεμβολή φάσης, εμποδίζοντας έτσι τον πλήρη συγχρονισμό.
```
NEW:
```
μελέτησαν ένα μοντέλο Kuramoto. Σε κάθε κόμβο ενός πολύπλοκου δικτύου υπάρχει ένας ταλαντωτής και οι αλληλεπιδράσεις περιέχουν μια σταθερή μετατόπιση φάσης, που εμποδίζει τον πλήρη συγχρονισμό.
```
Evidence: «oscillators are associated with the nodes of a complex network and the interactions include a phase frustration, thus preventing full synchronization». Nicosia, Valencia, Chavez, Díaz-Guilera, Latora, Remote synchronization reveals network symmetries and functional modules, Phys. Rev. Lett. 110, 174102 (2013), abstract at Europe PMC

OLD:
```
πώς η παρεμβαλλόμενη παράμετρος επηρεάζει
```
NEW:
```
πώς η παράμετρος αυτή επηρεάζει
```
Evidence: «how the frustration parameter affects the distribution of phases».

OLD:
```
Η έρευνα έρχεται να προστεθεί στα πρόσφατα ευρήματα του Τμήματος Ψυχιατρικής στο Πανεπιστήμιο του Κέμπριτζ, που ανέλυσαν την ανάπτυξη του εγκεφάλου ενός μικρού σκουληκιού με την ονομασία Caenorhabditis elegans. Στη μελέτη αυτή, η ομάδα εξέτασε τον αριθμό των συνδέσμων που σχηματίζονται στον εγκέφαλο κατά τη διάρκεια της ζωής του σκουληκιού
```
NEW:
```
Στη δεύτερη μελέτη, με ερευνητές και από το Πανεπιστήμιο του Κέμπριτζ, αναλύθηκε η ανάπτυξη του νευρικού συστήματος ενός μικρού σκουληκιού, του Caenorhabditis elegans. Η ομάδα εξέτασε πώς αυξάνεται ο αριθμός των συνδέσεων καθώς προστίθενται νευρώνες
```
Evidence: «the growth of this network undergoes a transition from an accelerated to a constant increase in the number of links … as a function of the number of nodes (neurons)». Nicosia and Latora are authors of both papers, so it is the second of the two studies. Nicosia, Vértes, Schafer, Latora, Bullmore, Phase transition in the economically modeled growth of a cellular nervous system, PNAS 2013, doi 10.1073/pnas.1300753110, abstract at Europe PMC

OLD:
```
, και παρατήρησε μια απροσδόκητη
```
NEW:
```
. Παρατήρησε μια απροσδόκητη
```
Evidence: Sentence split.

OLD:
```
στο χρονικό διάστημα της εκκόλαψης των αυγών
```
NEW:
```
στη στιγμή της εκκόλαψης
```
Evidence: «coincides closely with the observed moment of hatching».

## 61 — brain mapping poster
OLD:
```
δεν διατηρούνται απαραίτητα όλα τα μήκη και οι γωνίες.</p>
```
NEW:
```
δεν μπορούν να διατηρηθούν όλα τα μήκη. Οι <strong>σύμμορφες απεικονίσεις</strong> διατηρούν τις γωνίες, γι’ αυτό είναι ιδιαίτερα χρήσιμες εδώ.</p><p>Η αφίσα ανήκει στη σειρά <em>Mathematical Moments</em> της Αμερικανικής Μαθηματικής Εταιρείας (AMS). Ο χάρτης που δείχνει είναι της Monica K. Hurdal, από το Florida State University, που έχει <a href="https://www.math.fsu.edu/~mhurdal/research/flatmap.html">σελίδα για τους επίπεδους χάρτες του εγκεφάλου</a>.</p>
```
Evidence: Text of the poster: «Οι σύμμορφες απεικονίσεις – αντιστοιχίσεις … που δεν στρεβλώνουν τις γωνίες … είναι ιδιαίτερα σημαντικές», «Photograph courtesy of Dr. Monica K. Hurdal … Florida State University», «AMS … Mathematical Moments». The flatmap page answers 200.

## 62 — left-handers
OLD:
```
Οι αριστερόχειρες είναι γενικά καλύτεροι από τους δεξιόχειρες στην επίλυση μαθηματικών προβλημάτων και όσο πιο δύσκολο είναι το πρόβλημα, τόσο μεγαλύτερη είναι η υπεροχή των αριστερόχειρων, σύμφωνα με νέα ευρωπαϊκή επιστημονική μελέτη.
```
NEW:
```
Υπάρχει σχέση ανάμεσα στο χέρι με το οποίο γράφουμε και στις επιδόσεις στα μαθηματικά; Μια ευρωπαϊκή μελέτη του 2017 βρήκε ότι υπάρχει, αλλά είναι μικρή και εξαρτάται από την ηλικία, το φύλο και το είδος των ασκήσεων.
```
Evidence: The first sentence contradicts the paper: «the percentage of variance in mathematics scores explained by handedness was … between 3 and 10%», «the effect of handedness on mathematical ability depended on age, type of mathematical tasks, and gender … the shape of this relationship is more complicated». Sala, Signorelli, Barsuola, Bolognese, Gobet, Frontiers in Psychology 8:948 (2017), https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00948/full

OLD:
```
«Frontiers in</div>
<div style="text-align: justify;">
<!--more-->Psychology», πραγματοποίησαν σειρά πειραμάτων με περισσότερους από 2.300 μαθητές δημοτικού και γυμνασίου
```
NEW:
```
«Frontiers in Psychology», πραγματοποίησαν σειρά πειραμάτων σε σχολεία της Ιταλίας με περισσότερους από 2.300 μαθητές 6 έως 17 ετών
```
Evidence: The sentence was cut in two by a div. «five studies in several Italian schools (total participants: N = 2,314), involving students of different ages (six to seventeen)». Sala, Signorelli, Barsuola, Bolognese, Gobet, Frontiers in Psychology 8:948 (2017), https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00948/full

OLD:
```
, οι οποίοι εκλήθησαν να λύσουν μαθηματικά προβλήματα με διαφόρους βαθμούς δυσκολίας.</div>
```
NEW:
```
, οι οποίοι κλήθηκαν να λύσουν μαθηματικά προβλήματα με διάφορους βαθμούς δυσκολίας.</div>
<!--more-->
```
Evidence: The «more» break stood inside the cut sentence.

OLD:
```
είναι σχετικά απλά. Οταν όμως τα πράγματα δυσκολεύουν, τότε οι αριστερόχειρες υπερτερούν, κάτι που φαίνεται ιδιαίτερα στα αγόρια που γράφουν με το αριστερό χέρι.
```
NEW:
```
είναι σχετικά απλά. Σε πιο δύσκολες ασκήσεις, όπως η αντιστοίχιση συνάρτησης και δεδομένων, οι αριστερόχειρες τα πήγαν καλύτερα. Αυτό φάνηκε κυρίως στα έφηβα αγόρια.
```
Evidence: The authors: «left-handers outperformed the rest of the sample when the tasks involved difficult problem-solving, such as associating mathematical functions to a given set of data. This pattern of results was particularly clear in male adolescents.» https://theconversation.com/are-left-handed-people-more-gifted-than-others-our-study-suggests-it-may-hold-true-for-maths-79059

OLD:
```
Ο μέσος αριστερόχειρας είναι καλύτερος από τον μέσο δεξιόχειρα στην επίλυση απαιτητικών μαθηματικών προβλημάτων.
```
NEW:
```
Στα μικρότερα παιδιά, οι έντονα αριστερόχειρες είχαν χαμηλότερες επιδόσεις από τον μέσο όρο σε ορισμένα πειράματα, όπως και οι έντονα δεξιόχειρες.
```
Evidence: The old sentence is too general: «In Experiments 1, 2, and 4, strongly right- and left-handed children underperformed with respect to the rest of the sample.» Sala, Signorelli, Barsuola, Bolognese, Gobet, Frontiers in Psychology 8:948 (2017), https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00948/full

OLD:
```
είχαν κατά μέσον όρο χειρότερες επιδόσεις σε όλα τα μαθηματικά τεστ, σε σχέση
```
NEW:
```
είχαν κατά μέσον όρο χαμηλότερες επιδόσεις σε όλα τα πειράματα, σε σχέση
```
Evidence: «in all the five experiments, the strong right-handed individuals showed a poorer performance compared to most (if not all) their peers». Sala, Signorelli, Barsuola, Bolognese, Gobet, Frontiers in Psychology 8:948 (2017), https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00948/full

OLD:
```
Η πεποίθηση ότι υπάρχει σχέση ανάμεσα στο ταλέντο και στην αριστεροχειρία είναι παλιά, τουλάχιστον από την εποχή του αριστερόχειρα Λεονάρντο ντα Βίντσι, αν όχι του επίσης αριστερόχειρα Αριστοτέλη. Ο Αμαντέους Μότσαρτ, η Μαρί Κιουρί, ο Μαρκ Τουέιν, ο Μπιλ Γκέιτς, ο Μπαράκ Ομπάμα και ο «μάγος» της μπάλας Λιονέλ Μέσι ανήκουν στην ομάδα των αριστερόχειρων.
```
NEW:
```
Η πεποίθηση ότι υπάρχει σχέση ανάμεσα στο ταλέντο και στην αριστεροχειρία είναι παλιά. Αναφέρεται συχνά το παράδειγμα του αριστερόχειρα Λεονάρντο ντα Βίντσι. Τέτοια παραδείγματα δεν αποδεικνύουν κάτι: οι ίδιοι οι ερευνητές συνιστούν προσοχή στην ερμηνεία.
```
Evidence: The left-handedness of Aristotle, Mozart, Marie Curie is a popular list without evidence. The authors: «we need to be cautious in interpreting people’s hand preference – whether we see it as a sign of genius or a marker for cognitive impairment». https://theconversation.com/are-left-handed-people-more-gifted-than-others-our-study-suggests-it-may-hold-true-for-maths-79059

OLD:
```
των ανθρώπων δεν είναι αμιγώς δεξιόχειρες.
```
NEW:
```
των ανθρώπων δεν είναι δεξιόχειρες.
```
Evidence: «between 10% and 13.5% of the population are not right-handed». https://theconversation.com/are-left-handed-people-more-gifted-than-others-our-study-suggests-it-may-hold-true-for-maths-79059

OLD:
```
Οι αριστερόχειρες εμφανίζουν κατά μέσον όρο πιο ανεπτυγμένο δεξί ημισφαίριο εγκεφάλου, ενώ οι δεξιόχειρες πιο ανεπτυγμένο αριστερό ημισφαίριο.
```
NEW:
```
Είναι όμως έμμεση ένδειξη: πολλοί δεξιόχειρες έχουν παρόμοια δομή εγκεφάλου με τους αριστερόχειρες.
```
Evidence: «handedness is just an indirect expression of brain function … plenty of right-handed people will have a similar brain structure as left-handers». https://theconversation.com/are-left-handed-people-more-gifted-than-others-our-study-suggests-it-may-hold-true-for-maths-79059

OLD:
```
alt="Οι αριστερόχειρες είναι καλύτεροι από τους δεξιόχειρες στην επίλυση μαθηματικών προβλημάτων"
```
NEW:
```
alt="Παιδί γράφει τύπους σε πίνακα"
```
Evidence: Seen in the picture.

## 64 — number sense in infants
OLD:
```
Οι ερευνητές κατέληξαν στο συμπέρασμα ότι ορισμένα νήπια έχουν μια έμφυτη ικανότητα με τους αριθμούς, κάτι που τους συνοδεύει στην υπόλοιπη ζωή τους.<br />
```
NEW:
```
Βρέφη έξι μηνών που ξεχώριζαν καλύτερα τις ποσότητες είχαν, κατά μέσο όρο, καλύτερες επιδόσεις στα μαθηματικά τρία χρόνια αργότερα.<br />
```
Evidence: The same sentence stood twice and overstates: the children were followed to 3.5 years only. «Numerical preference scores at 6 months of age correlated with both standardized math test scores and nonsymbolic number comparison scores at 3.5 years of age». Starr, Libertus, Brannon, Number sense in infancy predicts mathematical abilities in childhood, PNAS 2013, doi 10.1073/pnas.1302751110

OLD:
```
Η ιδιαίτερη μαθηματική ικανότητα είναι κάτι με το οποίο εν μέρει γεννιέται κανείς, σύμφωνα με μια νέα αμερικανική επιστημονική έρευνα, που επιβεβαιώνει αυτό που πολλοί ανέκαθεν υποψιάζονταν: ότι τα μαθηματικά «μυαλά», σε ένα βαθμό τουλάχιστον, είναι έμφυτα.<br />
```
NEW:
```
Αυτό έδειξε αμερικανική έρευνα που δημοσιεύτηκε το 2013. Η διαφορά φαίνεται ήδη πριν από την ομιλία, αλλά η έρευνα δεν αποδεικνύει ότι είναι έμφυτη.<br />
```
Evidence: Brannon, quoted in the post itself and by Duke: even in the first six months «there's plenty of opportunity for environmental influence». https://www.today.duke.edu/2013/10/babymath

OLD:
```
με 48 νήπια ηλικίας έξι μηνών, τα οποία επανέλαβαν μετά από τρία χρόνια
```
NEW:
```
με 48 βρέφη ηλικίας έξι μηνών και τα εξέτασαν ξανά μετά από τρία χρόνια
```
Evidence: Six-month-old children are «βρέφη». https://www.today.duke.edu/2013/10/babymath : 48 children.

OLD:
```
μπορούσαν να διακρίνουν ανάμεσα στις δέκα και στις 20 κουκίδες σε μια οθόνη υπολογιστή, ήσαν αυτά επίσης που στην
```
NEW:
```
κοιτούσαν περισσότερο την οθόνη όπου ο αριθμός των κουκκίδων άλλαζε, για παράδειγμα από 10 σε 20, ήταν αυτά που στην
```
Evidence: The test was a preference for the changing screen: «the pattern of dots that flashed between arrays of 10 and 20 should appear more interesting to infants». https://www.today.duke.edu/2013/10/babymath

OLD:
```
Οι ερευνητές κατέληξαν στο συμπέρασμα ότι ορισμένα νήπια έχουν μια έμφυτη ικανότητα με τους αριθμούς, κάτι που τους συνοδεύει στην υπόλοιπη ζωή τους. Μάλιστα, η ικανότητα αυτή εμφανίζεται να υπάρχει άσχετα από το δείκτη νοημοσύνης (IQ) του παιδιού και τις επιδόσεις του στα μη αριθμητικά τεστ.
```
NEW:
```
Η σχέση αυτή παρέμεινε και όταν οι ερευνητές έλαβαν υπόψη τη γενική νοημοσύνη των παιδιών. Είναι όμως μικρή: σύμφωνα με την Μπράνον, το τεστ των βρεφών εξηγεί μόνο ένα μικρό ποσοστό των διαφορών στις μαθηματικές επιδόσεις.
```
Evidence: «This relationship held even after controlling for general intelligence» (Starr, Libertus, Brannon, Number sense in infancy predicts mathematical abilities in childhood, PNAS 2013, doi 10.1073/pnas.1302751110); Brannon: «our infant task only explains a small percentage of the variance in young children's math performance», https://www.today.duke.edu/2013/10/babymath

OLD:
```
Αυτή η βασική έμφυτη ικανότητα
```
NEW:
```
Αυτή η βασική ικανότητα
```
Evidence: Consistent with the previous paragraph.

OLD:
```
καθώς διέκριναν αν τα ζώα που τους κυνηγούσαν, ήσαν πολλά ή λίγα
```
NEW:
```
καθώς διέκριναν αν τα ζώα που τους κυνηγούσαν ήταν πολλά ή λίγα
```
Evidence: Punctuation.

OLD:
```
alt="Δεν γεννιούνται όλα τα παιδιά με το ίδιο μαθηματικό μυαλό"
```
NEW:
```
alt="Βρέφη"
```
Evidence: File name «Babies-opener.jpg»; the picture could not be opened from here (see IMG 64).

## 65 — cocoa flavanols
OLD:
```
Το λύσιμο αριθμητικών προβλημάτων γίνεται ευκολότερο όταν κάποιος πίνει μεγάλες ποσότητες ροφήματος σοκολάτας, που περιέχει φλαβονόλες, οι οποίες ανήκουν στην οικογένεια των φλαβονοειδών, που αποτελούν ισχυρές αντιοξειδωτικές ουσίες και κάνουν καλό στον εγκέφαλο.&nbsp;
```
NEW:
```
Βοηθά η σοκολάτα στα μαθηματικά; Βρετανική έρευνα του 2009 έδειξε κάτι πιο περιορισμένο: τριάντα ενήλικοι που ήπιαν ρόφημα κακάο με πολλές φλαβονόλες μέτρησαν λίγο καλύτερα αντίστροφα ανά τρία. Οι φλαβονόλες είναι ουσίες της οικογένειας των φλαβονοειδών και βρίσκονται στο κακάο, στα φρούτα και στα λαχανικά.&nbsp;
```
Evidence: «30 healthy adults consumed drinks containing 520 mg, 994 mg CF and a matched control … Consumption of both 520 mg and 994 mg CF significantly improved Serial Threes performance.» The old text promised that arithmetic becomes easier with much chocolate. Scholey, French, Morris, Kennedy, Milne, Haskell, Consumption of cocoa flavanols results in acute improvements in mood and cognitive performance during sustained mental effort, J. Psychopharmacology 2010, https://pubmed.ncbi.nlm.nih.gov/19942640/

OLD:
```
Επιπλέον η κατανάλωση πολλής σοκολάτας βοηθά κάποιον να μην κουράζεται το ίδιο, ιδίως νοητικά, μια ιδιιότητα πολύ χρήσιμη για όσους μαθητές και φοιτητές διαβάζουν για εξετάσεις. Αυτό διαπίστωσε μια νέα βρετανική επιστημονική έρευνα, που παρουσιάστηκε στο ετήσιο συνέδριο της Βρετανικής Ψυχολογικής Εταιρίας, σύμφωνα με την Telegraph.<br />
```
NEW:
```
Η έρευνα παρουσιάστηκε τον Απρίλιο του 2009 στο ετήσιο συνέδριο της Βρετανικής Ψυχολογικής Εταιρείας και δημοσιεύτηκε το 2010.<br />
```
Evidence: The advice for students before examinations is not supported by the study. Date: https://www.nutraingredients.com/Article/2009/04/07/Flavanol-rich-chocolate-drink-helps-maths-performance («presented this week at the British Psychological Society annual conf…», 7 April 2009).

OLD:
```
Η έρευνα, από ερευνητές του πανεπιστημίου Νορθάμπρια, υπό τον καθηγητή Ντέηβιντ Κένεντι, κατέληξε στο συμπέρασμα ότι η σοκολάτα είναι ωφέλιμη για όποιον εμπλέκεται σε διανοητικά δύσκολα καθήκοντα. Οι φλαβονόλες, που αποτελούν μέρος της ομάδας χημικών ουσιών που αποκαλούνται πολυφαινόλες, αυξάνουν τη ροή του αίματος στον εγκέφαλο.&nbsp;
```
NEW:
```
Στην ομάδα ήταν ο καθηγητής Ντέιβιντ Κένεντι του Πανεπιστημίου Νορθάμπρια. Οι ερευνητές υποθέτουν ότι το αποτέλεσμα συνδέεται με τη ροή του αίματος στον εγκέφαλο, αλλά ο μηχανισμός δεν είναι γνωστός.&nbsp;
```
Evidence: «While the mechanisms underlying the effects are unknown they may be related to known effects of CF on endothelial function and blood flow.» Scholey, French, Morris, Kennedy, Milne, Haskell, Consumption of cocoa flavanols results in acute improvements in mood and cognitive performance during sustained mental effort, J. Psychopharmacology 2010, https://pubmed.ncbi.nlm.nih.gov/19942640/

OLD:
```
Εθελοντές που υποβλήθηκαν σε διανοητικά τεστ, σημείωσαν καλύτερες επιδόσεις και ήσαν πιο ξεκούραστοι, αφού είχαν πιει πολλή σοκολάτα (500 mg). Αν και μια τέτοια ποσότητα είναι πολύ μεγάλη για να αποτελεί τμήμα μιας συνήθους διατροφής, οι ερευνητές είπαν ότι οι άνθρωποι πρέπει να καταναλώνουν σε τακτική βάση φλαβονόλες, που επίσης περιέχονται στα φρούτα και τα λαχανικά.&nbsp;
```
NEW:
```
Οι δόσεις ήταν 520 και 994 mg φλαβονόλες, όχι σοκολάτα. Σύμφωνα με δημοσίευμα της εποχής, 500 mg αντιστοιχούν σε περίπου πέντε σοκολάτες. Στην αντίστροφη μέτρηση ανά επτά δεν υπήρξε βελτίωση και με τη μεγάλη δόση τα λάθη αυξήθηκαν. Μικρότερη νοητική κούραση ανέφεραν μόνο όσοι ήπιαν τη δόση των 520 mg.&nbsp;
```
Evidence: «500 mg» is the amount of flavanols, not of chocolate. «The 994 mg CF beverage … also resulted in more errors during Serial Sevens. Increases in self-reported mental fatigue were significantly attenuated by the consumption of the 520 mg CF beverage only.» Scholey, French, Morris, Kennedy, Milne, Haskell, Consumption of cocoa flavanols results in acute improvements in mood and cognitive performance during sustained mental effort, J. Psychopharmacology 2010, https://pubmed.ncbi.nlm.nih.gov/19942640/ ; https://www.livescience.com/3443-chocolate-helps-math.html : «When the participants were asked to count backwards by sevens, the chocolate didn't help … 500mg, equal to about five bars of chocolate».

OLD:
```
Η Έμμα Γουάιτμαν, εκ των υπευθύνων της έρευνας, δήλωσε ότι και η στερεή σοκολάτα (όχι μόνο το ρόφημα) είναι αποτελεσματική - η μαύρη ακόμη περισσότερο από την γάλατος ή τη λευκή.
```
NEW:
```
Η έρευνα είναι μικρή και μετρά ένα παροδικό αποτέλεσμα. Δεν δείχνει ότι όποιος τρώει σοκολάτα μαθαίνει μαθηματικά και δεν αντικαθιστά τη συμβουλή γιατρού ή διαιτολόγου.
```
Evidence: The statement on solid, dark and milk chocolate has no support in the study, which tested drinks only; brief (d).

OLD:
```
<a href="http://www.typos.com.cy/">typos.com.cy</a>
```
NEW:
```
<a href="http://www.typos.com.cy/">typos.com.cy</a> και <a href="https://pubmed.ncbi.nlm.nih.gov/19942640/">Scholey κ.ά., Journal of Psychopharmacology (2010)</a>
```
Evidence: Source of the corrected data.

OLD:
```
alt="▪ Η σοκολάτα βοηθά στα μαθηματικά"
```
NEW:
```
alt="Πλάκα μαύρης σοκολάτας σε χρυσό περιτύλιγμα"
```
Evidence: Seen in the picture.

## 66 — learning deficits after the pandemic
OLD:
```
Νέα διεθνής επιστημονική έρευνα που ανέλυσε στοιχεία από πολλές χώρες</i>
```
NEW:
```
Διεθνής έρευνα του 2023 που ανέλυσε στοιχεία από 15 χώρες</i>
```
Evidence: Date and number: Betthäuser, Bach-Mortensen, Engzell, Nature Human Behaviour 2023, https://www.nature.com/articles/s41562-022-01506-4

OLD:
```
που αντιστοιχούν τουλάχιστον στο 35% - δηλαδή πάνω από το ένα τρίτο - ενός
```
NEW:
```
που αντιστοιχούν περίπου στο 35% - δηλαδή λίγο πάνω από το ένα τρίτο - ενός
```
Evidence: «students lost out on 0.14/0.4, or about 35%, of a school year’s worth of learning»; python: 0.14/0.4 = 0.35. Betthäuser, Bach-Mortensen, Engzell, Nature Human Behaviour 2023, https://www.nature.com/articles/s41562-022-01506-4

OLD:
```
<a href="https://www.lifo.gr/sites/default/files/styles/lifo_lightbox_open/public/articles/2023-01-30/math.jpg?itok=ix4hD01b"><img
```
NEW:
```
<img
```
Evidence: Dead link (404) around the picture; the picture itself loads (200).

OLD:
```
alt="Έρευνα: Οι μαθητές «έμειναν πίσω» εξαιτίας της πανδημίας, κυρίως στα Μαθηματικά"/></a>
```
NEW:
```
alt="Μαθήτρια λύνει ασκήσεις για την περίμετρο"/>
```
Evidence: Closing tag of the dead link; alt says what is seen.

OLD:
```
κατέληξε μια νέα διεθνής επιστημονική έρευνα που ανέλυσε στοιχεία από πολλές χώρες και εκτιμά
```
NEW:
```
κατέληξε μια διεθνής επιστημονική έρευνα που δημοσιεύτηκε τον Ιανουάριο του 2023 και εκτιμά
```
Evidence: The post is of June 2023 and the picture path of 30 January 2023; paper: Nature Human Behaviour 7 (2023).

OLD:
```
μέχρι τα μέσα του 2022, δηλαδή είχαν διαρκέσει τουλάχιστον δυόμισι χρόνια.
```
NEW:
```
μέχρι τα μέσα του 2022, δηλαδή πάνω από δύο χρόνια.
```
Evidence: March 2020 to mid-2022 is about 2¼ years, not 2½.

OLD:
```
την ανάγκη λήψη πρωτοβουλιών
```
NEW:
```
την ανάγκη λήψης πρωτοβουλιών
```
Evidence: Grammar.

OLD:
```
Η νέα μελέτη εκτιμά ότι το 95% των μαθητών παγκοσμίως - δηλαδή σχεδόν όλοι - επηρεάστηκαν αρνητικά από το αναγκαστικό κλείσιμο των σχολείων και τα άλλα περιοριστικά μέτρα.
```
NEW:
```
Η μελέτη αναφέρει την εκτίμηση ότι τα κλειστά σχολεία επηρέασαν το 95% των μαθητών παγκοσμίως. Δεν βρήκε όμως στοιχεία για τις χώρες χαμηλού εισοδήματος.
```
Evidence: «school closures, which are estimated to have affected 95% of the world’s student population» (a figure quoted from elsewhere); «We found no studies on low-income countries that met our inclusion criteria». Betthäuser, Bach-Mortensen, Engzell, Nature Human Behaviour 2023, https://www.nature.com/articles/s41562-022-01506-4

## 67 — interview on mathematics teaching 2016
OLD:
```
λέει η αντιπρόεδρος της Ένωσης Ερευνητών της Διδακτικής των Μαθηματικών.&nbsp;</div>
```
NEW:
```
λέει η αντιπρόεδρος της Ένωσης Ερευνητών της Διδακτικής των Μαθηματικών, Μαριάννα Τζεκάκη, σε συνέντευξή της το 2016.&nbsp;</div>
```
Evidence: The post (1 March 2016) is an interview, not a study; the date is needed because the text says «σήμερα», «ήδη για 5 χρόνια».

OLD:
```
της κ Τζεκάκη
```
NEW:
```
της κ. Τζεκάκη
```
Evidence: Typo.

OLD:
```
η εικόνα από τους ουσιαστικές γνώσεις
```
NEW:
```
η εικόνα από τις ουσιαστικές γνώσεις
```
Evidence: Typo.

OLD:
```
είναι πραγματικά απογοητευτικές. Και μπορώ
```
NEW:
```
είναι πραγματικά απογοητευτική. Και μπορώ
```
Evidence: Agreement with «η εικόνα».

OLD:
```
ότι χειροτερεύουν χρόνο με τον χρόνο
```
NEW:
```
ότι χειροτερεύει χρόνο με τον χρόνο
```
Evidence: Agreement.

OLD:
```
ένα από τους παράγοντες που καθυστερούν
```
NEW:
```
έναν από τους παράγοντες που καθυστερούν
```
Evidence: Typo.

OLD:
```
την εκπαίδευση και τη γενικότερα τη μόρφωση
```
NEW:
```
την εκπαίδευση και γενικότερα τη μόρφωση
```
Evidence: Typo.

OLD:
```
με την οποία κανείς πρέπει να ασχοληθεί
```
NEW:
```
με την οποία πρέπει κανείς να ασχοληθεί
```
Evidence: Word order: as printed it can be read as «nobody».

OLD:
```
alt="Μελέτη: Τα ελληνόπουλα δεν μπορούν να λύσουν ένα απλό πρόβλημα στα Μαθηματικά"
```
NEW:
```
alt="Μαθήτρια σκυφτή μπροστά στον πίνακα"
```
Evidence: Seen in the picture.

## 68 — Descartes and Fermat
OLD:
```
alt="Πολύχρωμο μπάνερ 16:9 René Descartes αριστερά με βιβλία Géométrie, Discours de la Méthode 1637, καλλιτεχνική απεικόνιση με μπλε-χρυσό πλαίσιο baroque, δεξιά Pierre de Fermat με μπλε χρυσό ένδυμα, στο κέντρο μεγάλο χρυσό έμβλημα VS με δάφνες και κεραυνούς, φόντο βαθύ μπλε με μαθηματικά x^2+y^2=r^2, x^n+y^n=z^n, n&gt;2 No Solutions, σύμβολα ολοκληρώματος, Δ, π, ρίζες, κάτω λεζάντα με χρονολογίες 1596-1650 vs 1607-1665 Analytic Geometry vs Number Theory, ισορροπημένη όχι φορτωμένη όχι μινιμαλιστική."
```
NEW:
```
alt="Ο Descartes και ο Fermat αντικριστά, με τις χρονολογίες 1596–1650 και 1607–1665"
```
Evidence: The alt text was the description given to the image generator.

OLD:
```
Τον Ιούνιο του 1637, ο Γάλλος
```
NEW:
```
Το 1637 ο Γάλλος
```
Evidence: The month was not found in the sources read; «published at Leiden in 1637», https://mathshistory.st-andrews.ac.uk/Biographies/Descartes/

OLD:
```
δημοσίευσε το <em>Λόγος περί της Μεθόδου</em>
```
NEW:
```
δημοσίευσε τον <em>Λόγο περί της Μεθόδου</em>
```
Evidence: Grammar.

OLD:
```
εισήγαγε το σύστημα συντεταγμένων που χρησιμοποιούμε ακόμη σήμερα — με οριζόντιο και κατακόρυφο άξονα, και μια τιμή «x» και «y» για κάθε σημείο. Σήμερα το ονομάζουμε <strong>καρτεσιανό σύστημα</strong>, προς τιμήν του.
```
NEW:
```
έδειξε πώς μια καμπύλη περιγράφεται με μια εξίσωση ανάμεσα σε δύο άγνωστα μήκη, x και y. Οι δύο κάθετοι άξονες που χρησιμοποιούμε σήμερα δεν υπάρχουν ακόμη στο βιβλίο· προστέθηκαν από μαθηματικούς που το εξήγησαν και το συμπλήρωσαν. Το σύστημα ονομάζεται <strong>καρτεσιανό</strong> προς τιμήν του.
```
Evidence: «nowhere in La Géométrie does the modern rectangular coordinate system appear. This and other improvements were added by mathematicians who took it upon themselves to clarify and explain Descartes' work.» https://en.wikipedia.org/w/index.php?title=La_G%C3%A9om%C3%A9trie&action=raw

OLD:
```
έναν δικηγόρο και μαθηματικό από
```
NEW:
```
έναν νομικό και μαθηματικό από
```
Evidence: He was a councillor of the parliament of Toulouse, https://mathshistory.st-andrews.ac.uk/Biographies/Fermat/ ; the next section says «δικαστικός».

OLD:
```
</strong>, ο σημαντικότερος βιογράφος του Fermat, παρατήρησε πως λίγες επιστημονικές διαμάχες αποκαλύπτουν τόσο πολλά για τους χαρακτήρες των εμπλεκομένων, δείχνοντας πόσο μπορούν τα προσωπικά συναισθήματα να επηρεάσουν φαινομενικά ορθολογικές συζητήσεις.
```
NEW:
```
</strong>, βιογράφος του Fermat, γράφει ότι η πικρία αυτής της διαμάχης δηλητηρίασε κάθε πιθανότητα συνεργασίας ανάμεσα στους δύο μεγαλύτερους μαθηματικούς της εποχής.
```
Evidence: The old paraphrase could not be traced. Mahoney writes: «the bitterness of the dispute … poisoned any chance for cooperation between the two greatest mathematicians of the time». M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf

OLD:
```
🏛️ Ο «απόβλητος» δικηγόρος
```
NEW:
```
🏛️ Ο νομικός από την Τουλούζη
```
Evidence: Fits the corrected paragraph below.

OLD:
```
Αυτό τον έκανε, στα μάτια των καθιερωμένων μαθηματικών κύκλων του Παρισιού, έναν «απόβλητο».&nbsp;</p>
```
NEW:
```
Η επαφή του με τους μαθηματικούς του Παρισιού γινόταν κυρίως με επιστολές.&nbsp;</p>
```
Evidence: No source for «απόβλητος»; Mahoney: from the spring of 1636 he corresponded with Mersenne and Roberval, and Roberval was his «friend and spokesman». M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf

OLD:
```
Και όμως, ο Fermat είχε ήδη αναπτύξει τη δική του εκδοχή αναλυτικής γεωμετρίας — αν και ο Descartes είχε συλλάβει την ιδέα νωρίτερα, ήταν στην πραγματικότητα ο Fermat εκείνος που την παρουσίασε πρώτος δημόσια στους μαθηματικούς κύκλους του Παρισιού, στο έργο του <em>Introduction to Plane and Solid Loci</em> (1637).</p>
```
NEW:
```
Ο Fermat είχε ήδη αναπτύξει τη δική του αναλυτική γεωμετρία. Την είχε γράψει ως την άνοιξη του 1636, στο έργο <em>Ad locos planos et solidos isagoge</em> (Εισαγωγή στους επίπεδους και στερεούς τόπους), που κυκλοφόρησε σε χειρόγραφα. Οι δύο άνδρες δούλεψαν ανεξάρτητα και οι μέθοδοί τους ήταν σχεδόν ίδιες.</p>
```
Evidence: «By the time Fermat began corresponding with Mersenne and Roberval in the spring of 1636, he had already composed his “Ad locos planos et solidos isagoge”, in which he set forth a system of analytic geometry almost identical with that developed by Descartes … the two systems stemmed from entirely independent research and the question of priority is both complex and unenlightening». The claim that Descartes had the idea earlier is therefore cut. M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf

OLD:
```
🌀 Το «Φύλλο» που ταπείνωσε τον Descartes
```
NEW:
```
🌀 Το «Φύλλο» που γύρισε εναντίον του Descartes
```
Evidence: Fits the corrected story.

OLD:
```
Όταν ο Fermat, μέσω του κοινού τους φίλου Marin Mersenne, έλαβε τη μέθοδο του Descartes, την επέκρινε ως υπερβολικά περίπλοκη, προτείνοντας τη δική του, πολύ απλούστερη προσέγγιση.&nbsp;</p>
```
NEW:
```
Το 1637 ο Fermat, ύστερα από παράκληση του Marin Mersenne, σχολίασε αυστηρά τη <em>Διοπτρική</em> του Descartes. Ο Descartes απάντησε χτυπώντας τη μέθοδο του Fermat για τις εφαπτόμενες, που την έβλεπε ως ανταγωνιστική της δικής του.&nbsp;</p>
```
Evidence: The order of events was wrong. «he read Descartes’s Dioptrique. In a letter to Mersenne, which opened the controversy … Fermat severely criticized the work»; «Descartes launched a counterattack aimed at Fermat’s method of tangents»; «Viewing Fermat’s methods as rivals to his own». M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf ; also https://mathshistory.st-andrews.ac.uk/Biographies/Fermat/

OLD:
```
<p>Ο Descartes, γνωστός για την αυτοπεποίθησή του, δεν άντεχε την ιδέα ενός λιγότερο καταξιωμένου «ερασιτέχνη» να επικρίνει το έργο του, και απάντησε στον Mersenne, με απορριπτική διάθεση, ζητώντας να μεταφέρει στον Fermat να σκέφτεται τα επόμενα κείμενά του πιο προσεκτικά.</p>
```
NEW:
```
<p>Προσπάθησε να δείξει ότι ο συλλογισμός του Fermat ήταν λανθασμένος και ότι η μέθοδός του είχε στενά όρια. Το καλοκαίρι του 1638 παραδέχτηκε ότι είχε άδικο.</p>
```
Evidence: The letter with the advice to Fermat could not be traced. «Descartes tried to show that the former were at once paralogistic in their reasoning and limited in their application»; «the two men made formal peace in the summer of 1638, when Descartes admitted his error in criticizing Fermat’s methods». M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf

OLD:
```
Για να αποδείξει το σημείο του, ο Fermat προκάλεσε τον Descartes να βρει την εφαπτομένη μιας συγκεκριμένης καμπύλης — της εξίσωσης x³+y³=3axy, γνωστής σήμερα ως <strong>«Φύλλο του Descartes»</strong> (Folium of Descartes). Ο Descartes, χρησιμοποιώντας τη δική του μέθοδο, <strong>απέτυχε</strong> να λύσει το πρόβλημα.</p>
```
NEW:
```
Στη διάρκεια της διαμάχης, το 1638, ο Descartes προκάλεσε τον Fermat να βρει την εφαπτομένη σε τυχαίο σημείο της καμπύλης x³ + y³ = 3axy, γνωστής σήμερα ως <strong>«Φύλλο του Descartes»</strong> (Folium of Descartes). Ο Fermat <strong>έλυσε</strong> το πρόβλημα εύκολα. Ο ίδιος ο Descartes δεν τα είχε καταφέρει με τη δική του μέθοδο. Περισσότερα για την καμπύλη υπάρχουν <a href="https://www.eisatopon.gr/2025/10/folium-descartes.html">σε άλλη ανάρτηση</a>.</p>
```
Evidence: The roles were reversed. «Descartes challenged Pierre de Fermat to find the tangent line to the curve at an arbitrary point … Fermat solved the problem easily, something Descartes was unable to do.» https://en.wikipedia.org/w/index.php?title=Folium_of_Descartes&action=raw The live post 2647719448416462882 (200) tells it correctly.

OLD:
```
ο Fermat είχε αναπτύξει τη δική του εκδοχή, βασισμένη στην αρχή του ελάχιστου χρόνου, ενώ ο Descartes είχε ήδη δημοσιεύσει τη δική του παραγωγή του ίδιου νόμου.&nbsp;</p>
```
NEW:
```
ο Descartes είχε δημοσιεύσει τον νόμο το 1637, αλλά ο Fermat δεν δεχόταν την εξήγησή του.&nbsp;</p>
```
Evidence: In 1637 Fermat had no version of his own; the principle of least time is of 1662. M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf

OLD:
```
Η αντιπαράθεση αυτή θα ξανάνοιγε δεκαετίες αργότερα, στη δεκαετία του 1650, όταν ο Claude Clerselier ετοίμαζε την έκδοση της αλληλογραφίας του Descartes.</p>
```
NEW:
```
Η αντιπαράθεση ξανάνοιξε στα τέλη της δεκαετίας του 1650, όταν ο Claude Clerselier ετοίμαζε την έκδοση της αλληλογραφίας του Descartes. Το 1662 ο Fermat ξεκίνησε από την αρχή ότι το φως ακολουθεί τη διαδρομή που απαιτεί τον ελάχιστο χρόνο και βρήκε, προς έκπληξή του, τον ίδιο ακριβώς νόμο.</p>
```
Evidence: «Fermat returned to the original subject of optics only in the late 1650’s, when Claude Clerselier reopened the old argument while preparing his edition of Descartes’s Letters»; «in 1662 undertook a mathematical derivation of the law of refraction»; «somewhat to his surprise … arrives at Descartes’s law of refraction». M. S. Mahoney, «Fermat», Dictionary of Scientific Biography, https://mathshistory.st-andrews.ac.uk/DSB/Fermat.pdf

OLD:
```
Στο τέλος, η ιστορία δικαίωσε πλήρως τον Fermat: οι μέθοδοί του για εφαπτόμενες και ακρότατα αποδείχθηκαν τόσο θεμελιώδεις, που έθεσαν άμεσα τις βάσεις πάνω στις οποίες ο Newton και ο Leibniz θα οικοδομούσαν, λίγες δεκαετίες αργότερα, τον ίδιο τον απειροστικό λογισμό.</p>
```
NEW:
```
Στις εφαπτόμενες δικαιώθηκε ο Fermat, και οι μέθοδοί του ήταν ένα από τα βήματα προς τον απειροστικό λογισμό του Newton και του Leibniz. Ο Newton έγραψε ότι οι πρώτες του ιδέες προήλθαν από τον τρόπο του Fermat να φέρνει εφαπτόμενες.</p>
```
Evidence: Softened. «Isaac Newton wrote that his own early ideas about calculus came directly from “Fermat's way of drawing tangents”» (Simmons), https://en.wikipedia.org/w/index.php?title=Pierre_de_Fermat&action=raw

## 69 — Tycho Brahe, duel
OLD:
```
Σαν σήμερα το 1566, μέρος της μύτης του <a href="https://en.wikipedia.org/wiki/Tycho_Brahe">Tycho Brahe</a> κόπηκε σε μια μονομαχία με έναν άλλο Δανό ευγενή.&nbsp;</div>
```
NEW:
```
Στις 29 Δεκεμβρίου 1566 ο Δανός αστρονόμος <a href="https://en.wikipedia.org/wiki/Tycho_Brahe">Tycho Brahe</a>, που ήταν τότε 20 ετών, έχασε ένα κομμάτι της μύτης του σε μονομαχία με σπαθιά. Αντίπαλός του ήταν ο Manderup Parsberg, επίσης Δανός ευγενής και τρίτος εξάδελφός του.&nbsp;</div>
```
Evidence: The post appeared on 30 December with «Σαν σήμερα»; the duel was the day before. «On 29 December 1566 at the age of 20, Tycho lost part of his nose in a sword duel with a fellow Danish nobleman, his third cousin Manderup Parsberg.» https://en.wikipedia.org/w/index.php?title=Tycho_Brahe&action=raw

OLD:
```
Η διαμάχη ήταν για ένα σημείο των μαθηματικών. Είχε μια τεχνητή μύτη από ασήμι και χρυσό.
```
NEW:
```
Ο καβγάς είχε αρχίσει στις 10 Δεκεμβρίου, σε έναν αρραβώνα: οι δύο νέοι είχαν πιει και μάλωσαν για το ποιος ήταν καλύτερος στα μαθηματικά. Ο Brahe φορούσε από τότε τεχνητή μύτη. Λεγόταν ότι ήταν από ασήμι και χρυσό, αλλά η ανάλυση δείγματος από τα οστά του, μετά την εκταφή του 2010, έδειξε ορείχαλκο.
```
Evidence: «At an engagement party … on 10 December the two had drunkenly quarreled over who was the superior mathematician»; «said to be made of silver and gold. In November 2012, Danish and Czech researchers reported that the prosthesis was actually made of brass after chemically analyzing a small bone sample from the nose from the body exhumed in 2010.» https://en.wikipedia.org/w/index.php?title=Tycho_Brahe&action=raw

OLD:
```
alt="Διαμάχη για μαθηματικά το 1566"
```
NEW:
```
alt="Πορτρέτο του Tycho Brahe με λευκό περιλαίμιο και χρυσή αλυσίδα"
```
Evidence: Seen in the picture.

## 71 — Hooke, Newton, Halley
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgZkem_pjXSJujst15Z5yjJaUoE5mWiTw1vVulTH6MGUqHXRe1Vjm7651MBOIHGF9egj6_HRB-0gIWthN-Rcnj7M8-jHZjYZPZlztbTKpoMco-NC0xTqpZvJre9xr3BdAG9fDy_kMeATYQRihRwpEySpFr_DJXxssg7ThQ96oC7B6cq6H-pWgS4_dUidUk/s1440/AQNhqpon_oTFj2sKbbj6L-hxtdyc3mEqD9FGZ0k_GUXbjxJ2mI-w1MbAVFKNZ-CutNO2I7NvtAdOUTe5p6PiLCgwOQUSNMhlNdbkEPhvlp1-W5OpyUNEWqUuvoDa3TNe.png" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:680px;max-width:100%;" alt="Πορτρέτα των Hooke, Newton και Halley σε σύνθεση" border="0" data-original-height="810" data-original-width="1440" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgZkem_pjXSJujst15Z5yjJaUoE5mWiTw1vVulTH6MGUqHXRe1Vjm7651MBOIHGF9egj6_HRB-0gIWthN-Rcnj7M8-jHZjYZPZlztbTKpoMco-NC0xTqpZvJre9xr3BdAG9fDy_kMeATYQRihRwpEySpFr_DJXxssg7ThQ96oC7B6cq6H-pWgS4_dUidUk/s1600/AQNhqpon_oTFj2sKbbj6L-hxtdyc3mEqD9FGZ0k_GUXbjxJ2mI-w1MbAVFKNZ-CutNO2I7NvtAdOUTe5p6PiLCgwOQUSNMhlNdbkEPhvlp1-W5OpyUNEWqUuvoDa3TNe.png" /></a></div>
```
NEW:
```

```
Evidence: AI picture with an invented face of Robert Hooke: «No authenticated portrait of Robert Hooke exists», https://en.wikipedia.org/w/index.php?title=Robert_Hooke&action=raw

OLD:
```
Ως <strong data-end="719" data-start="687">γραμματέας της Royal Society</strong>, ο Hooke έστειλε στον Νεύτωνα μια «υπόθεση»:
```
NEW:
```
Ο Hooke, που είχε αναλάβει την αλληλογραφία της Royal Society, έγραψε στον Νεύτωνα τον Νοέμβριο του 1679 και του ανέφερε μια ιδέα:
```
Evidence: «In November 1679, Hooke initiated a notable exchange of letters with Newton … he had been appointed to manage the Royal Society's correspondence». https://en.wikipedia.org/w/index.php?title=Robert_Hooke&action=raw

OLD:
```
που <strong data-end="1074" data-start="1031">πέφτει προς το διαπερατό κέντρο της Γης</strong>, λαμβάνοντας υπόψη μόνο την <strong data-end="1126" data-start="1103">ημερήσια περιστροφή</strong> της;
```
NEW:
```
που πέφτει από ψηλά, αν η Γη περιστρέφεται και δεν το εμπόδιζε το έδαφος;
```
Evidence: «how the falling body could experimentally reveal the Earth's motion … how its motion could continue if the solid Earth had not been in the way, on a spiral path to the centre». https://en.wikipedia.org/w/index.php?title=Robert_Hooke&action=raw

OLD:
```
Η ένταση αυτή ήταν αρκετή για να οδηγήσει τον Νεύτωνα να <strong data-end="1366" data-start="1338">επανεξετάσει συστηματικά</strong> το πρόβλημα της βαρύτητας.
```
NEW:
```
Στις 6 Ιανουαρίου 1680 ο Hooke έγραψε και την υπόθεσή του για τη δύναμη: η έλξη είναι αντιστρόφως ανάλογη του τετραγώνου της απόστασης από το κέντρο. Ο ίδιος ο Νεύτωνας παραδέχτηκε αργότερα ότι η αλληλογραφία αυτή ξύπνησε ξανά το ενδιαφέρον του για την αστρονομία.
```
Evidence: «writing on 6 January 1680 to Newton, Hooke communicated his “supposition … that the Attraction always is in a duplicate proportion to the Distance from the Center Reciprocall”»; «Newton also acknowledged his correspondence with Hooke in 1679–1680 had reawakened his dormant interest in astronomical matters». https://en.wikipedia.org/w/index.php?title=Robert_Hooke&action=raw

OLD:
```
<p data-end="1860" data-start="1474">Μέσα από την επεξεργασία του προβλήματος, ο Νεύτωνας διατύπωσε την κεντρική πρόταση ότι, υπό την επίδραση <strong data-end="1603" data-start="1580">κεντρομόλου δύναμης</strong> της μορφής<br data-end="1617" data-start="1614" />
<span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>F</mi><mo>∝</mo><mfrac><mn>1</mn><msup><mi>r</mi><mn>2</mn></msup></mfrac></mrow><annotation encoding="application/x-tex">F \propto \frac{1}{r^2}</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="mord"><span class="mfrac"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span><span class="mclose nulldelimiter"></span></span></span></span></span><br data-end="1649" data-start="1646" />
ένα ουράνιο σώμα κινείται σε <strong data-end="1689" data-start="1678">έλλειψη</strong> γύρω από το <strong data-end="1724" data-start="1702">κέντρο της δύναμης</strong> (στην <strong data-end="1749" data-start="1731">κατώτερη εστία</strong> της έλλειψης), ενώ το διάνυσμα θέσης προς το κέντρο <strong data-end="1841" data-start="1802">σαρώνει ίσα εμβαδά σε ίσους χρόνους</strong> (νόμος εμβαδών).</p>
```
NEW:
```
<p>Ο Νεύτωνας απέδειξε ότι, αν ένα σώμα κινείται σε <strong>έλλειψη</strong> και η δύναμη κατευθύνεται πάντα προς τη μία εστία της, τότε η δύναμη είναι αντιστρόφως ανάλογη του τετραγώνου της απόστασης:</p><p style="text-align: center;">\(F\propto \dfrac{1}{r^2}\)</p><p>Απέδειξε επίσης ότι, για κάθε δύναμη που κατευθύνεται προς ένα σταθερό κέντρο, η ακτίνα από το κέντρο προς το σώμα <strong>σαρώνει ίσα εμβαδά σε ίσους χρόνους</strong> (νόμος των εμβαδών).</p>
```
Evidence: MacTutor: «found a proof that Kepler's areal law was a consequence of centripetal forces, and he also showed that if the orbital curve is an ellipse under the action of central forces then the radial dependence of the force is inverse square … in De Motu he only gave a proof of the converse theorem». https://mathshistory.st-andrews.ac.uk/Biographies/Newton/ «κατώτερη εστία» has no meaning, and the area law holds for every central force. The formula was pasted KaTeX markup, which the page shows without its style.

OLD:
```
<p data-end="2601" data-start="1862">Για να φτάσει εκεί, ο Νεύτωνας αξιοποίησε την έννοια των <strong data-end="1928" data-start="1919">ορίων</strong> (fluxions) που είχε αναπτύξει ήδη από το <strong data-end="1978" data-start="1970">1665</strong>, μετατρέποντας <strong data-end="2015" data-start="1994">γεωμετρικές ιδέες</strong> σε <strong data-end="2049" data-start="2019">ακριβή μαθηματική δυναμική</strong>.<br data-end="2053" data-start="2050" />
Ο Hooke είχε υποψιαστεί ότι οι πλανήτες κινούνται από <strong data-end="2134" data-start="2107">κεντρική ελκτική δύναμη</strong> (ανάλογη του <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi mathvariant="normal">/</mi><mi>r</mi></mrow><annotation encoding="application/x-tex">1/r</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord">1/</span><span class="mord mathnormal">r</span></span></span></span>), αλλά <strong data-end="2170" data-start="2163">δεν</strong> είχε προσδιορίσει τη <strong data-end="2217" data-start="2192">γεωμετρία της τροχιάς</strong>· επιπλέον είχε υποστηρίξει (εκ των υστέρων λανθασμένα) ότι η <strong data-end="2291" data-start="2279">ταχύτητα</strong> του πλανήτη είναι <strong data-end="2333" data-start="2310">αντιστρόφως ανάλογη</strong> της απόστασης από το κέντρο.<br data-end="2365" data-start="2362" />
Ο Νεύτωνας αντέτεινε ότι, συμβατά με τον νόμο του αντιστρόφου τετραγώνου, η ταχύτητα είναι <strong data-end="2491" data-start="2456">αντιστρόφως ανάλογη της κάθετης</strong> από το κέντρο προς την <strong data-end="2541" data-start="2515">εφαπτομένη της τροχιάς</strong> — κρίσιμη διόρθωση που «κλειδώνει» την <strong data-end="2595" data-start="2581">ελλειπτική</strong> λύση.</p>
```
NEW:
```
<p>Ο Νεύτωνας είχε αρχίσει να αναπτύσσει τον απειροστικό λογισμό, τη <strong>μέθοδο των ροών</strong> (fluxions), ήδη από το 1665–1666.</p><p>Ο Hooke είχε μαντέψει σωστά τον νόμο του αντιστρόφου τετραγώνου, αλλά δεν έδωσε μαθηματική απόδειξη. Από την υπόθεσή του έβγαλε και ένα λάθος συμπέρασμα: ότι η ταχύτητα του πλανήτη είναι αντιστρόφως ανάλογη της απόστασής του από το κέντρο.</p><p>Το σωστό, που προκύπτει από τον νόμο των εμβαδών, είναι ότι η ταχύτητα είναι αντιστρόφως ανάλογη της <strong>κάθετης απόστασης του κέντρου από την εφαπτομένη</strong> της τροχιάς. Τα δύο μεγέθη συμπίπτουν μόνο στα σημεία όπου η κίνηση είναι κάθετη στην ακτίνα, όπως στο περιήλιο και στο αφήλιο.</p>
```
Evidence: The text gave Hooke a force proportional to 1/r; he wrote 1/r²: «in a duplicate proportion to the Distance from the Center Reciprocall … Consequently as Kepler Supposes Reciprocall to the Distance. (Hooke's inference about the velocity is incorrect.)» https://en.wikipedia.org/w/index.php?title=Robert_Hooke&action=raw Computed for an ellipse with a=2, b=1.2 (ma8C_calc.py): v·p = 2.4, 2.4, 2.4, 2.4 at r = 0.40, 1.14, 2.67, 3.58, while v·r = 2.40, 3.61, 3.77, 2.45. Fluxions are not «limits»; plague years 1665–1666, https://mathshistory.st-andrews.ac.uk/Biographies/Newton/

OLD:
```
Το <strong data-end="2685" data-start="2677">1684</strong>, ο
```
NEW:
```
Τον Αύγουστο του <strong data-end="2685" data-start="2677">1684</strong>, κατά πάσα πιθανότητα, ο
```
Evidence: «Halley's visit to Newton in Cambridge in 1684 probably occurred in August.» https://en.wikipedia.org/w/index.php?title=Philosophi%C3%A6_Naturalis_Principia_Mathematica&action=raw

OLD:
```
</strong>, παρά τα ψυχικά σκαμπανεβάσματα του Νεύτωνα εκείνη την περίοδο.</p>
```
NEW:
```
</strong>.</p>
```
Evidence: Unsupported gossip.

OLD:
```
<strong data-end="3338" data-start="3306">Εφαρμογή σε ιδεώδη συστήματα</strong> και γενικές αρχές δυναμικής,
```
NEW:
```
<strong data-end="3338" data-start="3306">Κίνηση μέσα σε μέσα με αντίσταση</strong>, όπως ο αέρας και το νερό,
```
Evidence: «a second book, which largely concerns motion through resisting mediums». https://en.wikipedia.org/w/index.php?title=Philosophi%C3%A6_Naturalis_Principia_Mathematica&action=raw

OLD:
```
(νόμοι, λήμματα, γεωμετρική απόδειξη σχέσεων),
```
NEW:
```
(νόμοι, λήμματα, κίνηση χωρίς αντίσταση),
```
Evidence: «Book 1 … concerns motion in the absence of any resisting medium». https://en.wikipedia.org/w/index.php?title=Philosophi%C3%A6_Naturalis_Principia_Mathematica&action=raw

OLD:
```
<p data-end="3819" data-start="3446">Παρότι ο Νεύτωνας διέθετε ήδη τον <strong data-end="3501" data-start="3480">διαφορικό λογισμό</strong>, τα <em data-end="3517" data-start="3506">Principia</em> γράφτηκαν σε <strong data-end="3561" data-start="3531">συνθετική γεωμετρική μορφή</strong> (στα <strong data-end="3579" data-start="3567">λατινικά</strong>), επιλογή που έδινε <strong data-end="3615" data-start="3600">αυστηρότητα</strong> και <strong data-end="3633" data-start="3620">διαφάνεια</strong> στις αποδείξεις.<br data-end="3653" data-start="3650" />
Πολλοί ιστορικοί θεωρούν ότι ο Νεύτωνας <strong data-end="3718" data-start="3693">υπολόγιζε με fluxions</strong> και <strong data-end="3748" data-start="3723">παρουσίαζε γεωμετρικά</strong>· σε κάθε περίπτωση, το αποτέλεσμα ήταν ένα <strong data-end="3818" data-start="3792">αριστούργημα ακριβείας</strong>.</p>
```
NEW:
```
<p>Τα <em>Principia</em> γράφτηκαν στα <strong>λατινικά</strong> και σε <strong>γεωμετρική μορφή</strong>, χωρίς τον συμβολισμό των ροών. Στην αρχή του πρώτου βιβλίου όμως υπάρχει η μέθοδος των «πρώτων και τελευταίων λόγων», μια γεωμετρική μορφή του απειροστικού λογισμού.</p>
```
Evidence: «It opens with a collection of mathematical lemmas on “the method of first and last ratios”, a geometrical form of infinitesimal calculus.» https://en.wikipedia.org/w/index.php?title=Philosophi%C3%A6_Naturalis_Principia_Mathematica&action=raw The claim that historians think he calculated with fluxions and rewrote everything is not supported there and is cut.

OLD:
```
alt="Απεικόνιση ελλειπτικής τροχιάς με εστία στο κέντρο δύναμης"
```
NEW:
```
alt="Σελίδα του 1609 με λατινικό κείμενο και ξυλογραφία έλλειψης μέσα σε κύκλο"
```
Evidence: Seen in the picture.

## 72 — Newton clock
OLD:
```
alt="Sir Isaac Newton watch"/></a></div>
```
NEW:
```
alt="Ρολόι τοίχου με τον Νεύτωνα και μαθηματικές παραστάσεις αντί για αριθμούς"/></a></div>
<div style="text-align: justify;">Ρολόι τοίχου με το πορτρέτο του Isaac Newton. Στη θέση κάθε ώρας υπάρχει μια παράσταση με την ίδια τιμή. Μπορείτε να τις υπολογίσετε και τις δώδεκα;</div>
<ul>
<li>Ώρα 1: \(e^{\pi i}\cos\pi\)</li>
<li>Ώρα 2: \(\log_{10}(100)\)</li>
<li>Ώρα 3: \(\int_1^2 2x\,dx\)</li>
<li>Ώρα 4: \(\left(2\sin\frac{\pi}{2}\right)^2\)</li>
<li>Ώρα 5: \(\sqrt[3]{125}\)</li>
<li>Ώρα 6: \(3!\)</li>
<li>Ώρα 7: \(0111_2\)</li>
<li>Ώρα 8: \(\prod_{k=0}^{1}(2k+2)\)</li>
<li>Ώρα 9: \(\sqrt{81}\)</li>
<li>Ώρα 10: \(\log_2(1024)\)</li>
<li>Ώρα 11: \(B_{16}\)</li>
<li>Ώρα 12: \(\sum_{i=1}^{3}(3i-2)\)</li>
</ul>
<details><summary>Πώς βγαίνουν οι πιο δύσκολες;</summary>
<ul>
<li>Ώρα 1: \(e^{\pi i}=-1\) και \(\cos\pi=-1\), άρα το γινόμενο είναι \(1\).</li>
<li>Ώρα 3: \(2^2-1^2=3\).</li>
<li>Ώρα 7: στο δυαδικό σύστημα \(0111_2=4+2+1=7\).</li>
<li>Ώρα 8: \(2\cdot 4=8\).</li>
<li>Ώρα 11: στο δεκαεξαδικό σύστημα το ψηφίο B σημαίνει \(11\).</li>
<li>Ώρα 12: \(1+4+7=12\).</li>
</ul>
</details>
```
Evidence: All twelve read from the picture and computed with sympy (ma8C_calc.py): clock [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].

## 73 — Neptune
OLD:
```
<h2 style="color: #245b9e; font-size: 24px; margin: 0px 0px 20px;">
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWxuNLC_xvEK-WvhMRGqFsKl_Vt6BmI3y1wy96kfB3JfmlimmrhvD07pl1qP6Nnwt2SEX9-gdMgHGssaw6fWHmEblh1MNK4HZJcNgdGNc9-OTM_DV-PuDQeaVQC7ZI2g-jnpsbobpTvZkhwBnHQnacDmmIHrvo4azHldC3HrqO6ZuS0pZ5N_6jKMFfdfI/s945/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img border="0" data-original-height="870" data-original-width="945" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWxuNLC_xvEK-WvhMRGqFsKl_Vt6BmI3y1wy96kfB3JfmlimmrhvD07pl1qP6Nnwt2SEX9-gdMgHGssaw6fWHmEblh1MNK4HZJcNgdGNc9-OTM_DV-PuDQeaVQC7ZI2g-jnpsbobpTvZkhwBnHQnacDmmIHrvo4azHldC3HrqO6ZuS0pZ5N_6jKMFfdfI/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" /></a></div>🔵 180 Χρόνια από την Ανακάλυψη του Ποσειδώνα
</h2>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWxuNLC_xvEK-WvhMRGqFsKl_Vt6BmI3y1wy96kfB3JfmlimmrhvD07pl1qP6Nnwt2SEX9-gdMgHGssaw6fWHmEblh1MNK4HZJcNgdGNc9-OTM_DV-PuDQeaVQC7ZI2g-jnpsbobpTvZkhwBnHQnacDmmIHrvo4azHldC3HrqO6ZuS0pZ5N_6jKMFfdfI/s945/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img alt="Ο Ποσειδώνας: γαλάζιος δίσκος με λευκά νέφη και σκοτεινές κηλίδες" border="0" data-original-height="870" data-original-width="945" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWxuNLC_xvEK-WvhMRGqFsKl_Vt6BmI3y1wy96kfB3JfmlimmrhvD07pl1qP6Nnwt2SEX9-gdMgHGssaw6fWHmEblh1MNK4HZJcNgdGNc9-OTM_DV-PuDQeaVQC7ZI2g-jnpsbobpTvZkhwBnHQnacDmmIHrvo4azHldC3HrqO6ZuS0pZ5N_6jKMFfdfI/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" /></a></div>
<h2 style="color: #245b9e; font-size: 24px; margin: 0px 0px 20px;">
🔵 180 Χρόνια από την Ανακάλυψη του Ποσειδώνα
</h2>
```
Evidence: The picture stood inside the h2 heading and had no alt text.

OLD:
```
συνέβη κάτι μοναδικό στην ιστορία της αστρονομίας: ένας νέος πλανήτης βρέθηκε στον ουρανό εκεί όπου ουσιαστικά είχαν υποδείξει ότι έπρεπε να βρίσκεται... <strong>τα μαθηματικά</strong>.
```
NEW:
```
συνέβη κάτι που δεν είχε ξαναγίνει στην ιστορία της αστρονομίας: ένας νέος πλανήτης βρέθηκε πολύ κοντά στη θέση που είχαν υποδείξει <strong>τα μαθηματικά</strong>.
```
Evidence: Wording; the discovery was «only 1 degree from its calculated position». https://www.nasa.gov/history/175-years-ago-astronomers-discover-neptune-the-eighth-planet/

OLD:
```
εντόπισε τον <strong>Ποσειδώνα</strong>.
```
NEW:
```
εντόπισε τον <strong>Ποσειδώνα</strong>, σε απόσταση μόλις μίας μοίρας περίπου από τη θέση που είχε υπολογίσει ο Le Verrier. Τον βοήθησε ο φοιτητής Heinrich d’Arrest, που συνέκρινε τα άστρα με τον χάρτη και είδε ότι ένα από αυτά έλειπε.
```
Evidence: NASA: «only 1 degree from its calculated position», https://www.nasa.gov/history/175-years-ago-astronomers-discover-neptune-the-eighth-planet/ ; «d'Arrest exclaimed: “That star is not on the map!”», «a student who was working at the observatory», https://en.wikipedia.org/w/index.php?title=Discovery_of_Neptune&action=raw

## 75 — algorithm
OLD:
```
Όπως χρησιμοποιείται στα μαθηματικά σημαίνει μια συστηματική διαδικασία για την επίλυση ενός προβλήματος. Η λέξη προέρχεται από το όνομα του Πέρση μαθηματικού <a href="https://en.wikipedia.org/wiki/Al-Khwarizmi">al-Khowarazmi</a>.&nbsp;
```
NEW:
```
Αλγόριθμος στα μαθηματικά είναι μια συστηματική διαδικασία για την επίλυση ενός προβλήματος: μια πεπερασμένη σειρά από σαφή βήματα. Παράδειγμα είναι ο αλγόριθμος του Ευκλείδη για τον μέγιστο κοινό διαιρέτη: \(48=2\cdot 18+12\), \(18=1\cdot 12+6\), \(12=2\cdot 6+0\), άρα ο ΜΚΔ των 48 και 18 είναι το 6.</div><div style="text-align: justify;">Η λέξη προέρχεται από το όνομα του Πέρση μαθηματικού <a href="https://en.wikipedia.org/wiki/Al-Khwarizmi">al-Khwarizmi</a> (περίπου 780–850). Τον 12ο αιώνα η αριθμητική του μεταφράστηκε στα λατινικά με τίτλο <em>Algoritmi de numero Indorum</em>. Για αιώνες η λέξη σήμαινε τους υπολογισμούς με τα ινδοαραβικά ψηφία.&nbsp;
```
Evidence: «The term originally meant “arithmetic” or “the Hindu-Arabic numerals.” In the twelfth century, the arithmetic of al-Khowarazmi was translated into Latin … and it bore the name Algoritmi de numero indorum», al-Khwarizmi «c. 780 – c. 850», https://mathshistory.st-andrews.ac.uk/Miller/mathword/a/ Finite sequence of steps: https://en.wikipedia.org/w/index.php?title=Algorithm&action=raw . Euclid steps computed: gcd(48,18)=6.

OLD:
```
Η πρώτη χρήση της λέξης που γνωρίζω ήταν από τον <a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz">Gottfried Wilhelm Leibniz</a> στα τέλη του 1600.&nbsp;
```
NEW:
```
Με τη σημερινή σημασία, δηλαδή ως συστηματική μέθοδο, τη χρησιμοποίησε ο <a href="https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz">Gottfried Wilhelm Leibniz</a> το 1684, για τους κανόνες του διαφορικού λογισμού.&nbsp;
```
Evidence: Not the first use of the word (Reisch 1503, Schöner 1534): «Algorithmus (in the sense of a systematic technique for solving a problem) was used by Gottfried Wilhelm Leibniz in 1684», https://mathshistory.st-andrews.ac.uk/Miller/mathword/a/

OLD:
```
Παρέμεινε ένας ελάχιστα γνωστός και ελάχιστα χρησιμοποιούμενος όρος στα δυτικά μαθηματικά μέχρι που τον εισήγαγε ο Ρώσος μαθηματικός <a href="https://en.wikipedia.org/wiki/Andrey_Markov_Jr.">Andrei Markov (1903-1979)</a>.&nbsp;
```
NEW:
```
Τον 20ό αιώνα η έννοια ορίστηκε αυστηρά. Ένα από τα μοντέλα, οι αλγόριθμοι Markov, οφείλεται στον Σοβιετικό μαθηματικό <a href="https://en.wikipedia.org/wiki/Andrey_Markov_Jr.">Andrey Markov τον νεότερο (1903–1979)</a>.&nbsp;
```
Evidence: The claim that Markov introduced the term in the West was not found in any source; «Markov algorithms are named after the Soviet mathematician Andrey Markov, Jr. … suitable as a general model of computation», https://en.wikipedia.org/w/index.php?title=Markov_algorithm&action=raw

OLD:
```
Ο όρος έγινε πολύ δημοφιλής στους τομείς των μαθηματικών που επικεντρώνονται στους υπολογιστές και τους υπολογισμούς.
```
NEW:
```
Με τους υπολογιστές ο όρος έγινε καθημερινός, αφού κάθε πρόγραμμα εκτελεί έναν ή περισσότερους αλγορίθμους.
```
Evidence: Wording; Wikipedia Algorithm: the definition «would include all computer programs».

OLD:
```
alt="Τι είναι ένας Αλγόριθμος ;"
```
NEW:
```
alt="Σιλουέτες ανθρώπων μπροστά σε δυαδικά ψηφία"
```
Evidence: Seen in the picture.

## 77 — Cicero cover
OLD:
```
alt="Εξώφυλλο του περιοδικού «Cicero» με τον Gottfried Wilhelm Leibniz"/></a></div>
```
NEW:
```
alt="Εξώφυλλο του περιοδικού Cicero με πολύχρωμο πορτρέτο του Leibniz"/></a></div>
<div style="text-align: justify;">Εξώφυλλο του γερμανικού περιοδικού πολιτικής και πολιτισμού <em>Cicero</em>, τεύχος Αυγούστου 2016. Ο τίτλος γράφει: «Der klügste Deutsche. Das Universum des Gottfried Wilhelm Leibniz», δηλαδή «Ο εξυπνότερος Γερμανός. Το σύμπαν του Gottfried Wilhelm Leibniz».</div>
<div style="text-align: justify;">Το 2016 συμπληρώθηκαν 300 χρόνια από τον θάνατο του Leibniz (1646–1716). Γύρω από το πορτρέτο διακρίνονται ένα ορθογώνιο τρίγωνο με πλευρές a, b, c, το σύμβολο της πρόσθεσης, ένας πλανήτης με δακτύλιο και ένας ήλιος. Ο Leibniz είναι ο ένας από τους δύο θεμελιωτές του απειροστικού λογισμού. Από αυτόν έχουμε τα σύμβολα \(dx\) και \(\int\).</div>
```
Evidence: Read from the picture (enlarged): «Cicero, Magazin für politische Kultur, Nº 08 August 2016», «Der klügste Deutsche / Das Universum des Gottfried Wilhelm Leibniz». 2016 − 1716 = 300. Symbols dx, ∫: Leibniz 1675/1684, https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/

## TITLE 52: Υπηρεσία «Λύση» του Πανεπιστημίου Κρήτης: Δωρεάν βοήθεια σε μαθηματικά προβλήματα
## TITLE 53: Αναλυτικό πρόγραμμα Μαθηματικών της Κύπρου (2011): Σκοποί ανά ενότητα
## TITLE 54: Ο Alex Bellos στον Guardian για τον διαγωνισμό Kangaroo και τη World Olympiads Bank
## TITLE 55: Τα μαθηματικά επιγράμματα της Παλατινής Ανθολογίας και ο Μητρόδωρος
## TITLE 56: Δέκα όμορφες εξισώσεις: Από το Πυθαγόρειο θεώρημα ως την ευθεία του Euler
## TITLE 58: Γιατί ο εγκέφαλος βρίσκει όμορφη μια εξίσωση: Η έρευνα του Zeki σε 15 μαθηματικούς
## TITLE 59: Θεωρία ελέγχου και Αλτσχάιμερ: Πότε πρέπει να δίνεται ένα φάρμακο;
## TITLE 60: Μοντέλο Kuramoto και εγκέφαλος: Πώς συγχρονίζονται απομακρυσμένες περιοχές
## TITLE 61: Χαρτογράφηση του εγκεφάλου: Γεωμετρία και σύμμορφες απεικονίσεις
## TITLE 62: Αριστερόχειρες και μαθηματικά: Τι έδειξε έρευνα σε 2.300 μαθητές
## TITLE 64: Αίσθηση του αριθμού στα βρέφη και επιδόσεις στα μαθηματικά: Έρευνα του 2013
## TITLE 65: Βοηθά η σοκολάτα στα μαθηματικά; Το πείραμα με τις φλαβονόλες του κακάο
## TITLE 66: Πανδημία και μαθηματικά: Πόση μάθηση έχασαν οι μαθητές σε 15 χώρες
## TITLE 67: Διδακτική των μαθηματικών στην Ελλάδα: Συνέντευξη της Μαριάννας Τζεκάκη (2016)
## TITLE 68: Descartes και Fermat: Η διαμάχη για τις εφαπτόμενες και τον νόμο της διάθλασης
## TITLE 69: Tycho Brahe: Πώς έχασε τη μύτη του σε μονομαχία για τα μαθηματικά το 1566
## TITLE 71: Hooke, Newton και Halley: Από τα γράμματα του 1679 στα Principia του 1687
## TITLE 72: Ρολόι του Νεύτωνα: Δώδεκα μαθηματικές παραστάσεις στη θέση των ωρών
## TITLE 73: Πώς ανακαλύφθηκε ο Ποσειδώνας με υπολογισμούς το 1846
## TITLE 75: Τι είναι αλγόριθμος και από πού προέρχεται η λέξη
## TITLE 77: Ο Leibniz στο εξώφυλλο του περιοδικού Cicero (Αύγουστος 2016)

## IMG 54: two composed pictures with drawn newspaper pages: the first has an invented headline («Alex Bellos writes about the World Olympiads Bank»), the second the masthead of the Guardian. Kept, with a caption that they are compositions. If the owner prefers, a screenshot of the real article is better.
## IMG 60: AI picture of invented scientists with a glowing glass head. Nothing false is written in it; kept.
## IMG 64: hosted at api.hub.jhu.edu, which answers 403 «Attention Required | Cloudflare» to scripts. It may work in a browser; please look at the live page and remove it if it is broken.
## IMG 68: AI banner after two real paintings. Dates and formulas are correct; the letters on the drawn books are garbled but tiny. Kept, new alt text.
## IMG 71: AI group portrait of Hooke, Newton, Halley. No authenticated portrait of Hooke exists. Removed by an edit.

## UNVERIFIED
- 54: the numbers quoted from the Guardian («περισσότεροι από 7 εκατομμύρια», «περίπου 120 χώρες», «σχεδόν 100.000 προβλήματα», problem of 2024, names). The two pages answer scripts with a bot check («Client Challenge»); WebSearch, WebFetch and the Guardian API gave nothing. Wikipedia (Mathematical Kangaroo) says «over 89 countries» and 6 million participants in 2014; first French contest 1991 agrees. The post attributes the numbers to Bellos, so they stay. The owner can compare them with the article in a browser.
- 53: the PDF behind Box is alive (name ektenes_programma_mathimatika.pdf) but could not be read by script; the order of headings was corrected from the content of the aims.
- 55: the text file on box.com answers 403 (Cloudflare challenge); not opened.

## NOTES
- 52: edits, title and DESC are used only if group B keeps ma8#52.
- 57, 70, 74, 76 are deleted (see DUP) and 63 is dead: no edits, title or DESC.
- 58: the source link is only the home page of kathimerini.gr; 62, 65, 60, 70 likewise. Left as credit.
- 59: formulas none; the article is a translation of the Harvard text, corrected against the original.

## DESC
- 52: Το Τμήμα Μαθηματικών του Πανεπιστημίου Κρήτης βοηθά δωρεάν επιχειρήσεις και υπηρεσίες που έχουν ένα μαθηματικό πρόβλημα στη δουλειά τους.
- 53: Οι ειδικοί σκοποί του αναλυτικού προγράμματος Μαθηματικών της Κύπρου του 2011, για αριθμούς, μέτρηση, γεωμετρία, άλγεβρα και στατιστική.
- 54: Το άρθρο του Alex Bellos της 9ης Νοεμβρίου 2026 για τον διαγωνισμό Kangaroo παραπέμπει στη World Olympiads Bank, που συνδέεται με το Eisatopon.
- 55: Τι είναι η Παλατινή Ανθολογία, ποιος ήταν ο Μητρόδωρος και τι προβλήματα έχουν τα μαθηματικά επιγράμματα του 14ου βιβλίου.
- 56: Δέκα εξισώσεις που ξεχώρισαν επιστήμονες για την ομορφιά τους, με μια σύντομη εξήγηση για την καθεμία.
- 58: Δεκαπέντε μαθηματικοί βαθμολόγησαν 60 τύπους σε μαγνητικό τομογράφο: οι όμορφοι ενεργοποιούν την ίδια περιοχή με την τέχνη.
- 59: Μοντέλο του Harvard συνδυάζει θεωρία βέλτιστου ελέγχου και χημική κινητική για το πότε να χορηγείται κάθε φάρμακο κατά της συσσώρευσης πρωτεϊνών.
- 60: Δύο μελέτες του 2013: πώς η συμμετρία ενός δικτύου συγχρονίζει μακρινές περιοχές του εγκεφάλου και πώς αναπτύσσεται το νευρικό σύστημα ενός σκουληκιού.
- 61: Πώς η πτυχωτή επιφάνεια του εγκεφάλου γίνεται επίπεδος χάρτης και γιατί χρησιμεύουν οι απεικονίσεις που διατηρούν τις γωνίες.
- 62: Έρευνα του 2017 σε σχολεία της Ιταλίας: η σχέση του χεριού που προτιμούμε με τα μαθηματικά εξαρτάται από την ηλικία, το φύλο και το είδος της άσκησης.
- 64: Βρέφη έξι μηνών που ξεχώριζαν ποσότητες είχαν λίγο καλύτερες επιδόσεις στα μαθηματικά τρία χρόνια αργότερα, σύμφωνα με έρευνα του 2013.
- 65: Τι έδειξε το πείραμα με τα ροφήματα κακάο και την αντίστροφη μέτρηση ανά τρία, και τι δεν έδειξε.
- 66: Μετα-ανάλυση 42 ερευνών από 15 χώρες: η απώλεια μάθησης ισοδυναμεί με το 35% μιας σχολικής χρονιάς και είναι μεγαλύτερη στα μαθηματικά.
- 67: Η καθηγήτρια Μαριάννα Τζεκάκη μιλά για τα προγράμματα σπουδών, τα σχολικά βιβλία και τη διδασκαλία των μαθηματικών στην Ελλάδα.
- 68: Πώς ξεκίνησε το 1637 η σύγκρουση των δύο μαθηματικών, τι ρόλο έπαιξε το Φύλλο του Descartes και πώς βγήκε η αρχή του ελάχιστου χρόνου.
- 69: Στις 29 Δεκεμβρίου 1566 ο Tycho Brahe μονομάχησε με τον εξάδελφό του, αφού είχαν μαλώσει για το ποιος ξέρει καλύτερα μαθηματικά.
- 71: Τι έγραψε ο Hooke στον Νεύτωνα το 1679, ποιο ήταν το λάθος του για την ταχύτητα των πλανητών και πώς ο Halley πλήρωσε την έκδοση των Principia.
- 72: Κάθε ώρα του ρολογιού είναι μια παράσταση: λογάριθμοι, ολοκλήρωμα, παραγοντικό, δυαδικό και δεκαεξαδικό σύστημα. Με τις απαντήσεις.
- 73: Οι αποκλίσεις στην τροχιά του Ουρανού οδήγησαν τον Le Verrier σε μια πρόβλεψη και τον Galle στον Ποσειδώνα, στις 23 Σεπτεμβρίου 1846.
- 75: Ο ορισμός του αλγορίθμου με παράδειγμα τον αλγόριθμο του Ευκλείδη, και η διαδρομή της λέξης από τον al-Khwarizmi ως τον Leibniz και τον Markov.
- 77: Το γερμανικό περιοδικό Cicero αφιέρωσε το εξώφυλλο του Αυγούστου 2016 στον Leibniz, 300 χρόνια μετά τον θάνατό του.
