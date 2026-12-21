# mo12 — group CD (indices 25–49) fact-check report

What I verified and how. All 25 posts were read from the raw JSON `content` (ids.txt lines 26–50) and all 22 images in mo12i/ were viewed.
- **Problems.** #27 (Belarus 2004): I brute-forced the equation with numpy cubic roots over |y| ≤ 10^5, script `mo12CD_27.py`. The statement is consistent and the solutions are (0,0), (24,12), (27,9). The post gives no answer. #28: I checked numerically (min ratio → 1, approached only at the boundary x=0, z=y/2) and confirmed the statement verbatim against the official UKMT paper bmos.ukmt.org.uk/home/bmo2-2010.pdf. #29: checked with sympy (x+y = 2) and against the Irish Maths Olympiad Compendium (maths.ucd.ie/~dukes). It is **Paper 1, Problem 1**, not Problem 6.
- **Results posts #36–#49.** I checked them against three sources:
  - Wikipedia raw `Balkan_Mathematical_Olympiad` (hosts of the 7th–18th BMO, and Greece's 1990 medals).
  - The jbmo2021.ance.gov.md host list (JBMO 1998 Athens, 1999 Plovdiv).
  - The official HMS PDFs hms.gr/wp-content/uploads/2025/07/Greece_medal_BMO.pdf and Greece_medal_BMO_junior.pdf (per-year Greek medallists, leaders and deputies).

  Every host city, medallist and medal count in the images matches HMS, apart from two small spelling differences listed under IMG. HMS also confirms that Greece did not take part in the 16th BMO (Ohrid 1999; its row is all dashes), so #40 is correct. The team placings ("Η ομάδα πήρε την Χ θέση") are not in any source I could reach (see UNVERIFIED).
- **Links.**
  - All 15 box.net links (#30, #34, #36–#49) redirect to app.box.com and are **alive**. Each shows the expected file name: "Mathematics Olympiad 1998-1999.djvu", "Gilbert Kessler, Lawrence Zimmerman - Nysml-Arml Contests, 1983-1988.pdf", and 190.pdf–205.pdf in year order.
  - Drive files for #31 and #32 are alive ("Andreescu - Contests Around the World 1999-2000.pdf" and "…2000-2001.pdf").
  - Drive files for #25 and #26 return 401 "You must sign in to access this content". These are old 0B… ids, so the files are not public any more.
  - The keoserey wordpress images redirect and load.
  - #35: see UNVERIFIED.
- **Text scans.** I scanned for Latin/Greek letter mix-ups, AI artifacts and title rules. The only "nnn" hit (#46) is inside a blogger image URL, so it is a false positive.

## 25 — missing space after comma
OLD:
```
</a>,για να διαβάσετε
```
NEW:
```
</a>, για να διαβάσετε
```
Evidence: Typo (no space after the comma), visible in the text dump: "Κάντε κλικ εδώ,για να διαβάσετε το βιβλίο."

## 29 — wrong problem number, Greek «Τ» in Latin word (alt text)
OLD:
```
alt="▪ Τhe Irish Mathematical Olympiad 1993 - Problem 6"
```
NEW:
```
alt="▪ The Irish Mathematical Olympiad 1993 - Problem 1"
```
Evidence:
- The script check found the word 'Τhe' with Greek capital Tau (U+03A4).
- Irish_Maths_Olympiad_Compendium.pdf (maths.ucd.ie/~dukes), lines 556–563: "6th Irish Mathematical Olympiad / 8 May 1993, Paper 1 / 1. The real numbers α, β satisfy the equations α3 − 3α2 + 5α − 17 = 0, β 3 − 3β 2 + 5β + 11 = 0. Find α + β."
- sympy: real roots 3.13488…, −1.13488…, so x+y = 2.000.

## 33 — the video is missing: embed the official trailer
The post says «Δείτε ένα μικρό μέρος από ένα ντοκιμαντέρ…» but contains no video, only an empty styled span. The documentary is *Hard Problems: The Road to the World's Toughest Math Contest*.

OLD:
```
<span class="Apple-style-span" style="background-color: #14285f; color: white; font-family: optima; font-size: 16px;"></span>
```
NEW:
```
<iframe width="560" height="315" style="max-width:100%;" src="https://www.youtube.com/embed/Kxi_uzPLqV0" title="Hard Problems Trailer" frameborder="0" allowfullscreen></iframe>
```
OLD:
```
Δείτε ένα μικρό μέρος από ένα ντοκιμαντέρ για τους
```
NEW:
```
Δείτε το τρέιλερ του ντοκιμαντέρ <i>Hard Problems: The Road to the World's Toughest Math Contest</i> (Mathematical Association of America, σκηνοθεσία George Paul Csicsery) για τους
```
Evidence:
- zalafilms.com/hardproblems/hardproblems.html: "The Mathematical Association of America presents HARD PROBLEMS The Road to the World's Toughest Math Contest … A film by George Paul Csicsery … Hard Problems is a feature documentary about the extraordinarily gifted students who represented the United States in 2006 at the world's toughest math competition—the International Mathematical Olympiad (IMO)."
- zalafilms.com/hardproblems/trailer.html embeds `src="https://www.youtube.com/embed/Kxi_uzPLqV0"`.
- YouTube oEmbed for that id: {"title":"Hard Problems Trailer - Updated","author_name":"Zala Films"}.

## 33 — «ΙΜΟ» written with Greek letters
OLD:
```
Διεθνή Μαθηματική Ολυμπιάδα (ΙΜΟ).</span>
```
NEW:
```
Διεθνή Μαθηματική Ολυμπιάδα (IMO).</span>
```
Evidence: Script check: the characters are U+0399 U+039C U+039F (Greek Ι, Μ, Ο). The acronym is the Latin "IMO", as the official film page quoted above writes it.

## TITLE 29: 🏅 Ιρλανδική Μαθηματική Ολυμπιάδα 1993: Πρόβλημα 1
(Source: the compendium quoted above, "8 May 1993, Paper 1 … 1.")

## TITLE 33: Hard Problems: Ντοκιμαντέρ για την ομάδα των ΗΠΑ στη Διεθνή Μαθηματική Ολυμπιάδα 2006
This is optional; the current title is not wrong, just vague.

No other title problems in 25–49: no trailing spaces, none over 100 chars, no leading single Latin letter. The author names are only in the box file name for #34, not in the title.

## DEAD / inaccessible links
- **#25** https://docs.google.com/viewer?…srcid=0Byhhmk4XvE-jZTBmMzFiMTQtMWUzZi00M2I1LWJiZDQtZDMwYzJiOWE5OWVk: `drive.google.com/file/d/<id>/view` returns 401, "You must sign in to access this content". The file is not publicly accessible. "Problem Primer for the Olympiad" is a commercial Prism book, so there is no legitimate free replacement. Recommendation: remove the link or turn the post into a short book note.
- **#26** https://docs.google.com/viewer?…srcid=0Byhhmk4XvE-jN2E2YjllM2EtZDFmNC00NjVmLWE5NDgtMGJhN2E3YjEyMzE4: same 401. I searched for an official copy of "Gazeta Matematica – A Bridge Over Three Centuries" (WebSearch; the ssmr.ro and rms.unibuc.ro Gazeta archives turned up) and found none.
- The box.net links (#30, #34, #36–#49) and Drive links (#31, #32) are alive; no change needed.

## NOTE
- #35 (SAMO) has no `<article>` wrapper and no Greek text at all: it is a raw English table copied from samf.ac.za.
- No mathematica.gr hot-linked images appear in posts 25–49.
- #27, #28 and #29 all use the same generic "numbers" stock image (blogger …AVvXsEjVs77S…/Untitled.png). That is harmless.

## UNVERIFIED
- **#35 SAMO links (163 links to http://www.samf.ac.za/examquestions/*.pdf).**
  - curl (honest UA) gets 403 with a Cloudflare "Just a moment…" page on every URL, the homepage included. This is a bot challenge, so it cannot tell me whether the files exist.
  - WebFetch also got 403. A Wayback availability query shows j1q82011.pdf was archived with status 200 in 2015 (web.archive.org/web/20151106064652/http://www.samf.ac.za:80/examquestions/j1q82011.pdf), but I could not fetch the archived copy from here (403), and the CDX listing timed out.
  - WebSearch found that the current official SAMO page is samf.ac.za/en/sa-mathematics-olympiad. According to an AMESA 2021 article (amesa.org.za/amesal_n30_a5.pdf, as summarised by search, not fetched), you "need to register as an online user to gain access to all past question papers and solutions". A third-party mirror exists at github.com/Henry-Copper/all-samo-papers ("1997 to 2022"), but it also returned 403 to curl here, so it is not verified.
  - Recommendation: replace the table with one link to https://www.samf.ac.za/en/sa-mathematics-olympiad, noting that registration is required. Someone should open it in a browser first, since I could not verify it. Otherwise mark the post DEAD.
- **#27: original source and problem number.** The alt text says "Belarusian Mathematical Olympiad 2004 - Problem 3". Two WebSearch queries for the exact equation and "Belarus 2004" found nothing. The statement itself is mathematically consistent (solutions (0,0), (24,12), (27,9), from mo12CD_27.py). I did not change it.
- **#36–#49: team placings** («Η ομάδα πήρε την τρίτη/τέταρτη/… θέση», shown only in the images).
  - The HMS Greece_medal_BMO*.pdf tables list medals and leaders but not the placings.
  - WebSearch for historical BMO country rankings 1990–2001 found only host lists.
  - Wikipedia raw has no team rankings for these years.
  - Everything else in these images (host, medallists, medal colours, leaders) matches HMS.

## IMG 42
The image lists «Α. Καϊμάς — Χάλκινο» (14th BMO 1997). The official HMS table (Greece_medal_BMO.pdf, row 1997, bronze) gives «Α. Κουϊμάς». The sources conflict. The image cannot be edited, so I only note it; the surname is unverified.

## IMG 37
The image gives the deputy leader as «κ. Π. Ψαράκο». The HMS JBMO table (Greece_medal_BMO_junior.pdf, row 1998) has «Π. Ψαρράκος». This is a minor spelling difference; I only note it.

## IMG 49
The image lists «Ε. Βλάμου» with no distinction. Wikipedia raw (Balkan_Mathematical_Olympiad, Greece) says "6. Eleni Vlamou: Honorable Mention". The image omits the honourable mention. The medals all match: "1. Dimitris Stathopoulos: Gold Medal; 2. Theodoros Evgeniou: Silver Medal; 3. Athanasios Tsikas: Silver Medal; 4. Andreas Stalidis: Bronze Medal; 5. Dimitris Karakostas: Bronze Medal".

## IMG2TEX
None. The problems in #27, #28 and #29 are already in the text; their images are only decorative.

## DUP
None. #30, #31 and #32 are three different yearly volumes (box/Drive file names 1998-1999, 1999-2000 and 2000-2001), so they are not duplicates. #36–#49 each cover a different BMO/JBMO year with Greek team results. In the other batches I found only topic overlap with no shared content: mo3 "The Balkan Mathematical Olympiad Compendium (1984 - 2024)" and mo11 JBMO posts. No other batch post repeats the problems of #27, #28 or #29 (grep over all batches). mo11 "Belarus Mathematical Oλympiad 2004 - Pr.7" is a different problem.

## DESC
- 25: Σύνδεσμος για το βιβλίο «Problem Primer for the Olympiad» των C. R. Pranesachar, B. J. Venkatachala και C. S. Yogananda.
- 26: Σύνδεσμος για την ανάγνωση του βιβλίου «Gazeta Matematica – A Bridge Over Three Centuries» για το ιστορικό ρουμανικό μαθηματικό περιοδικό.
- 27: Πρόβλημα από τη Λευκορωσική Μαθηματική Ολυμπιάδα 2004: να βρεθούν όλα τα ζεύγη ακεραίων που ικανοποιούν μια πολυωνυμική διοφαντική εξίσωση.
- 28: Το 4ο πρόβλημα του 2ου γύρου της Βρετανικής Μαθηματικής Ολυμπιάδας 2009–2010: μια κυκλική ανισότητα τριών θετικών μεταβλητών, με ιδέα για τη λύση.
- 29: Πρόβλημα της Ιρλανδικής Μαθηματικής Ολυμπιάδας 1993: δύο κυβικές εξισώσεις για τους πραγματικούς x, y και ζητείται το άθροισμα x + y.
- 30: Σύνδεσμος για το βιβλίο (djvu) με θέματα μαθηματικών ολυμπιάδων από όλο τον κόσμο για την περίοδο 1998–1999.
- 31: Σύνδεσμος για το βιβλίο με θέματα μαθηματικών ολυμπιάδων από όλο τον κόσμο για την περίοδο 1999–2000.
- 32: Σύνδεσμος για το βιβλίο με θέματα μαθηματικών ολυμπιάδων από όλο τον κόσμο για την περίοδο 2000–2001.
- 33: Απόσπασμα από ντοκιμαντέρ για τους ταλαντούχους μαθητές που εκπροσώπησαν τις ΗΠΑ στη Διεθνή Μαθηματική Ολυμπιάδα του 2006.
- 34: Σύνδεσμος για το βιβλίο με τα θέματα των αμερικανικών διαγωνισμών NYSML και ARML των ετών 1983 έως 1988.
- 35: Πίνακας με συνδέσμους για τα θέματα και τις λύσεις της Μαθηματικής Ολυμπιάδας Νότιας Αφρικής (SAMO), Junior και Senior, 1997–2011.
- 36: Τα μετάλλια της ελληνικής ομάδας στην 3η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (Φιλιππούπολη, 1999) και σύνδεσμος για θέματα και λύσεις.
- 37: Τα μετάλλια της ελληνικής ομάδας στη 2η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (Αθήνα, 1998) και σύνδεσμος για θέματα και λύσεις.
- 38: Τα αποτελέσματα της ελληνικής ομάδας στη 18η Βαλκανική Μαθηματική Ολυμπιάδα (Βελιγράδι, 2001) και σύνδεσμος για θέματα και λύσεις.
- 39: Τα αποτελέσματα της ελληνικής ομάδας στη 17η Βαλκανική Μαθηματική Ολυμπιάδα (Κισινάου, 2000) και σύνδεσμος για θέματα και λύσεις.
- 40: Η 16η Βαλκανική Μαθηματική Ολυμπιάδα έγινε στην Οχρίδα το 1999 χωρίς ελληνική συμμετοχή· σύνδεσμος για τα θέματα και τις λύσεις.
- 41: Τα αποτελέσματα της ελληνικής ομάδας στη 15η Βαλκανική Μαθηματική Ολυμπιάδα (Λευκωσία, 1998) και σύνδεσμος για θέματα και λύσεις.
- 42: Τα αποτελέσματα της ελληνικής ομάδας στη 14η Βαλκανική Μαθηματική Ολυμπιάδα (Καλαμπάκα, 1997) και σύνδεσμος για θέματα και λύσεις.
- 43: Τα αποτελέσματα της ελληνικής ομάδας στη 13η Βαλκανική Μαθηματική Ολυμπιάδα (Μπακάου, 1996) και σύνδεσμος για θέματα και λύσεις.
- 44: Τα αποτελέσματα της ελληνικής ομάδας στη 12η Βαλκανική Μαθηματική Ολυμπιάδα (Φιλιππούπολη, 1995) και σύνδεσμος για θέματα και λύσεις.
- 45: Τα αποτελέσματα της ελληνικής ομάδας στην 11η Βαλκανική Μαθηματική Ολυμπιάδα (Νόβισαντ, 1994) και σύνδεσμος για θέματα και λύσεις.
- 46: Τα αποτελέσματα της ελληνικής ομάδας στη 10η Βαλκανική Μαθηματική Ολυμπιάδα (Λευκωσία, 1993) και σύνδεσμος για θέματα και λύσεις.
- 47: Τα αποτελέσματα των δύο ελληνικών ομάδων στην 9η Βαλκανική Μαθηματική Ολυμπιάδα (Αθήνα, 1992) και σύνδεσμος για θέματα και λύσεις.
- 48: Τα αποτελέσματα της ελληνικής ομάδας στην 8η Βαλκανική Μαθηματική Ολυμπιάδα (Κωνστάντζα, 1991) και σύνδεσμος για θέματα και λύσεις.
- 49: Τα αποτελέσματα της ελληνικής ομάδας στην 7η Βαλκανική Μαθηματική Ολυμπιάδα (Σόφια, 1990) και σύνδεσμος για θέματα και λύσεις.
