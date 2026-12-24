# md15 report — group AB (posts 0–24)

## 1 — Σταθερό άθροισμα (τέσσερις κύκλοι)
Το κείμενο της εκφώνησης κόβεται στη μέση από την εικόνα («...μέσα σε κάθε [εικόνα] μία από τις δέκα περιοχές...»). Ενώνω την πρόταση πάνω από το σχήμα.
OLD:
```
τοποθετούνται μέσα σε κάθε&nbsp;</div>
```
NEW:
```
τοποθετούνται μέσα σε κάθε μία από τις δέκα περιοχές που σχηματίζονται έτσι ώστε το άθροισμα των αριθμών σε κάθε κύκλο να είναι το ίδιο. Ποια είναι η μεγαλύτερη δυνατή τιμή του εν λόγω αθροίσματος;</div>
```
OLD:
```
<div style="text-align: justify;">
μία από τις δέκα περιοχές που σχηματίζονται έτσι ώστε το άθροισμα των αριθμών σε κάθε κύκλο να είναι το ίδιο. Ποια είναι η μεγαλύτερη δυνατή τιμή του εν λόγω αθροίσματος;</div>
```
NEW:
```

```
Evidence: content.count()==1 for both OLDs (python). Problem solved (md15AB_p1b.py): circles fitted to the enlarged image 01_00.jpg (one central circle and three equal circles around it), region signatures sampled by pixel → exactly 10 regions (matches the statement); brute force over all 10! placements → maximum common sum = 28 (e.g. assignment (8,2,9,5,3,6,7,10,4,1)). The post gives no answer, so nothing to correct; answer 28 can be added if wanted.

## 4 — Ευκλείδης 2017 θέματα
Latin K in a Greek word.
OLD:
```
Kάντε κλικ
```
NEW:
```
Κάντε κλικ
```
Evidence: python scan for words mixing Latin and Greek letters → only «Kάντε» (post 4); content.count(OLD)==1.

## 5 — Εξεταστικά κέντρα Ευκλείδη 28-1-2017
The only external link (the same hms.gr PDF, used 3 times) is dead: http://www.hms.gr/sites/default/files/subsites/competitions/2016/2017_01_28_EYKL_EJETASTIKA.pdf → 404 (hms.gr home 200). Not found under hms.gr/wp-content/uploads/{2022/12,2023/01,2023/02,2023/03,2024/01}/2017_01_28_EYKL_EJETASTIKA.pdf (all 404); WebSearch («hms.gr εξεταστικά κέντρα Ευκλείδης 28 Ιανουαρίου 2017 pdf») found no copy. Unlink (remove the three anchors):
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2016/2017_01_28_EYKL_EJETASTIKA.pdf">ΟΛΑ ΤΑ ΕΞΕΤΑΣΤΙΚΑ ΚΕΝΤΡΑ ΤΟΥ ΔΙΑΓΩΝΙΣΜΟΥ</a>
```
NEW:
```

```
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2016/2017_01_28_EYKL_EJETASTIKA.pdf">"ΕΥΚΛΕΙΔΗΣ 28-1-2017"&nbsp;</a>
```
NEW:
```

```
OLD:
```
<a href="http://www.hms.gr/sites/default/files/subsites/competitions/2016/2017_01_28_EYKL_EJETASTIKA.pdf">ΕΚΤΟΣ ΑΤΤΙΚΗΣ (ΚΛΙΚ ΕΔΩ)</a>
```
NEW:
```

```
Evidence: curl → 404 for the PDF; each OLD content.count()==1. Note: the post is a past announcement (exam centres for 28-1-2017) with little lasting value; owner may also prefer to DRAFT it.

## DEADLINKS 5
- http://www.hms.gr/sites/default/files/subsites/competitions/2016/2017_01_28_EYKL_EJETASTIKA.pdf (404, no new location found) — handled by the OLD/NEW above.

## RELINK 20
https://drive.google.com/file/d/0ByjSMMmlaA0iZ0tvdUpSdnZjeU0/view -> https://hms.gr/wp-content/uploads/2023/02/THALIS-2016_17_solutions_final_5.pdf
Evidence: Drive /view → 404 «Page Not Found» (the only dead link of the post; the other Drive file and the mathematica.gr topic t=56390 «ΘΑΛΗΣ 2016» are 200). The new hms.gr PDF → 200, application/pdf, 544197 bytes; pdftotext: «ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ “Ο ΘΑΛΗΣ”», «12 Νοεμβρίου 2016», sections «Β΄ ΓΥΜΝΑΣΙΟΥ», «Γ΄ ΓΥΜΝΑΣΙΟΥ», «Α΄ ΛΥΚΕΙΟΥ», «Β΄ ΛΥΚΕΙΟΥ», «Γ΄ ΛΥΚΕΙΟΥ» — the official ΕΜΕ solutions of that contest. As OLD/NEW:
OLD:
```
<a href="https://drive.google.com/file/d/0ByjSMMmlaA0iZ0tvdUpSdnZjeU0/view">εδώ</a>
```
NEW:
```
<a href="https://hms.gr/wp-content/uploads/2023/02/THALIS-2016_17_solutions_final_5.pdf">εδώ</a>
```
(content.count(OLD)==1)

