# mo13 report, group CD (indices 25–49)

What I checked and how. The IMO posts #43–#49 (1993–1999) were compared field by field with imo-official.org: the edition pages /editions/<Y>/ (city, dates, countries, contestants, medal counts and cut-offs), the team results /results/team/year/<Y>/ (embedded JSON: top 10 and Greece, scores per problem, medals, leader and deputy) and the Greek individual results /results/team/year/<Y>/country/HEL/ (scores, totals, ranks, awards). Almost everything matches. All the errors found are listed below. To check «Η Ελληνική ομάδα δεν πήρε μέρος» in #49 I used the HEL year list on /results/individual/country/HEL/: it contains 1994–1999 but not 1993, so the statement is correct. For new entries I computed each country's first appearance from the team pages for 1959–1999 (mo13CD_new.py). #41 (triple golds) was checked against all individual results 1959–2010 (mo13CD_gold.py). #42 (Tao) was checked against Wikipedia raw «Terence_Tao». For #37 (BMO 2011 in Iași, 4–8 May) I used the leader's report imo-register.org.uk/2011-balkan-report.pdf: "May 4–8 2011, Iaşi, Romania". For #38 (JBMO 2011) I used jbmo2013.tubitak.gov.tr. For #33 I recomputed the sums in the ranking table (all correct), and the 52nd IMO comes from imo-official. For #39 the statements were checked with sympy (mo13CD_poly.py). Links: Google Books (books.google.com/books?id=…) for #25, #26, #29, #30, #31, #32 are alive. Scribd for #28 is alive ("Arthur Engel - Problem Solving Strategies"). Scribd for #27 (39062851, 39063036) returns 404. The YouTube videos for #40 ("Solving the 2006 IMO Problems: Day 1/2") and #42 are alive (oembed). #34, #35 and #36 contain no file or link at all. All OLD blocks were checked with content.count(OLD)==1 (mo13CD_fixes.py). The long OLD blocks in #45, #46, #47 and #49 are table cells; they are the shortest unique substrings.

## 33 — 51η → 52η ΔΜΟ
OLD:
```
51η Διεθνή Μαθηματική Ολυμπιάδα
```
NEW:
```
52η Διεθνή Μαθηματική Ολυμπιάδα
```
Evidence: imo-official.org/editions/2011/: "52nd IMO 2011" / "Amsterdam, Netherlands · July 12 - 24".

## 38 — Ημερομηνίες JBMO 2011
OLD:
```
19 με 23 Ιουνίου 2011
```
NEW:
```
19 με 24 Ιουνίου 2011
```
Evidence: jbmo2013.tubitak.gov.tr (ιστορικό JBMO): "The 15 th JBMO was held in Larnaca, Cyprus on 19–24 June 2011."

## 39 — Εισαγωγή: το πρόβλημα 3 είναι απόδειξη
OLD:
```
Σε κάθε πρόβλημα να βρεθούν όλα τα πολυώνυμα που ικανοποιούν τις δοσμένες συνθήκες.
```
NEW:
```
Στα προβλήματα 1, 2 και 4 ζητείται να βρεθούν όλα τα πολυώνυμα που ικανοποιούν τις δοσμένες συνθήκες, ενώ στο 3 ζητείται απόδειξη.
```
Evidence: Κείμενο της ίδιας ανάρτησης: το πρόβλημα 3 λέει «Να αποδειχθεί ότι $P(x)=Q(x)$». (Έλεγχος sympy mo13CD_poly.py: Πρ.2 για βαθμό ≤4 μόνο οι σταθερές 1±√3· Πρ.1 τα x, x²+1, (x²+1)²+1,… ικανοποιούν· IMO 2004/2: αx⁴+βx² ικανοποιεί → εκφωνήσεις συνεπείς.)

## 41 — Ορθογραφία ονόματος
OLD:
```
Stefan Hornet
```
NEW:
```
Ştefan Horneţ
```
Evidence: imo-official.org/results/individual/year/1997–1999: "Stefan Laurenţiu Horneţ ROU", χρυσά 1997, 1998, 1999.

