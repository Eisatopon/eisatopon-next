# mo13 — group AB (indices 0–24)

What I checked and how. I read the 'content' field of all 25 JSONs. I checked every link with curl (UA "eisatopon-image-research/1.0"). For the box.net links I parsed the Box page for the shared file name, for the Drive links I read the page `<title>`, and for the YouTube videos I used oEmbed. I looked at all local images in mo13i/ (00–07, 10–12, 14, 16_00–06).
- #20: compared every row of the table with the official imo-official.org/results/team/country/HEL/ page (P1–P6, total, rank, medals), plus individual pages for 1986 and 2011 and team sizes for 1975–1983.
- #0–#5: checked the BMO host cities against Wikipedia raw "Balkan Mathematical Olympiad".
- #13: checked the Baltic Way years and cities against Wikipedia raw "Baltic Way (mathematical contest)".
- #21: checked the APMO site against Wikipedia raw "Asian Pacific Mathematics Olympiad", cms.math.ca and the Wayback API.
- #22–#24: checked the Google Books IDs against the books.google.com `<title>`.
- Duplicates: grepped titles and content across all batches/*.
- Python checks are in scratchpad files `mo13AB_*`, e.g. mo13AB_cmp20.py. Every OLD below was checked with content.count(OLD)==1.

## 20 — 1986: Π4/Π5 values swapped/wrong
OLD:
```
<td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">12</td><td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">19</td><td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">0</td><td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">63</td>
```
NEW:
```
<td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">18</td><td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">13</td><td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">0</td><td style="border:1px solid #ccd4d8;padding:5px;white-space:nowrap">63</td>
```
Evidence: imo-official.org/results/team/country/HEL/ row `1986|26|32.4%|63|25|7|0|18|13|0||| 2|`. Individual page 1986/HEL, P4 column = 2+7+6+3+0+0 = 18 and P5 = 5+4+0+3+1+0 = 13. All other years 1975–2010 match on P1–P6, total, rank and medals (script mo13AB_cmp20.py). The only exception is 1981, see UNVERIFIED.

## 18 — "TSE" should be "TST" (Team Selection Test), paragraph
OLD:
```
αρχεία TSE
```
NEW:
```
αρχεία TST (Team Selection Test, διαγωνισμός επιλογής της ομάδας για την IMO)
```
Evidence: the second-column links are VieTST85.pdf … VieTST09.pdf. The text of VieTST05.pdf starts "Vietnamese IMO Team Selection Test 2005".

## 18 — table header
OLD:
```
padding:7px">TSE</th>
```
NEW:
```
padding:7px">TST</th>
```
Evidence: same as above.

## 19 — dead link 2000, 3rd round (BulMO300)
OLD:
```
<a href="https://www.imomath.com/othercomp/Bul/BulMO300.pdf" target="_blank" rel="noopener noreferrer">PDF</a>
```
NEW:
```
—
```
Evidence: curl gives 404 (also 404 under the other directories the post uses: b348f, bsfkjdff, gt63jm, ds81f). The same 404 applies to the next seven entries. I found no replacement (WebSearch for "BulMO300/400/401" gave nothing). If the post is kept, apply the same OLD→"—" replacement to each of these exact anchors (each appears exactly once):
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO400.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO301.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO401.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO403.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO404.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO405.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`
- `<a href="https://www.imomath.com/othercomp/Bul/BulMO406.pdf" target="_blank" rel="noopener noreferrer">PDF</a>`

The other 88 PDF links of #19 return 200 application/pdf. I recommend deleting the post anyway (see DUP 19).

## 17 — empty 56.25% gap above each video (broken responsive wrapper), video 1
OLD:
```
<div style="position:relative;padding-top:56.25%;height:0"><div style="margin:18px auto;max-width:760px;"><iframe allowfullscreen="" loading="lazy" src="https://www.youtube.com/embed/BXLffu6xlUU" style="aspect-ratio:16/9;border:0;border-radius:10px;height:auto;width:100%;"></iframe></div></div>
```
NEW:
```
<div style="margin:18px auto;max-width:760px;"><iframe allowfullscreen="" loading="lazy" src="https://www.youtube.com/embed/BXLffu6xlUU" style="aspect-ratio:16/9;border:0;border-radius:10px;height:auto;width:100%;"></iframe></div>
```
Evidence: the outer div has height:0 with padding-top:56.25%, and the inner iframe is not absolutely positioned. So the padding shows as an empty block and the iframe overflows below it. Apply the same change for YnLggHey-bY, fRbtwCzCFvI and SuFcRYoeaz0: the identical OLD with that ID is unique, and the NEW drops the outer div. All 4 videos are alive. oEmbed gives "IMO 2011 Amsterdam (day 1…4)", channel IMO2011.

## 13 — wrong year range (list includes 1990 and 1991)
OLD:
```
Baltic way, από το 1992 έως το 2010.
```
NEW:
```
Baltic Way, από το 1990 έως το 2010.
```
Evidence: the post itself lists "Baltic Way '91 (Tartu)" and "Baltic Way '90 (Riga)", and the links bw90/bw91 are alive. Wikipedia raw: "The '''Baltic Way''' mathematical contest has been organized annually since 1990" and "|1990 || [[Riga]], [[Latvia]]". All 41 links return 200 PDF. The other host cities match Wikipedia (1996 "Päivölä, Finland" vs Wikipedia "Valkeakoski": Päivölä is in Valkeakoski, so I left it).

## 15 — Greek letters in "ΙΜΟ"
OLD:
```
(ΙΜΟ)
```
NEW:
```
(IMO)
```
Evidence: the characters are U+0399 U+039C U+039F (Greek). All 13 links are alive.

## 14 — Latin K in "Kάντε"
OLD:
```
Kάντε κλικ
```
NEW:
```
Κάντε κλικ
```
Evidence: regex for mixed Latin/Greek words. The Box link is alive (file "Engel_Ανισότητες.pdf").

## 8 — Greek letters in "ΙΜΟ"
OLD:
```
>ΙΜΟ - 1963<
```
NEW:
```
>IMO 1963<
```
Evidence: Greek Ι/Μ/Ο characters.

## 8 — split italic and wrong article
OLD:
```
&nbsp;τον <i>Wolfgang Enge</i>l, την Ανατολική Γερμανία
```
NEW:
```
τον <i>Wolfgang Engel</i>, Ανατολική Γερμανία
```
Evidence: text defect. Same pattern as #9 ("από τον Gheorghe D. Simionescu, Ρουμανία").

## 9 — Greek letters in "ΙΜΟ"
OLD:
```
>ΙΜΟ - 1961<
```
NEW:
```
>IMO 1961<
```
Evidence: Greek Ι/Μ/Ο characters.

## 10 — wrong description: the book is Dörrie's "100 Great Problems of Elementary Mathematics", not a contest collection
OLD:
```
<p>Συλλογή εκατό προβλημάτων για μαθηματική εξάσκηση.</p>
```
NEW:
```
<p>Το κλασικό βιβλίο «100 Great Problems of Elementary Mathematics: Their History and Solution» του Heinrich Dörrie (Dover): εκατό ιστορικά προβλήματα στοιχειωδών μαθηματικών με την ιστορία και τη λύση τους.</p>
```
Evidence: the Drive file title is "100 Great Problems of Elementary Mathematics (Dover) - Heinrich Dörrie.pdf". The cover image 10_00.jpg reads "100 Great Problems of Elementary Mathematics / Their history and solution / Heinrich Dörrie / Translated by David Antin".

## 10 — alt text
OLD:
```
alt="100 σπουδαία προβλήματα μαθηματικών διαγωνισμών"
```
NEW:
```
alt="100 σπουδαία προβλήματα στοιχειωδών μαθηματικών"
```
Evidence: as above.

## 11 — wrong description: Ph.D. qualifying exam problems, not olympiad problems
OLD:
```
<p>Συλλογή προβλημάτων μαθηματικών διαγωνισμών με τις λύσεις τους.</p>
```
NEW:
```
<p>Το βιβλίο «Problems and Solutions in Mathematics» (World Scientific, επιμ. Li Ta-Tsien): προβλήματα με λύσεις από τις εξετάσεις επάρκειας (Ph.D. qualifying exams) μεγάλων αμερικανικών πανεπιστημίων.</p>
```
Evidence: the Drive title is "Ji-Xiu Chen_ Jiang Guo-Ying_ … - Problems and Solutions in Mathematics.pdf". The cover 11_00.jpg reads "Major American Universities Ph.D. Qualifying Questions and Solutions … Problems and Solutions in Mathematics … Edited by Li Ta-Tsien … World Scientific".

## 11 — alt text
OLD:
```
alt="Προβλήματα και λύσεις Μαθηματικών Ολυμπιάδων"
```
NEW:
```
alt="Problems and Solutions in Mathematics (Ph.D. qualifying questions)"
```
Evidence: as above.

## 1 — ordinal split outside the bold/italic
OLD:
```
&nbsp;5<i><b>η Βαλκανική
```
NEW:
```
&nbsp;<i><b>5η Βαλκανική
```
Evidence: HTML/text defect (cosmetic).

## 2 — same
OLD:
```
&nbsp;4<i><b>η Βαλκανική
```
NEW:
```
&nbsp;<i><b>4η Βαλκανική
```
Evidence: HTML/text defect.

## 4 — same
OLD:
```
στην 2<i><b>η Βαλκανική
```
NEW:
```
στην <i><b>2η Βαλκανική
```
Evidence: HTML/text defect.

## TITLE 8: IMO 1963: οι χώρες και οι εισηγητές των έξι προβλημάτων
(The post contains no problem statements, only who proposed each problem and links. The current title "τα έξι προβλήματα" is misleading.)
## TITLE 9: IMO 1961: οι χώρες και οι εισηγητές των έξι προβλημάτων
## TITLE 10: 100 σπουδαία προβλήματα στοιχειωδών μαθηματικών: η ιστορία και η λύση τους
## TITLE 11: Problems and Solutions in Mathematics: θέματα διδακτορικών εξετάσεων επάρκειας
(Off-topic for the label «Μαθηματικές Ολυμπιάδες». The owner may want to relabel it.)
## TITLE 13: Baltic Way 1990–2010: θέματα και λύσεις μαθηματικού διαγωνισμού
## TITLE 14: Σημειώσεις για τις ανισότητες για την προετοιμασία σε Μαθηματικές Ολυμπιάδες
(Removes the author name "Arthur Engel".)

## DEAD 6
Main link https://docs.google.com/leaf?id=0B7alipr_wimnM2U0ZWUzZjgtOGNkYy00OGExLThiNjQtYjg1MzlkNjlmMjdh redirects to the Google sign-in page. https://drive.google.com/file/d/0B7alipr_wimnM2U0ZWUzZjgtOGNkYy00OGExLThiNjQtYjg1MzlkNjlmMjdh/view returns HTTP 401, and uc?export=download also goes to sign-in. The file is private or removed, and the post has no other content.

## DUP 8 mo7/2627344906261709981
KEEP mo7/2627344906261709981 ("International Mathematical Olympiad Problems and Solutions (1959 - 2022)"), DELETE #8. mo7 has the same proposer list for 1963 word for word ("Problem 1 proposed by Czechoslovakia … Problem 5 proposed by Wolfgang Engel, East Germany …") and covers every year. #8 holds only those 6 lines plus 6 AoPS links (403 to bots, and the capitalised "/Wiki/" path cannot be checked). Its title promises the problems, which it doesn't contain.

## DUP 9 mo7/2627344906261709981
KEEP mo7, DELETE #9. Same reason: mo7 has "1961 IMO (in Hungary) Problem 1 proposed by Hungary … Problem 6 proposed by Gheorghe D. Simionescu, Romania", identical to #9.

## DUP 13 mo3/4432537958219223977
KEEP mo3/4432537958219223977 ("Baltic Way … Problems with Solutions (1990 - 2023)"), DELETE #13. mo3 links to the same ut.ee files (checked: bw90…bw10 eng/sol all present), adds 2011–2024, and has no wrong year range. mo6/4545693679589731547 (a single AoPS link) is another, weaker duplicate of the same topic.

## DUP 15 mo3/4667463804676832321
KEEP mo3/4667463804676832321 ("Estonian Math Competitions … Problems 1992 - 2024"), DELETE #15. mo3 contains all of #15's files (prob0910, prob0001, prob9596, prob9394, prob9293 checked) and extends them to 2024. mo8/5713022096531802270 (a link to the ut.ee index) is also the same topic.

## DUP 18 mo4/7263504344023431740
KEEP mo4/7263504344023431740 ("VMO Problems and Solutions 1962 - 2024", Drive "VIETNAM_MO.pdf", alive), DELETE #18. mo4 is a superset that includes solutions. If the owner prefers per-year links, keep #18 instead with the TSE→TST fixes above: all 50 of its links are alive.

## DUP 19 mo5/2374231878935784230
KEEP mo5/2374231878935784230 ("ΒΙΒΛΙΟ: Bulgarian Mathematics Olympiad 1960-2008 (pdf)", Drive "BulgarianMO1960_2008.pdf", alive), DELETE #19. It covers the same 1960–2008 IMOMath material in one working file, while #19 has 8 dead links (2000, 2001, 2003–2006).

## DUP 21 mo3/1243086792976079589
KEEP mo3/1243086792976079589 ("APMO | Problems and Solutions (AoPS) 1989 - 2024 (pdf)", Drive "APMO_merged.pdf", alive), DELETE #21. #21 is a stub: it says the old embed no longer works and gives a single link. That link, https://www.apmo-official.org/problems, currently fails TLS for visitors ("SSL: no alternative certificate subject name matches target host name", the cert is *.web-hosting.com). Wayback has a 200 snapshot from 2026-10-02, so the site itself exists.

## DUP 12 a48/1937414709115240613
Same book (Nguyen Duy Tung, "567 Nice and Hard Inequalities"). #12 links to a Drive file "MathVn.Com-567-Nice-And-Hard-Inequalities-DuyTung.pdf" (alive); a48 links to an AoPS attachment (alive, 1.4 MB PDF). KEEP a48, DELETE #12: #12's cover image (12_00.jpg) is a stock picture with visible stock-agency watermarks, and the text adds nothing. (If the owner prefers the Greek-described post, keep #12 and replace its image.)

No duplicate for #3/#4: mo12#36 and #37 are the **JBMO** (Βαλκανική Ολυμπιάδα Νέων) 1999/1998, not BMO 1986/1985. No other BMO 1984–1989 posts were found.

## UNVERIFIED
- #0–#5 (BMO 1984–1989): the host cities match Wikipedia raw ("The 1st BMO was held in [[Athens]], Greece in 1984" … "The 6th BMO was held in [[Split, Croatia|Split]], Yugoslavia in 1989"). The Greek students' names and medals, the team leaders and the team places (e.g. "τέταρτη θέση" 1988, "τρίτη θέση" 1984–1987) appear only in images from the HMS booklet. Wikipedia lists only the Bulgarian team for those years. imo-register/UK reports don't cover the 1980s, and I found no official per-country BMO archive. The box.net PDFs (178/179/183/187/188/189.pdf) are alive.
- #8/#9: proposer attributions. The AoPS wiki is blocked (403 to curl and WebFetch). The only other source found is our own mo7 post (copied from AoPS). Kalva doesn't list proposers.
- #20, 1981: the post gives Π1–Π6 = 11, 4, 5, 14, 29, 41 (sum 104 = official total). The official site shows 0 in every per-problem cell for 1981, meaning the data is missing, so these values can't be verified.
- #20 "Σχετική θέση": the post's percentages differ from the current official "%" column by 0–5 points (e.g. 1975 12.50% vs 17.7%, 2010 62.50% vs 62.1%). They come from an older formula on the original archive. Consider replacing them with the official values or dropping the column.
- #20 "Αγόρια/Κορίτσια": the counts are partial (e.g. 2004: 2 boys, — girls out of 6). The current official site no longer shows gender, so they can't be checked. Team sizes were spot-checked (1975, 1976, 1979, 1981: 8; 1982: 4; 1983: 6) and are correct.
- #19 BulMO300/400/301/401/403–406: searched other IMOMath directories and the web, found no replacement.

## NOTE
- #0–#5: the main content (team, medals) is only in an image, the post text is just "ήταν:".
- #12: stock-photo image with watermarks (possible copyright issue).
- #10, #11: covers hot-linked from keoserey.files.wordpress.com (currently 200).
- #20: IMO logo hot-linked from imo-official.org (200).
- #6: image URL ends in "/" but loads (image/jpeg, 3 KB thumbnail).
- No mathematica.gr hot-links and no AI artifacts (contentReference/oaicite/chatgpt/nnn) in 0–24.
- #16: photos show the IMO 2011 gold medal ceremony with Georgios Vlachos on the screen list. Official 2011/HEL: Vlachos G (30 pts), Kalantzis, Lolas and Mousatov B, Kakaroumpas HM, which is consistent.

## DESC
- 0: Αποτελέσματα της ελληνικής ομάδας στην 6η Βαλκανική Μαθηματική Ολυμπιάδα του 1989 στο Σπλιτ, με σύνδεσμο για τα θέματα και τις λύσεις τους.
- 1: Αποτελέσματα της ελληνικής ομάδας στην 5η Βαλκανική Μαθηματική Ολυμπιάδα του 1988 στη Λευκωσία, με σύνδεσμο για τα θέματα και τις λύσεις.
- 2: Αποτελέσματα της ελληνικής ομάδας στην 4η Βαλκανική Μαθηματική Ολυμπιάδα του 1987 στην Αθήνα, με σύνδεσμο για τα θέματα και τις λύσεις.
- 3: Αποτελέσματα της ελληνικής ομάδας στην 3η Βαλκανική Μαθηματική Ολυμπιάδα του 1986 στο Βουκουρέστι, με σύνδεσμο για θέματα και λύσεις.
- 4: Αποτελέσματα της ελληνικής ομάδας στη 2η Βαλκανική Μαθηματική Ολυμπιάδα του 1985 στη Σόφια, με σύνδεσμο για τα θέματα και τις λύσεις.
- 5: Αποτελέσματα της ελληνικής ομάδας στην 1η Βαλκανική Μαθηματική Ολυμπιάδα του 1984 στην Αθήνα, με σύνδεσμο για τα θέματα και τις λύσεις.
- 6: Σύνδεσμος για το βιβλίο Mathematical Miniatures, μια συλλογή μικρών και κομψών μαθηματικών προβλημάτων και ιδεών.
- 7: Σύνδεσμος για το βιβλίο Challenging Problems in Algebra των Posamentier και Salkind, με απαιτητικά προβλήματα άλγεβρας.
- 8: Οι χώρες και οι εισηγητές των έξι προβλημάτων της Διεθνούς Μαθηματικής Ολυμπιάδας του 1963 στην Πολωνία, με συνδέσμους.
- 9: Οι χώρες και οι εισηγητές των έξι προβλημάτων της Διεθνούς Μαθηματικής Ολυμπιάδας του 1961 στην Ουγγαρία, με συνδέσμους.
- 10: Το κλασικό βιβλίο του Dörrie με 100 σπουδαία προβλήματα στοιχειωδών μαθηματικών, την ιστορία και τη λύση τους.
- 11: Το βιβλίο Problems and Solutions in Mathematics με λυμένα θέματα από εξετάσεις επάρκειας διδακτορικών σπουδών στις ΗΠΑ.
- 12: Σύνδεσμος για μια συλλογή 567 ανισοτήτων, κατάλληλη για εξάσκηση σε απαιτητικά προβλήματα μαθηματικών διαγωνισμών.
- 13: Θέματα και λύσεις του ομαδικού μαθηματικού διαγωνισμού Baltic Way από το 1990 έως το 2010, σε αρχεία PDF ανά έτος.
- 14: Σημειώσεις για τις ανισότητες, βασισμένες στην προετοιμασία της γερμανικής ομάδας για τη Διεθνή Μαθηματική Ολυμπιάδα του 1979.
- 15: Αρχεία με προβλήματα της Μαθηματικής Ολυμπιάδας της Εσθονίας και των διαγωνισμών επιλογής της εθνικής της ομάδας για την IMO.
- 16: Φωτογραφίες από την τελετή βράβευσης της Διεθνούς Μαθηματικής Ολυμπιάδας 2011, όπου βραβεύτηκαν και οι Έλληνες μαθητές.
- 17: Τέσσερα βίντεο με στιγμιότυπα από τη Διεθνή Μαθηματική Ολυμπιάδα του 2011 στο Άμστερνταμ και την ατμόσφαιρα του διαγωνισμού.
- 18: Θέματα της Μαθηματικής Ολυμπιάδας του Βιετνάμ από το 1980 έως το 2009 και των διαγωνισμών επιλογής της ομάδας, σε PDF ανά έτος.
- 19: Αρχείο θεμάτων της Βουλγαρικής Μαθηματικής Ολυμπιάδας από το 1960 έως το 2008, με PDF του τρίτου και του τέταρτου γύρου.
- 20: Πίνακας με τα αποτελέσματα της ελληνικής ομάδας στη Διεθνή Μαθηματική Ολυμπιάδα από το 1975 έως το 2010, ανά πρόβλημα και μετάλλια.
- 21: Σύνδεσμος για το επίσημο αρχείο θεμάτων της Ασιατικής και Ειρηνικής Μαθηματικής Ολυμπιάδας (APMO) για τα έτη 1989 έως 2009.
- 22: Το βιβλίο Complex Numbers from A to ...Z των Titu Andreescu και Dorin Andrica, σε ενσωματωμένη προεπισκόπηση Google Books.
- 23: Το βιβλίο USA and International Mathematical Olympiads 2003 των Andreescu και Feng (MAA), σε προεπισκόπηση Google Books.
- 24: Το βιβλίο Mathematical Olympiad Challenges των Titu Andreescu και Răzvan Gelca, σε ενσωματωμένη προεπισκόπηση Google Books.

## Counts
Fixes: 18 OLD/NEW blocks (plus 7 identical-pattern dead-link replacements in #19 and 3 identical-pattern wrapper fixes in #17). TITLE: 6. DEAD: 1 (#6). DUP: 8 (#8, #9, #12, #13, #15, #18, #19, #21). DRAFT: 0. UNVERIFIED: 5 items. NOTE: 6. DESC: 25.