## Link checks done (all OK)
- Drive /view 200 with titles matching the posts: #3 «9oς Καραθεοδωρή 2017.pdf», #4 «ΘΕΜΑΡΤΑ EYKLEIDHS 2017_f.pdf» + solutions «Ευκλείδης 2017 - Λύσεις.pdf», #15 «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ I (2016).pdf», #16 «Θέματα Karatheodori 2016.pdf», #17 «ΘΑΛΗΣ ΓΙΑ ΤΗΝ Α΄ ΓΥΜΝΑΣΙΟΥ_6ος ΤΟΠΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ 2016-2017_ΘΕΜΑΤΑ.pdf», #18 «Eudimos2016-2017.pdf», #19 «Επιμενίδης 2016 - Θέματα και Λύσεις.pdf», #20 «THEMATA_THALI_12-11-2016F (1).pdf», #21 «ΘΕΜΑΤΑ-ΥΠΑΤΙΑΣ-2016-τελικά.pdf» + «απαντήσεις-τελικές-ΘΕΜΑΤΩΝ-ΥΠΑΤΙΑΣ-2016.pdf».
- #8: all 10 mathematica.gr links 200 with matching topic titles (Γ΄/Β΄/Α΄ Παγκύπριος Επιλογής IMO/BMO/JBMO 2017, Παγκύπριος Λυκείου/Γυμνασίου 2016, Επαρχιακός Λυκείου/Γυμνασίου 2016 (Κύπρος)).
- #0, #2: link «Πηγή» goes to the AoPS home page (fine).

## 0 — 2000 AMC 12 Problem 12
No change. Statement matches the official one; answer 112.
Evidence: python max of AMC+AM+MC+CA over A+M+C=12 → 112; WebSearch (poshenloh.com past-contests amc12/2000/problem/12, AoPS wiki): «Let A, M, and C be nonnegative integers such that A + M + C = 12. What is the maximum value of A M C + A M + M C + C A?», answer (E) 112. The image is only the AoPS logo (decorative).