## 41 — Λείπουν δύο τριπλοί χρυσοί (έως 2010)
OLD:
```
Πολωνία &nbsp; &nbsp; &nbsp;2006 2007 2008</u></span>
```
NEW:
```
Πολωνία &nbsp; &nbsp; &nbsp;2006 2007 2008</u></span><br /><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><u>&nbsp;&nbsp;Makoto Soejima &nbsp; &nbsp; &nbsp;Ιαπωνία &nbsp; &nbsp; &nbsp;2007 2008 2009</u></span><br /><span class="Apple-style-span" style="font-family: 'Trebuchet MS', sans-serif;"><u>&nbsp;&nbsp;Lisa Sauermann &nbsp; &nbsp; &nbsp;Γερμανία &nbsp; &nbsp; &nbsp;2008 2009 2010</u></span>
```
Evidence: Συγκέντρωση χρυσών από imo-official.org/results/individual/year/1959–2010 (mo13CD_gold.py): "('Makoto', 'Soejima') [(2007, 'JPN'), (2008, 'JPN'), (2009, 'JPN')]" και "('Lisa', 'Sauermann') [(2008, 'GER'), (2009, 'GER'), (2010, 'GER')]". Όλα τα άλλα 31 ονόματα/έτη της λίστας συμφωνούν.

## 42 — RSI δεν είναι πανεπιστήμιο
OLD:
```
Σε ηλικία 14 ετών φοίτησε στο Πανεπιστήμιο στο&nbsp;
```
NEW:
```
Σε ηλικία 14 ετών παρακολούθησε το θερινό πρόγραμμα&nbsp;
```
Evidence: Wikipedia raw "Terence Tao": "At age 14, he attended the [[Research Science Institute]]" (το RSI είναι θερινό πρόγραμμα για μαθητές).

## 45 — Βαθμολογίες Κοϊμά/Μπουρνή αντεστραμμένες (όνομα 1/2)
OLD:
```
Αναστάσιος Κοϊμάς <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
Θεοδώρα Μπουρνή <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: imo-official.org/results/team/year/1997/country/HEL/: Theodora Bourni scores [1, 0, 0, 4, 0, 0], Anastasios Koimas [0, 0, 1, 0, 4, 0]· στην ανάρτηση είναι ανάποδα (σύνολα 5 και θέσεις 364 ίδια, άρα αλλάζουν μόνο τα ονόματα στον πρώτο πίνακα).

## 45 — Βαθμολογίες Κοϊμά/Μπουρνή αντεστραμμένες (όνομα 2/2)
OLD:
```
Θεοδώρα Μπουρνή <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
Αναστάσιος Κοϊμάς <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: Όπως παραπάνω.

## 46 — Κενό σύνολο ομάδας
OLD:
```
pan></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65">   <div align="center" class="MsoNormal" style="text-align: center;"><br />
</div>
```
NEW:
```
pan></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65">   <div align="center" class="MsoNormal" style="text-align: center;">95</div>
```
Evidence: imo-official.org/results/team/year/1996/: HEL [14, 27, 13, 16, 20, 5] 95· άθροισμα ατομικών 22+18+18+13+12+12 = 95.

## 46 — Ελληνικό Α σε λατινική λέξη
OLD:
```
Αhmedabad
```
NEW:
```
Ahmedabad
```
Evidence: Έλεγχος χαρακτήρων: το πρώτο γράμμα είναι U+0391 (ελληνικό Άλφα).

## 47 — Σύνολο ομάδας 66 όχι 64
OLD:
```
<o:p>64&nbsp;</o:p>
```
NEW:
```
<o:p>66&nbsp;</o:p>
```
Evidence: imo-official.org/results/team/year/1995/: HEL [25, 0, 10, 16, 14, 1] 66· άθροισμα ατομικών 24+18+14+6+2+2 = 66.

## 47 — Κενό σύνολο Κουρούνη
OLD:
```
.5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65"><div align="center" class="MsoNormal" style="text-align: center;"><br />
</div>
```
NEW:
```
.5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">2</span></div>
```
Evidence: imo-official.org/results/team/year/1995/country/HEL/: Drosos Kourounis scores [2, 0, 0, 0, 0, 0], total 2.

## 48 — Θέση Sangvinatsos
OLD:
```
">298<o:p>
```
NEW:
```
">297<o:p>
```
Evidence: imo-official.org/results/team/year/1994/country/HEL/: Theodoros Sangvinatsos total 10, rank 297.

