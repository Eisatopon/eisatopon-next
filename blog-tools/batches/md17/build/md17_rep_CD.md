## 25 — Οκταψήφιοι
OLD:
```
Από αυτούς του αριθμούς
```
NEW:
```
Από αυτούς τους αριθμούς
```
Evidence: typo

OLD:
```
γ)$Μ=
```
NEW:
```
γ) $Μ=
```
Evidence: missing space. Problem OK: python N=362880, M=40320, N/M=9 → answer γ

## 26 — N-γωνα
OLD:
```
(για κάποιο $θ&gt;0$ και είναι όλες μικρότερες από $180^0$;
```
NEW:
```
(για κάποιο $θ&gt;0$) και είναι όλες μικρότερες από $180^\circ$;
```
Evidence: unclosed parenthesis; degree sign. Problem OK: angle sum gives θ=360(N-2)/(N(N+1)); Nθ<180 → python: N in [3,4] → answer 2

OLD:
```
alt="$θ,2θ,3θ,...,Νθ$"
```
NEW:
```
alt="Μαθηματικός διαγωνισμός Καγκουρό Ελλάς"
```
Evidence: raw LaTeX in alt; image viewed (Kangaroo Hellas logo)

## 27 — Kyiv 2007
OLD:
```
β)$ 27(
```
NEW:
```
β) $ 27(
```
Evidence: missing space. Both inequalities OK: 400000 random (a,b,c) with abc≥1: min of LHS-27/8 = 7e-5 ≥0, min ratio in β = 1.00003 ≥1 (equality at a=b=c=1)

## 28 — Αρχιμήδης 2014
OLD:
```
ΜΕΛΑΣ  ΧΡΥΣΟΒΑΛΑΝΤΗΣ ΔΗΜΗΤ
```
NEW:
```
ΜΕΛΑΣ ΔΗΜΗΤΡΗΣ ΧΡΥΣΟΒΑΛΑΝΤΗΣ
```
Evidence: truncated name. Official ΕΜΕ bulletin https://hms.gr/wp-content/uploads/2023/02/ENHM_IAN_FEB_2014.pdf (p. 13): «ΜΕΛΑΣ ΔΗΜΗΤΡΗΣ ΧΡΥΣΟΒΑΛΑΝΤΗΣ ΣΧΟΛΗ ΜΩΡΑΪΤΗ Α ΓΥΜ Γ ΒΡΑΒΕΙΟ»