## 2 — 2001 AMC 8 Problem 23
No change in text. Statement matches; answer 4.
Evidence: python: 6 points (vertices + midpoints of an equilateral triangle), distinct side triples of non-degenerate triangles → 4: (1,1,1), (2,2,2), (1,1,√3), (1,√3,2); WebSearch (AoPS wiki / poshenloh 2001 AMC 8 #23): answer (D) 4. The image is only the AoPS logo (the original figure is missing, but the text is self-sufficient).

## UNVERIFIED
- #7 (names of Pella winners of «Θαλής» 2016-17): WebSearch for «ΓΙΟΥΨΑΝΗΣ» ΘΑΛΗΣ 2016 Πέλλας and for the hms.gr 2016 results lists found nothing; the old hms.gr result pages (see #6) are 404 and the hms.gr/wp-content/uploads/2023/02/ copies (B_GYMNASIOY_2016_11_12.html/.pdf) are 404.

## DRAFT 7
Main content (list of names of minor students and their schools, winners in Ν. Πέλλας) cannot be checked against any surviving source (see UNVERIFIED); the post has no source link. It is also personal data of minors from 2016.

## DEAD 6
5 of 5 links dead: all hms.gr …/subsites/competitions/{B,G}_GYMNASIOY / {A,B,G}_LYKEIOY_2016_11_12.html → 404 (hms.gr home 200). Main content (the lists of names) gone. Per the owner's rule (≥2 dead), no search.

## DEAD 9
Kangaroo 2015: 14 of 14 links (7 files × VIEW/DOWNLOAD) to ikmc.kangaroo.org.pk, origin down (522). Per owner's rule, no search.

## DEAD 10
Kangaroo 2014: 14 of 14 links to ikmc.kangaroo.org.pk dead (522).

## DEAD 11
OMO: 20 of 20 links to internetolympiad.org/archive/… dead (404, per the brief). Per owner's rule, no search.

## DEAD 12
Kangaroo 2013: 14 of 14 links to ikmc.kangaroo.org.pk dead (522).

## DEAD 13
Κύπρος, Επαρχιακοί 2016-2017: 24 of 24 links to www.cms.org.cy/assets/files/2016-2017/eparxiakoi-2016/… return 403. This is not a bot block: the home page https://www.cms.org.cy/ returns 200 with the same user agent (and with the default curl UA the PDF is also 403), and the 403 response body is the site's general HTML page, not a PDF. The files are gone after the site redesign. 24 dead links → DEAD.

## DEAD 14
Kangaroo 2012: 14 of 14 links to ikmc.kangaroo.org.pk dead (522).

## DEAD 22
Kangaroo 2011: 12 of 12 links to ikmc.kangaroo.org.pk dead (522).

## DEAD 23
Kangaroo 2010: 12 of 12 links to ikmc.kangaroo.org.pk dead (522).

## DEAD 24
Kangaroo 2009: 12 of 12 links to ikmc.kangaroo.org.pk dead (522).

## DUP 0 a49:6327318017368532505
Same problem (2000 AMC 12 #12, A+M+C=12) as a49 post «A + M + C = 12» (https://www.eisatopon.gr/2016/01/a-m-c-12.html). In a49's current text (new-content.json) the expression to maximise is missing («Να βρεθεί η μέγιστη τιμή της παράστασης: &nbsp; ?»; the original had it as a latex.artofproblemsolving.com image). md15 #0 has the full expression. KEEP md15 #0, DELETE a49 6327318017368532505.
(Note: #20 Θαλής 2016 partly overlaps md8/1581709802863900542 and md13/8054841585402124075 (Θαλής Β΄ Λυκείου / Β΄ Γυμνασίου 2006–2017 collections), but those are per-grade multi-year archives, not duplicates. #8 partly overlaps mo8/7489623063256233490 (Cyprus selection tests 2005–2021); not a duplicate. No duplicate of #1, #2, #3–#5, #15–#21 found in other batches: grep of all Drive ids, mathematica topic ids and key phrases.)

## TITLE 1: 🏅 Σταθερό άθροισμα: Οι αριθμοί 1 έως 10 σε τέσσερις κύκλους
## TITLE 2: 🏅 Problem of the Week: 2001 AMC 8, Problem 23
(leading space removed; 🏅 as in #0)
## TITLE 3: Ε.Μ.Ε. Παράρτημα Ημαθίας: 9ος Μαθηματικός Διαγωνισμός «ΚΑΡΑΘΕΟΔΩΡΗ» 2017 - ΤΑ ΘΕΜΑΤΑ
(«Ε.Μ. Ε. παράρτημα» spacing/capital fixed; same format as #15–#19)
## TITLE 4: 77ος Μαθηματικός Διαγωνισμός «ΕΥΚΛΕΙΔΗΣ» 2017 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ
(trailing space removed; the post also links the solutions)
## TITLE 15: Ε.Μ.Ε. Παράρτημα Ν. Βοιωτίας: 6ος Μαθηματικός διαγωνισμός «ΕΥΑΓΓΕΛΟΣ ΣΤΑΜΑΤΗΣ Ι» 2016 - ΤΑ ΘΕΜΑΤΑ
(trailing space removed)
## TITLE 16: Ε.Μ.Ε. Παράρτημα Ροδόπης: 7ος Μαθηματικός διαγωνισμός «ΚΑΡΑΘΕΟΔΩΡΗ» 2016 - ΤΑ ΘΕΜΑΤΑ
(trailing space removed)
## TITLE 18: Ε.Μ.Ε. Παράρτημα Δωδεκανήσου: 7ος Μαθηματικός διαγωνισμός «ΕΥΔΗΜΟΣ» 2016 - ΤΑ ΘΕΜΑΤΑ
(trailing space removed)

## IMG 1
```
Σχήμα: τέσσερις ίσοι κύκλοι, ένας κεντρικός και τρεις γύρω του (αριστερά πάνω, δεξιά πάνω, κάτω), που τέμνονται μεταξύ τους και χωρίζουν το επίπεδο σε δέκα περιοχές. Σε κάθε περιοχή γράφεται ένας από τους αριθμούς \(1,2,\dots,10\), ώστε το άθροισμα των αριθμών μέσα σε κάθε κύκλο να είναι το ίδιο.
```
Answer: 28

(Other images in 0–24 checked: 00_00 and 02_00 = AoPS logo; 05_00, 06_00, 07_00 = ΕΜΕ logo; 08_00 = ΚΥ.Μ.Ε. logo; 11_00 = OMO logo — all decorative, no IMG. Kangaroo images 09–24 not needed: posts DEAD.)

## Other notes
- #21: the two Drive buttons have the same label «📄 Άνοιγμα του αρχείου σε νέα καρτέλα»; the first file is the problems, the second the answers (Drive titles above) — could be relabelled «Θέματα» / «Λύσεις».
- #0, #2: statements in English (as on AoPS); no defect.
- No AI artifacts, raw LaTeX or broken HTML found in 0–24.

## DESC
- 0: Πρόβλημα 12 του AMC 12 του 2000: μη αρνητικοί ακέραιοι A, M, C με άθροισμα 12 και η μέγιστη τιμή της παράστασης AMC+AM+MC+CA.
- 1: Οι αριθμοί 1 έως 10 μπαίνουν στις δέκα περιοχές τεσσάρων κύκλων ώστε κάθε κύκλος να έχει το ίδιο άθροισμα· ποιο είναι το μέγιστο;
- 2: Πρόβλημα 23 του AMC 8 του 2001: πόσα μη ίσα τρίγωνα σχηματίζονται από τις κορυφές και τα μέσα των πλευρών ισόπλευρου τριγώνου.
- 3: Τα θέματα του 9ου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2017 του παραρτήματος Ημαθίας της Ελληνικής Μαθηματικής Εταιρείας.
- 4: Τα θέματα και οι λύσεις του 77ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευκλείδης» που έγινε στις 28 Ιανουαρίου 2017.
- 5: Τα εξεταστικά κέντρα της Αττικής για τον διαγωνισμό «Ευκλείδης» της Ελληνικής Μαθηματικής Εταιρείας, Σάββατο 28 Ιανουαρίου 2017.
- 6: Σύνδεσμοι με τους καταλόγους επιτυχόντων του διαγωνισμού «Θαλής» 2016-2017 για κάθε τάξη, από τη Β΄ Γυμνασίου ως τη Γ΄ Λυκείου.
- 7: Οι μαθητές του νομού Πέλλας που πέτυχαν στον Πανελλήνιο Μαθηματικό Διαγωνισμό «Θαλής» 2016-2017, ανά τάξη και σχολείο.
- 8: Σύνδεσμοι με τα θέματα των διαγωνισμών της Κυπριακής Μαθηματικής Εταιρείας 2016-2017: επαρχιακοί, παγκύπριοι και επιλογής για IMO, BMO, JBMO.
- 9: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2015 για όλες τις τάξεις, μαζί με τις απαντήσεις.
- 10: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2014 για όλες τις τάξεις, μαζί με τις απαντήσεις.
- 11: Θέματα και λύσεις του διαδικτυακού διαγωνισμού Online Math Open (OMO) από το 2012 έως το φθινόπωρο του 2016.
- 12: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2013 για όλες τις τάξεις, μαζί με τις απαντήσεις.
- 13: Θέματα και λύσεις των επαρχιακών διαγωνισμών 2016 της Κυπριακής Μαθηματικής Εταιρείας, από την Ε΄ Δημοτικού ως τη Γ΄ Λυκείου.
- 14: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2012 για όλες τις τάξεις, μαζί με τις απαντήσεις.
- 15: Τα θέματα του 6ου Μαθηματικού Διαγωνισμού «Ευάγγελος Σταμάτης Ι» 2016 του παραρτήματος Βοιωτίας της Ελληνικής Μαθηματικής Εταιρείας.
- 16: Τα θέματα του 7ου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2016 του παραρτήματος Ροδόπης της Ελληνικής Μαθηματικής Εταιρείας.
- 17: Τα θέματα του 6ου τοπικού διαγωνισμού «Θαλής για την Α΄ Γυμνασίου» 2016 του παραρτήματος Μαγνησίας της Ελληνικής Μαθηματικής Εταιρείας.
- 18: Τα θέματα του 7ου Μαθηματικού Διαγωνισμού «Εύδημος» 2016 του παραρτήματος Δωδεκανήσου της Ελληνικής Μαθηματικής Εταιρείας.
- 19: Θέματα και λύσεις του 5ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» 2016 του παραρτήματος Ηρακλείου της Ελληνικής Μαθηματικής Εταιρείας.
- 20: Τα θέματα του 77ου Πανελλήνιου Διαγωνισμού «Θαλής» της 12ης Νοεμβρίου 2016, με λύσεις από το mathematica.gr και τις επίσημες της ΕΜΕ.
- 21: Θέματα και απαντήσεις του 9ου Μαθηματικού Διαγωνισμού «Υπατία» 2016 του παραρτήματος Ημαθίας της Ελληνικής Μαθηματικής Εταιρείας.
- 22: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2011 από την 3η ως τη 12η τάξη, μαζί με τις απαντήσεις.
- 23: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2010 από την 3η ως τη 12η τάξη, μαζί με τις απαντήσεις.
- 24: Τα θέματα του διεθνούς διαγωνισμού Καγκουρό 2009 από την 3η ως τη 12η τάξη, μαζί με τις απαντήσεις.