## 49 — 1993: Τσεχία, όχι Τσεχοσλοβακία (πίνακας μεταλλίων)
OLD:
```
Τσεχοσλοβακία<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6p
```
NEW:
```
Τσεχία<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6p
```
Evidence: imo-official.org/results/team/year/1993/: κωδικός CZE "Czech Republic", 10η θέση, 132 βαθμοί, 1-2-3 μετάλλια (η Τσεχοσλοβακία διαλύθηκε 1/1/1993· την ίδια χρονιά συμμετείχε χωριστά και η SVK, 12η, 126).

## 49 — 1993: Τσεχία (πίνακας βαθμολογίας)
OLD:
```
Τσεχοσλοβακία<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95
```
NEW:
```
Τσεχία<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95
```
Evidence: Όπως παραπάνω.

## 49 — Λείπει κόμμα
OLD:
```
Λετονία Λευκορωσία
```
NEW:
```
Λετονία , Λευκορωσία
```
Evidence: Τυπογραφικό.

## DEAD 27
Both Scribd embeds (documents 39062851, 39063036: «Lecture Notes on Mathematical Olympiad Courses, Junior Section Vol. 1/2») return 404: https://www.scribd.com/document/39062851 → "Page not found | Scribd", and the same for 39063036. There is no other content (author name and two volume titles only).

## DEAD 34
The post says «Στο παρακάτω αρχείο (doc)…» but contains no file, link or embed (an empty `<div style="text-align: center;"></div>`). Its main content is missing.

## DEAD 35
«Όλα τα προβλήματα… Πολύτιμο αρχείο» with no file, link or embed (empty div). Its main content is missing.

## DEAD 36
The article by Μπάμπης Στεργίου is announced but there is no file, link or embed in the content. Its main content is missing.

## DUP 32 mo3#41
#32 (Google Books preview of «The USSR Olympiad Problem Book», Shklarsky–Chentzov–Yaglom) vs mo3 8835390304256023489 «ΒΙΒΛΙΟ: The USSR Olympiad Problem Book (pdf)», which links the full book on archive.org (alive, 200). KEEP mo3#41, DELETE 32: it is the same book and #32 only has the preview, a long truncated title with the authors' names in it, and no text.

## DUP 30 mo5
#30 (Google Books preview of «Mathematical Olympiad Treasures», Andreescu–Enescu) vs mo5 8746020390200819392 «ΒΙΒΛΙΟ: Mathematical Olympiad Treasures (Second Edition)», which has a pdf on artofmaths.files.wordpress.com (alive, 206 application/pdf). KEEP mo5, DELETE 30: same book, and #30 is only a preview with no text. (It is the 1st edition, so the owner's call if he wants to keep both.)

## DUP 28 mo7
#28 (Scribd, Engel «Problem-Solving Strategies», alive) vs mo7 714048603348743601 «Arthur Engel - Problem-Solving Strategies (pdf)» (dead link per the brief). KEEP 28, DELETE mo7 (if not already deleted).

Checked and not duplicates: #26 (Reiman, IMO 1991–2004) is a different book from mo11 «International Mathematical Olympiads 1986-1999». #33 (IMO 2011 selection ranking) differs from #37 (BMO team). #37 and #38 are different teams (seniors and juniors), with different names and content. #43–#49 are unique per year: no other per-year results post was found in the other batches. mo12 «ΙΜΟ 1995: Φωτογραφίες» has photos, not results.

## UNVERIFIED
- #43–#48: «Πρόεδρος Συμβουλίου Αρχηγών» (Viorel Barbu, Jen-Chung Chuan, L. Caffarelli, A. M. Vaidya, P. Stewart, Kar-Ping Shum, A. Askar). The imo-official.org edition pages (/editions/<Y>/) and team pages do not list the jury chair, and I found no other official source. Left as is.
- #49: the list of «Νέες συμμετοχές χωρών» 1993. On imo-official, Armenia, Azerbaijan, Belarus, Estonia, Kazakhstan, Latvia, Lithuania and Ukraine already appear in 1992, but unofficially (rank None, incomplete teams). Their first official participation is 1993, so the post's list is defensible. Missing from the post, though listed by imo-official as first appearances in 1993: Czech Republic (CZE), Slovakia (SVK) and «Turkish Republic of Northern Cyprus» (NCY). I am not proposing a change; the owner decides whether to add «Τσεχία, Σλοβακία».
- #33, #37, #38: the student names, schools and partial scores of the Greek selection come from ΕΜΕ tables and could not be verified (no hms.gr source was found). The sums in #33 are correct. For the record, imo-official 2011 HEL: Vlachos 30 (gold), Kalantzis 18, Lolas 16, Mousatov 16 (bronze), Kakaroumpas 13 (HM), Athanasiou 6. So Τσαμπασίδης (5th in the ranking) did not go and Αθανασίου (7th) took his place, which the post itself allows for. #33 writes «Τσαμπασίδης Ζαχαρίας» and #37 writes «ΤΣΑΜΠΑΣΙΔΗΣ ΧΑΡΗΣ» (Χάρης is a hypocoristic of Ζαχαρίας, so not necessarily an error).