OLD:
```
ώρα 11 π.μ. στη Μεγάλη Αίθουσα Τελετών του Πανεπιστημίου Αθηνών.<br />
```
NEW:
```
ώρα 11 π.μ. στη Μεγάλη Αίθουσα Τελετών του Πανεπιστημίου Αθηνών. Πηγή: <a href="https://hms.gr/wp-content/uploads/2023/02/ENHM_IAN_FEB_2014.pdf">Ενημέρωση ΕΜΕ, Ιανουάριος - Φεβρουάριος 2014</a>.<br />
```
Evidence: adds the official source. Script compared all 57 rows with the bulletin (57 rows there too): names, class, prize agree, except the row above and ΤΣΑΤΑΛΜΠΑΣΙΔΗΣ (bulletin table: Α ΓΥΜ; the same bulletin lists him under Β΄ ΓΥΜΝΑΣΙΟΥ in the Ευκλείδης results, so the post's Β ΓΥΜ is kept). Date/ceremony confirmed: «Το Σάββατο 22 Φεβρουαρίου 2014 … 31η Εθνική Μαθηματική Ολυμπιάδα … Κυριακή 23 Φεβρουαρίου 2014». Not DRAFT: official source found

## 29 — 2007×2007
OLD:
```
σκακιέρας $2007x2007$
```
NEW:
```
σκακιέρας $2007\times2007$
```
Evidence: letter x used as a multiplication sign

OLD:
```
alt="$2007x2007$"
```
NEW:
```
alt="Ελληνική Μαθηματική Ολυμπιάδα Ο Αρχιμήδης 2007"
```
Evidence: raw LaTeX in alt

OLD:
```
24η Ελληνική Μαθηματική Ολυμπιάδα " Ο Αρχιμήδης" 2007
```
NEW:
```
24η Ελληνική Μαθηματική Ολυμπιάδα "Ο Αρχιμήδης" 2007
```
Evidence: stray space. Statement matches the AoPS collection «2007 Greece National Olympiad» (WebSearch extract: «A1 +A2 + · · ·+A2007 +B1 +B2 + · · ·+B2007 ≠ 0»). Proof: ΠA=ΠB, so the number of -1 among the 4014 products is even, but sum 0 needs 2007 (odd); brute force n=1,3 also never 0

## 31 — Δακτύλιος
OLD:
```
24η Ελληνική Μαθηματική Ολυμπιάδα " Ο Αρχιμήδης" 2007
```
NEW:
```
24η Ελληνική Μαθηματική Ολυμπιάδα "Ο Αρχιμήδης" 2007
```
Evidence: stray space. Problem OK: sin(π/n) ≥ r/(10r) → n ≤ π/arcsin(0.1)=31.36 → 31; √99=9.94987 is in the given range

## 33 — Αρχιμάγειρας
OLD:
```
alt="Ο αρχιμάγειρας κα οι δύο βοηθοί"
```
NEW:
```
alt="Ο αρχιμάγειρας και οι δύο βοηθοί"
```
Evidence: typo. Problem OK (BFS): 35 = 13+13+9; 17 = 4+13, where 4 = 13-9 left in the big hourglass

## 34 — SEEMOUS 2014
OLD:
```
συμμετάσχoυν στο
```
NEW:
```
συμμετάσχουν στο
```
Evidence: Latin o in Greek word

OLD:
```
Κοντογεώργης (EKPA)
```
NEW:
```
Κοντογεώργης (ΕΚΠΑ)
```
Evidence: Greek acronym in Latin letters

OLD:
```
Μπαρμπάτης (EKPA)
```
NEW:
```
Μπαρμπάτης (ΕΚΠΑ)
```
Evidence: Greek acronym in Latin letters

OLD:
```
Μπογιόκας (EKPA)
```
NEW:
```
Μπογιόκας (ΕΚΠΑ)
```
Evidence: Greek acronym in Latin letters

OLD:
```
Γιαννόπουλος (EKPA)
```
NEW:
```
Γιαννόπουλος (ΕΚΠΑ)
```
Evidence: Greek acronym in Latin letters

OLD:
```
Εσκενάζης (EKPA)
```
NEW:
```
Εσκενάζης (ΕΚΠΑ)
```
Evidence: Greek acronym in Latin letters

OLD:
```
Οικονόμου (EKPA)
```
NEW:
```
Οικονόμου (ΕΚΠΑ)
```
Evidence: Greek acronym in Latin letters

Note #34: no dead link now. http://www.hms.gr/ → 200 (3 tries), eclass MATH206 → 200 «Φοιτητικοί Μαθηματικοί Διαγωνισμ…», math.etti.tuiasi.ro/seemous → 200 «Seemous 2014». The dates 5-9 March 2014 in Romania are confirmed by the ΕΜΕ report (apologismos_2013_2015.pdf): «διεξήχθη στο Ιάσιο της Ρουμανίας στις 5-9 Μαρτίου 2014».

## 36 — h+m=s
OLD:
```
$h + m = s$?
```
NEW:
```
$h + m = s$;
```
Evidence: Greek question mark. Official: HMMT Nov 2013 General #3 https://hmmt-archive.s3.amazonaws.com/tournaments/2013/nov/gen/solutions.pdf «A 24-hour digital clock shows times h : m : s … How many times h : m : s satisfy h + m = s? Answer: 1164»; python also 1164

## 38 — Ουρανοξύστης
OLD:
```
23. 46, 69
```
NEW:
```
23, 46, 69
```
Evidence: full stop instead of comma. Problem OK: lcm(5,7,17,23)=13685>1000; floors served by 4 lifts: 595, 805

## 39 — Βιβλίο
OLD:
```
όσο λίγοι πως πρέπει να γίνει μιά σωστή
```
NEW:
```
όσο λίγοι πώς πρέπει να γίνει μια σωστή
```
Evidence: spelling (accents)

## 40 — Θαλής 2013
OLD:
```
Kάντε κλικ στην πάνω εικόνα.
```
NEW:
```
Κάντε κλικ στην πάνω εικόνα.
```
Evidence: Latin K

## RELINK 40
http://www.hms.gr/sites/default/files/subsites/competitions/2012/THALIS%202013_14Solutions_final1.pdf -> https://hms.gr/wp-content/uploads/2023/02/THALIS-2013_14Solutions_final1.pdf
Evidence: 200, application/pdf, 812625 bytes; first page: «74ος Πανελλήνιος Μαθητικός Διαγωνισμός … Ο ΘΑΛΗΣ … 19 Οκτωβρίου 2013 … Ενδεικτικές λύσεις».

## 41 — Ευχές Θαλής
OLD:
```
ο 74oς
```
NEW:
```
ο 74ος
```
Evidence: Latin o

OLD:
```
alt="To eisatopon
```
NEW:
```
alt="Το eisatopon
```
Evidence: Latin «To»

## 44 — Βράβευση
OLD:
```
στο Διαγωνισμό "Μαθηματικά και Παιχνίδι" του 2012 που
```
NEW:
```
στον Διαγωνισμό "Παιχνίδι και Μαθηματικά" του 2013 που
```
Evidence: https://hms.gr/wp-content/uploads/2023/02/Apologismos_2013.pdf: «διοργανώθηκε ο 7ος Διαγωνισμός στα Μαθηματικά με τίτλο «Παιχνίδι και Μαθηματικά», στις 5 Απριλίου 2013 … απονομής των βραβείων του 7ου Διαγωνισμού … στις 8 Ιουνίου 2013, στο Αμφιθέατρο του Τμήματος Μαθηματικών … για τα σχολεία της Β΄ Διεύθυνσης Πρωτοβάθμιας Εκπαίδευσης Αθήνας»

## 47 — Ριζικά
OLD:
```
IBM Research Challenge 2000
```
NEW:
```
IBM Research, Ponder This, September 2000
```
Evidence: https://research.ibm.com/haifa/ponderthis/challenges/September2000.html — page title «Ponder This Challenge - September 2000 - Simplify sqrt expression»; (WebSearch extract: the expression sqrt(3-sqrt5)+sqrt(4+sqrt7)+sqrt(6-sqrt35), to be simplified). Answer √14, python 3.7416573867739413 = √14

OLD:
```
alt="$Ρ=?$"
```
NEW:
```
alt="Τετραγωνική ρίζα"
```
Evidence: raw LaTeX in alt; image is a √x icon

## 49 — Κρουαζιέρες
OLD:
```
Τέσσερα κρουαζιερόπλοια, Α, Β, Γ, ∆, ξεκινούν την ίδια µέρα από το λιµάνι της Λεµεσού. Οι κρουαζιέρες του πλοίου Α είναι τριήµερες, του Β πενθήµερες, του Γ εξαήµερες και του ∆ δεκαήµερες.
```
NEW:
```
Τέσσερα κρουαζιερόπλοια, Α, Β, Γ, Δ, ξεκινούν την ίδια μέρα από το λιμάνι της Λεμεσού. Οι κρουαζιέρες του πλοίου Α είναι τριήμερες, του Β πενθήμερες, του Γ εξαήμερες και του Δ δεκαήμερες.
```
Evidence: micro sign µ (U+00B5) and increment ∆ (U+2206) used as Greek letters. Problem OK: lcm(3,5,6,10)=30 days; cruises 10, 6, 5, 3

OLD:
```
Να βρείτε σε πόσες µέρες τα τέσσερα πλοία θα ξανασυναντηθούν για πρώτη φορά στο λιµάνι της Λεµεσού και πόσες κρουαζιέρες θα έχει κάνει στο διάστηµα αυτό το καθένα τους.
```
NEW:
```
Να βρείτε σε πόσες μέρες τα τέσσερα πλοία θα ξανασυναντηθούν για πρώτη φορά στο λιμάνι της Λεμεσού και πόσες κρουαζιέρες θα έχει κάνει στο διάστημα αυτό το καθένα τους.
```
Evidence: micro sign µ (U+00B5) and increment ∆ (U+2206) used as Greek letters. Problem OK: lcm(3,5,6,10)=30 days; cruises 10, 6, 5, 3

## TITLE 25: 🏅 Διαγωνισμοί: Οκταψήφιοι αριθμοί με διαφορετικά ψηφία, πολλαπλάσια του 9
## TITLE 26: 🏅 Διαγωνισμοί: Πολύγωνα με γωνίες θ, 2θ, 3θ, ..., Νθ
## TITLE 29: 🏅 Διαγωνισμοί: Γινόμενα γραμμών και στηλών σε σκακιέρα 2007×2007
## TITLE 31: 🏅 Διαγωνισμοί: Μέγιστος αριθμός κύκλων σε κυκλικό δακτύλιο
## TITLE 33: Ο αρχιμάγειρας και οι δύο βοηθοί
## TITLE 36: 🏅 Διαγωνισμοί: Ψηφιακό ρολόι - Πόσες φορές την ημέρα ώρες και λεπτά δίνουν τα δευτερόλεπτα;
## TITLE 38: 🏅 Ουρανοξύστης με 1000 ορόφους και 5 ανελκυστήρες
## TITLE 39: Μαθηματικοί Διαγωνισμοί 2: Ασκήσεις – Συνοπτική θεωρία
## TITLE 41: Το eisatopon εύχεται σε όλους τους μαθητές καλή επιτυχία αύριο στον «Θαλή»!
## TITLE 44: 🏅 Ελληνική Μαθηματική Εταιρεία - Βράβευση μαθητών Δημοτικών σχολείων Β' Αθήνας (2013)
## TITLE 47: 🏅 Διαγωνισμοί: Απλοποίηση παράστασης με διπλά ριζικά
## TITLE 49: 🏅 Κρουαζιέρες: Πότε θα ξανασυναντηθούν τα τέσσερα πλοία στο λιμάνι της Λεμεσού;

## UNVERIFIED
- #25, #26 (Καγκουρό 2009): mathematics solved and consistent; the original papers for the higher levels were not found (WebSearch; arnos.gr/…/2009_1 … 2009_12.pdf: only levels 5-6 and 7-8, without these problems).
- #27: attribution «Kyiv Mathematical Festival 2007» not found (WebSearch). Inequality α is listed in arXiv 1412.5413 with a different credit (Cvetkovski 2012, problem 37). Mathematics OK.
- #31: official 2007 «Αρχιμήδης» paper not found (WebSearch twice, hms.gr media search «2007», AoPS collection 5187 → 403). Mathematics and the given hint are consistent.
- #32, #33, #38, #49: official Cyprus (ΚΥΜΕ) papers not checked against a source; one WebSearch for #32/#33 found nothing, none was made for #38/#49. All are mathematically consistent (#32: Μαρία 42, Σάββας 36, Ανδρέας 48, 36·48=12³).
- #39: publisher page not found (one WebSearch); the cover image confirms title, authors and publisher Σαββάλας.
- #43: the title dates «21 - 25 March 2013» not confirmed as such. The ΕΜΕ report gives opening 22, contest 23 and closing 24 March 2013. No change proposed.

Notes (no change proposed)
- #42: all 7 box.com files open as PDFs, exercises 1-100 … 601-700, so «700 ασκήσεις» is right; the Facebook link only opens a login page.
- #43, #44: YouTube videos are live (oembed answers for both). #43 has no text at all besides the video.
- #46: figure viewed: white 2/4, 1/3, 2/4 of the three stripes → 4/9 of the flag.
- #26: image is hotlinked from blogs.sch.gr, which answered intermittently (302/timeout/503, later a valid JPEG).
- #27, #47: old banner «www.eisatopon.blogspot.com» at the end.
- Duplicates: a keyword scan of the raw post JSONs in all batches found none for these posts.

## DESC
- 25: Πρόβλημα από το Καγκουρό 2009: πόσοι οκταψήφιοι με διαφορετικά, μη μηδενικά ψηφία είναι πολλαπλάσια του 9 σε σχέση με το σύνολό τους;
- 26: Πρόβλημα από το Καγκουρό 2009: για πόσες τιμές του Ν υπάρχει Ν-γωνο με γωνίες θ, 2θ, 3θ, ..., Νθ, όλες μικρότερες από 180°;
- 27: Δύο ανισότητες για θετικούς αριθμούς a, b, c με abc ≥ 1, από το Μαθηματικό Φεστιβάλ του Κιέβου 2007.
- 28: Οι μαθητές Γυμνασίου και Λυκείου που διακρίθηκαν στην 31η Εθνική Μαθηματική Ολυμπιάδα «Ο Αρχιμήδης», στις 22 Φεβρουαρίου 2014.
- 29: Σκακιέρα 2007×2007 με αριθμούς 1 ή -1: να αποδειχθεί ότι το άθροισμα των γινομένων γραμμών και στηλών δεν είναι μηδέν. Αρχιμήδης 2007.
- 31: Πόσοι το πολύ κύκλοι ακτίνας r χωρούν, χωρίς επικαλύψεις, σε κυκλικό δακτύλιο με ακτίνες R και R-2r, όταν R=11r; Αρχιμήδης 2007.
- 32: Βρείτε τις ηλικίες των τριών παιδιών του κυρίου Μάριου από τα κεράκια στις τούρτες και έναν τέλειο κύβο. Μαθηματική Σκυταλοδρομία 2014.
- 33: Με δύο κλεψύδρες, των 9 και των 13 λεπτών, πώς μετράμε ακριβώς 35 και 17 λεπτά; Πρόβλημα από τη Μαθηματική Σκυταλοδρομία 2014.
- 34: Πρόγραμμα μαθημάτων προετοιμασίας της ΕΜΕ για τη φοιτητική μαθηματική ολυμπιάδα SEEMOUS 2014, 5-9 Μαρτίου στη Ρουμανία.
- 36: Ένα ψηφιακό ρολόι δείχνει ώρες, λεπτά και δευτερόλεπτα: πόσες φορές την ημέρα ισχύει h + m = s; Πρόβλημα από τον HMMT 2013.
- 38: Ουρανοξύστης με 1000 ορόφους και 5 ανελκυστήρες: σε ποιους ορόφους φθάνουν οι 4 από αυτούς; Κυπριακός Επαρχιακός Διαγωνισμός 2013.
- 39: Παρουσίαση του βιβλίου «Μαθηματικοί Διαγωνισμοί 2» για μαθητές που προετοιμάζονται για διαγωνισμούς, με απόσπασμα από τον πρόλογο.
- 40: Τα θέματα και οι λύσεις του 74ου Πανελλήνιου Μαθητικού Διαγωνισμού στα Μαθηματικά «Ο Θαλής» 2013 - 2014.
- 41: Ευχές στους μαθητές για τον 74ο Πανελλήνιο Μαθητικό Διαγωνισμό «Ο Θαλής», που διεξάγεται το Σάββατο 19 Οκτωβρίου 2013.
- 42: Συλλογή 700 ασκήσεων σε επτά τεύχη για μαθητές Γυμνασίου που κάνουν τα πρώτα βήματά τους στους μαθηματικούς διαγωνισμούς.
- 43: Βίντεο με στιγμιότυπα από την 7η φοιτητική μαθηματική ολυμπιάδα SEEMOUS, που έγινε στην Αθήνα τον Μάρτιο του 2013.
- 44: Βίντεο από τη βράβευση μαθητών Δημοτικού της Β' Αθήνας στον διαγωνισμό «Παιχνίδι και Μαθηματικά» της ΕΜΕ, στις 8 Ιουνίου 2013.
- 46: Μία σημαία χωρίζεται σε τρεις ίσες λωρίδες και κάθε λωρίδα σε ίσα μέρη. Τι μέρος της σημαίας αποτελούν τα λευκά μέρη;
- 47: Να απλοποιηθεί ένα άθροισμα τριών διπλών ριζικών με √5, √7 και √35. Πρόβλημα από την IBM Research (2000).
- 49: Τέσσερα κρουαζιερόπλοια ξεκινούν μαζί από τη Λεμεσό, με κρουαζιέρες 3, 5, 6 και 10 ημερών. Σε πόσες μέρες θα ξανασυναντηθούν;