## NOTE
- #48: «Θεόδωρος Sangvinatsos»: the surname is in Latin letters. imo-official has "Theodoros Sangvinatsos". I found no Greek spelling in a source, so it is left as is. In the text dump «ΙωάννηςΜαυροειδής» looks run together, but in the HTML they are separate spans (no change).
- #46: «Α. M. Vaidya»: the first initial is a Greek Α (U+0391). It is minor and spread across spans, so no OLD was proposed.
- #45 1997 / #46 1996: the tables of scores per problem do not have a Greece row (not an error).
- #43–#49: the only image in each is a decorative IMO logo hosted on blogger.googleusercontent.com (fine). There are no mathematica.gr hot-links.
- The rank(%) values on imo-official differ slightly from those in the posts (for example 86.4% vs 86.56): the formula is different, not an error.
- #42: «βραβείο Fields (βραβείο Νόμπελ στα Μαθηματικά)» is a colloquial comparison; I left it.

## TITLE 27: 📚 Lecture Notes on Mathematical Olympiad Courses: For Junior Section (Vol. 1 & 2)
## TITLE 28: 📚 Problem-Solving Strategies (Arthur Engel's book)
## TITLE 32: 📚 The USSR Olympiad Problem Book: Selected Problems and Theorems of Elementary Mathematics
## TITLE 33: 🏅 Διαγωνισμοί: Η Εθνική μας ομάδα Μαθηματικών για την IMO 2011
## TITLE 40: 🏅 IMO 2006 - Οι λύσεις των προβλημάτων
## TITLE 41: 🏅 Διαγωνισμοί: 3 Χρυσά μετάλλια σε IMO
## TITLE 43: 🏅 Διαγωνισμοί: 40η IMO 1999
## TITLE 44: 🏅 Διαγωνισμοί: 39η IMO 1998
## TITLE 45: 🏅 Διαγωνισμοί: 38η IMO 1997
## TITLE 46: 🏅 Διαγωνισμοί: 37η IMO 1996
## TITLE 47: 🏅 Διαγωνισμοί: 36η IMO 1995
## TITLE 48: 🏅 Διαγωνισμοί: 35η IMO 1994
## TITLE 49: 🏅 Διαγωνισμοί: 34η IMO 1993
(#27: the old title is truncated at «Vol» and contains the author's name. #28: «by Arthur Engel» is the author's name; if names must go entirely, use «📚 Problem-Solving Strategies». #32: truncated at «D». #33: Latin H. #40, #41, #43–#49: «ΙΜΟ» is written in Greek letters. #42 is about Terence Tao: kept.)

## IMG2TEX
(none: there are no problems inside images in 25–49)

## DESC
- 25: Προεπισκόπηση του βιβλίου ARML-NYSML Contests 1989-1994 των Lawrence Zimmerman και Gilbert Kessler με τα θέματα των αμερικανικών διαγωνισμών.
- 26: Προεπισκόπηση του βιβλίου του István Reiman με τα προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων από το 1991 έως το 2004.
- 27: Οι σημειώσεις Lecture Notes on Mathematical Olympiad Courses για το Junior Section, σε δύο τόμους, για προετοιμασία σε μαθηματικούς διαγωνισμούς.
- 28: Το κλασικό βιβλίο Problem-Solving Strategies, ένα βιβλίο που πρέπει να έχουν όλα τα παιδιά που ασχολούνται με μαθηματικούς διαγωνισμούς.
- 29: Προεπισκόπηση του βιβλίου Combinatorics: A Problem Oriented Approach του Daniel A. Marcus, με προβλήματα συνδυαστικής για εξάσκηση.
- 30: Προεπισκόπηση του βιβλίου Mathematical Olympiad Treasures των Titu Andreescu και Bogdan Enescu για μαθηματικές ολυμπιάδες.
- 31: Προεπισκόπηση του βιβλίου 102 Combinatorial Problems των Titu Andreescu και Zuming Feng από την προετοιμασία της ομάδας των ΗΠΑ για την IMO.
- 32: Προεπισκόπηση του βιβλίου The USSR Olympiad Problem Book των Shklarsky, Chentzov και Yaglom με επιλεγμένα προβλήματα στοιχειωδών μαθηματικών.
- 33: Η τελική κατάταξη της ΕΜΕ για την επιλογή της ελληνικής ομάδας στη Διεθνή Μαθηματική Ολυμπιάδα 2011, με τις βαθμολογίες των μαθητών.
- 34: Αρχείο με τα shortlisted προβλήματα των Διεθνών Μαθηματικών Ολυμπιάδων 1970–2005, με τη χώρα που πρότεινε κάθε πρόβλημα.
- 35: Αρχείο με όλα τα προβλήματα της Βρετανικής Μαθηματικής Ολυμπιάδας (1η και 2η φάση) από το 1993 έως το 2011, για εξάσκηση.
- 36: Άρθρο του Μπάμπη Στεργίου για τις ανισότητες, γραμμένο για μαθητές Γυμνασίου, που κρίθηκε πολύ δύσκολο για τον «Ευκλείδη».
- 37: Η εθνική ομάδα των μεγάλων για τη Βαλκανική Μαθηματική Ολυμπιάδα 2011 στο Ιάσιο της Ρουμανίας, με τους αναπληρωματικούς.
- 38: Η εθνική ομάδα των μικρών για τη Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2011 στη Λάρνακα της Κύπρου, με την αναπληρωματική ομάδα.
- 39: Τέσσερα ολυμπιακά προβλήματα με πολυωνυμικές συναρτησιακές εξισώσεις, ανάμεσά τους το δεύτερο πρόβλημα της IMO 2004.
- 40: Δύο βίντεο με τις λύσεις των προβλημάτων της Διεθνούς Μαθηματικής Ολυμπιάδας 2006, ένα για κάθε ημέρα του διαγωνισμού.
- 41: Λίστα με τους μαθητές που έχουν κερδίσει τουλάχιστον τρία χρυσά μετάλλια σε Διεθνή Μαθηματική Ολυμπιάδα, με τη χώρα και τα έτη.
- 42: Η πορεία του Terence Tao από τα μετάλλια της IMO σε ηλικία 10–13 ετών μέχρι το διδακτορικό στο Princeton και το βραβείο Fields.
- 43: Τα αποτελέσματα της 40ής Διεθνούς Μαθηματικής Ολυμπιάδας 1999 στη Ρουμανία, με τις βαθμολογίες και τα μετάλλια της ελληνικής ομάδας.
- 44: Τα αποτελέσματα της 39ης Διεθνούς Μαθηματικής Ολυμπιάδας 1998 στην Ταϊπέι, με τις βαθμολογίες και τα μετάλλια της ελληνικής ομάδας.
- 45: Τα αποτελέσματα της 38ης Διεθνούς Μαθηματικής Ολυμπιάδας 1997 στην Αργεντινή, με τις βαθμολογίες και τις διακρίσεις της ελληνικής ομάδας.
- 46: Τα αποτελέσματα της 37ης Διεθνούς Μαθηματικής Ολυμπιάδας 1996 στη Βομβάη, με τις βαθμολογίες και τα μετάλλια της ελληνικής ομάδας.
- 47: Τα αποτελέσματα της 36ης Διεθνούς Μαθηματικής Ολυμπιάδας 1995 στο Τορόντο, με τις βαθμολογίες και τις διακρίσεις της ελληνικής ομάδας.
- 48: Τα αποτελέσματα της 35ης Διεθνούς Μαθηματικής Ολυμπιάδας 1994 στο Χονγκ Κονγκ, με τις βαθμολογίες της ελληνικής ομάδας.
- 49: Τα αποτελέσματα της 34ης Διεθνούς Μαθηματικής Ολυμπιάδας 1993 στην Κωνσταντινούπολη, με τις κορυφαίες χώρες και τις βαθμολογίες τους.
