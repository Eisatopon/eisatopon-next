# mo6 report, group AB (indices 0-24)

Verified: every OLD below is an exact substring of the post's JSON "content" with count==1 (python, mo6AB_build.py). Math statements of the practice tests were checked numerically/symbolically where feasible (mo6AB_chk*.py: #1 system solved with sympy -> (4,2),(-4,-2); #3 Θ2 parallelogram BMQN checked with coordinates; #4 Θ1 AP=AI holds on the locus AP+AB=CB; #4 Θ4 max of the sum = 0.75 at a=b=c=1; #5 Θ1 Π=4 constant; #5 Θ2 example 1,3,5,4,6,7,8,9,10,2 has fixed points 1,4 (sum 5); #6 Θ1 MN·BC=0; #6 Θ4 F in (1, 3/2]; #8 Θ4 inequality min ≥ 0; #11 Θ1 consistent (expression = −3)); no statement errors found. Every latexrender image of #1–#6, #8, #11 (177 images, 165 distinct) was transcribed; 141 transcriptions are md5-VERIFIED against the file name, 24 are READ from the image. Links were checked with curl -L -A "eisatopon-image-research/1.0" (Drive, matholympiad.org.bd, mathematical.olympiad.ch, ukmt.org.uk, AoPS, financefeeds, imo2024.uk, kheavan PDF); facts in #22 against Wikipedia raw wikitext. Display formulas that stood alone in a centred block become \[ \], all others \( \); every "<"/">" inside math became \lt/\gt; trailing "." or "," of a formula was moved outside the inline math.

## 0 — garbled angle "$1204 μοίρες"
OLD:
```
$1204 μοίρες
```
NEW:
```
$120$ μοίρες
```
Evidence: python: interior angle of an equiangular hexagon = (6-2)*180/6 = 120.0; with sides 2000,2006,2008,2009 the 120° condition gives a5=1997, a6=2017 and a3+a4=a6+a1 holds (True), so the data are consistent with 120°. "$1204" is an unclosed $ plus a stray 4.

## 0 — literal $ in alt text
OLD:
```
alt="Από την Ολλανδική Μαθηματική Ολυμπιάδα Εφήβων $2008$"
```
NEW:
```
alt="Από την Ολλανδική Μαθηματική Ολυμπιάδα Εφήβων 2008"
```
Evidence: alt attributes are not typeset; the dollars show literally (title has plain "2008").

## 2 — missing variable n in Θέμα 2
OLD:
```
ο περιττός θετικός ακέραιος είναι
```
NEW:
```
ο περιττός θετικός ακέραιος \(n\) είναι
```
Evidence: The condition (latexrender md5-verified) is "x^n-2x=y^n-2y.", so the odd positive integer is n; the symbol is missing in the text.

## 5 — Latin "o" in ΘΕΜΑ 1o
OLD:
```
<b>ΘΕΜΑ 1o</b>
```
NEW:
```
<b>ΘΕΜΑ 1ο</b>
```
Evidence: Latin letter o (U+006F) used instead of Greek omicron ο (U+03BF); other tests use «ΘΕΜΑ 1ο».

## 5 — Latin "o" in ΘΕΜΑ 2o
OLD:
```
<b>ΘΕΜΑ 2o</b>
```
NEW:
```
<b>ΘΕΜΑ 2ο</b>
```
Evidence: Latin letter o (U+006F) used instead of Greek omicron ο (U+03BF); other tests use «ΘΕΜΑ 1ο».

## 5 — Latin "o" in ΘΕΜΑ 3o
OLD:
```
<b>ΘΕΜΑ 3o</b>
```
NEW:
```
<b>ΘΕΜΑ 3ο</b>
```
Evidence: Latin letter o (U+006F) used instead of Greek omicron ο (U+03BF); other tests use «ΘΕΜΑ 1ο».

## 5 — Latin "o" in ΘΕΜΑ 4o
OLD:
```
<b>ΘΕΜΑ 4o</b>
```
NEW:
```
<b>ΘΕΜΑ 4ο</b>
```
Evidence: Latin letter o (U+006F) used instead of Greek omicron ο (U+03BF); other tests use «ΘΕΜΑ 1ο».

## 6 — typo ψέμματα (1)
OLD:
```
της εβδομάδας και ψέμματα τις υπόλοιπες
```
NEW:
```
της εβδομάδας και ψέματα τις υπόλοιπες
```
Evidence: Same post spells it correctly in the next sentence: «και ψέματα τις υπόλοιπες».

## 6 — typo ψέμματα (2)
OLD:
```
"αύριο θα πω ψέμματα"
```
NEW:
```
"αύριο θα πω ψέματα"
```
Evidence: as above

## 6 — typo ψέμματα (3)
OLD:
```
"αύριο δεν θα πω ψέμματα"
```
NEW:
```
"αύριο δεν θα πω ψέματα"
```
Evidence: as above

## 9 — typo Ollympiad in alt (1)
OLD:
```
Canadian Mathematical Ollympiad 2015"/></a><span>
```
NEW:
```
Canadian Mathematical Olympiad 2015"/></a><span>
```
Evidence: Spelling; the image itself says "Canadian Mathematical Olympiad".

## 9 — typo Ollympiad in alt (2)
OLD:
```
Canadian Mathematical Ollympiad 2015 - Εικόνα 2"
```
NEW:
```
Canadian Mathematical Olympiad 2015 - Εικόνα 2"
```
Evidence: as above

## 10 — wrong book name in alt
OLD:
```
alt="Mathematical Olympiads 1996-1997: Olympiad Problems from Around the World"
```
NEW:
```
alt="Mathematical Olympiads 1997-1998: Problems and Solutions from Around the World"
```
Evidence: pdfinfo of the linked PDF (kheavan.files.wordpress.com/.../mathematical-olympiads-1997-1998-...pdf, HTTP 200): "Title: Mathematical Olympiads 1997-1998: Problems and Solutions from Around the World (MAA Problem Book Series)"; its preface: "This book is a continuation of Mathematical Olympiads 1996-1997". The post copied the preface sentence and took the earlier book's name as the title.

## 12 — dead BdMO 2004 link
OLD:
```
href="https://matholympiad.org.bd/questions/3-bdmo-2004"
```
NEW:
```
href="https://drive.google.com/drive/folders/1RwAD25J0gqT2lDVo5eUIscUJGfRfEtPt"
```
Evidence: curl: every https://matholympiad.org.bd/questions/... link -> 404 (also /questions). Home page 200 links to https://matholympiad.org.bd/bdmo-questions (200), whose text says «Download BdMO Questions» with href https://drive.google.com/drive/folders/1dUPr2yDGo_h5-wCRZNEn_kplHA9d9eBH (200, <title>Math Olympiad Questions - Google Drive</title>), which lists sub-folders "BdMO 2004 Shared folder" ... "BdMO 2023 Shared folder"; folder ids taken from their data-id. Spot checks: 1RwAD25J... -> 200 "<title>BdMO 2004 - Google Drive" (2004_junior.pdf, 2004_primary.pdf ...), 1zwjQHZA... -> 200 "BdMO 2023 - Google Drive" (BdMO 2023 National Olympiad Questions.pdf ...), 15QFxsri... -> 200 "BdMO 2019 - Google Drive".

## 12 — dead BdMO 2005 link
OLD:
```
href="https://matholympiad.org.bd/questions/4-bdmo-2005"
```
NEW:
```
href="https://drive.google.com/drive/folders/19ggOXOwUQqYfxX3LH3qdwoxuCx1VyQ0a"
```
Evidence: folder "BdMO 2005" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2006 link
OLD:
```
href="https://matholympiad.org.bd/questions/5-bdmo-2006"
```
NEW:
```
href="https://drive.google.com/drive/folders/1QhaGxP7my315jPRM8qhEI5ti1JR5nqt5"
```
Evidence: folder "BdMO 2006" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2007 link
OLD:
```
href="https://matholympiad.org.bd/questions/6-bdmo-2007"
```
NEW:
```
href="https://drive.google.com/drive/folders/1OdaUvhtMlumhNJr-lLuoKmVeJ9jxE_rD"
```
Evidence: folder "BdMO 2007" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2008 link
OLD:
```
href="https://matholympiad.org.bd/questions/7-bdmo-2008"
```
NEW:
```
href="https://drive.google.com/drive/folders/1RUENisoKZF4E_TjEHa1BKbx8wqVqkfDx"
```
Evidence: folder "BdMO 2008" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2009 link
OLD:
```
href="https://matholympiad.org.bd/questions/8-bdmo-2009"
```
NEW:
```
href="https://drive.google.com/drive/folders/1Gp5XpRAfH0aDmO7xm_MFfI4iF9IpqJfW"
```
Evidence: folder "BdMO 2009" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2010 link
OLD:
```
href="https://matholympiad.org.bd/questions/9-bdmo-2010"
```
NEW:
```
href="https://drive.google.com/drive/folders/1d6m1Z3nvUv3PYxW_xEoDBUV_CEM8km2n"
```
Evidence: folder "BdMO 2010" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2011 link
OLD:
```
href="https://matholympiad.org.bd/questions/10-bdmo-2011"
```
NEW:
```
href="https://drive.google.com/drive/folders/1teEg4q2dw0a65wsiALcv2OlHp2B4Izdi"
```
Evidence: folder "BdMO 2011" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2012 link
OLD:
```
href="https://matholympiad.org.bd/questions/11-bdmo-2012"
```
NEW:
```
href="https://drive.google.com/drive/folders/1RZxAlSBAKTmC4JKmVif5Vku-Lrf5e0ce"
```
Evidence: folder "BdMO 2012" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2013 link
OLD:
```
href="https://matholympiad.org.bd/questions/12-bdmo-2013"
```
NEW:
```
href="https://drive.google.com/drive/folders/1y6_4sfEXIG0eNQbga11OjGqi-t6YwRmJ"
```
Evidence: folder "BdMO 2013" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2014 link
OLD:
```
href="https://matholympiad.org.bd/questions/13-bdmo-2014"
```
NEW:
```
href="https://drive.google.com/drive/folders/15vP-iVhv0rHvjuxQf8GbeJkGKS0d6P4v"
```
Evidence: folder "BdMO 2014" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2015 link
OLD:
```
href="https://matholympiad.org.bd/questions/14-bdmo-2015"
```
NEW:
```
href="https://drive.google.com/drive/folders/1i0ovKVzXvTdQL06Lv7LhXx-o-ojcCwKc"
```
Evidence: folder "BdMO 2015" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2016 link
OLD:
```
href="https://matholympiad.org.bd/questions/15-bdmo-2016"
```
NEW:
```
href="https://drive.google.com/drive/folders/1aoQKIO4W3xVt67HKKK7McMeE9phJNwP7"
```
Evidence: folder "BdMO 2016" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2017 link
OLD:
```
href="https://matholympiad.org.bd/questions/16-bdmo-2017"
```
NEW:
```
href="https://drive.google.com/drive/folders/1DgebyRbm4C79GrCxakL7_1GWg9jDu3RM"
```
Evidence: folder "BdMO 2017" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2018 link
OLD:
```
href="https://matholympiad.org.bd/questions/18-bdmo-2018"
```
NEW:
```
href="https://drive.google.com/drive/folders/1tBbVliC1Bk7bFK7fdZAdAu7AOPf7GE4Q"
```
Evidence: folder "BdMO 2018" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2019 link
OLD:
```
href="https://matholympiad.org.bd/questions/19-bdmo-2019"
```
NEW:
```
href="https://drive.google.com/drive/folders/15QFxsriXMQEqAR07MHjyZINW_3w5R_EB"
```
Evidence: folder "BdMO 2019" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2020 link (and empty duplicate anchor)
OLD:
```
<a href="https://matholympiad.org.bd/questions/21-bdmo-2020"></a><a href="https://matholympiad.org.bd/questions/21-bdmo-2020">BdMO 2020</a>
```
NEW:
```
<a href="https://drive.google.com/drive/folders/1UCj-MytGTehuFvUfg8SlxwnVfiYqoXDd">BdMO 2020</a>
```
Evidence: see 2004 entry; the empty <a></a> before it is dropped.

## 12 — dead BdMO 2021 link
OLD:
```
href="https://matholympiad.org.bd/questions/22-bdmo-2021"
```
NEW:
```
href="https://drive.google.com/drive/folders/1_a6k506wtTAc17b5ZSeXswLcvXal6MUL"
```
Evidence: folder "BdMO 2021" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2022 link
OLD:
```
href="https://matholympiad.org.bd/questions/23-bdmo-2022"
```
NEW:
```
href="https://drive.google.com/drive/folders/1uPirxC2m0SRhyktOBhkQPq3xfnUXwgqx"
```
Evidence: folder "BdMO 2022" in the official Drive folder (see 2004 entry).

## 12 — dead BdMO 2023 link
OLD:
```
href="https://matholympiad.org.bd/questions/24-bdmo-2023"
```
NEW:
```
href="https://drive.google.com/drive/folders/1zwjQHZAKTyxhKu_21_IF0ngHyePirQNm"
```
Evidence: folder "BdMO 2023" in the official Drive folder (see 2004 entry).

## 16 — empty «Πηγή:»
OLD:
```
<div style="text-align: justify;">Πηγή:&nbsp;</div>
```
NEW:
```
<div style="text-align: justify;">Πηγή: <a href="https://financefeeds.com/xtx-markets-announces-10-million-fund-to-go-beyond-chatgpt-in-math/">FinanceFeeds</a></div>
```
Evidence: curl: https://financefeeds.com/xtx-markets-announces-10-million-fund-to-go-beyond-chatgpt-in-math/ -> 200, <title>XTX Markets announces $10 million fund to go beyond ChatGPT in math - FinanceFeeds</title>; the page contains the same text ("65th IMO in Bath, England, in July 2024.", "more than 600 of the best students from more than 110 countries ... in the allotted nine hours.", "Turing Test for AI.") and the post's image robot_technology_ai-300x238.jpg is hosted on financefeeds.com. All checked facts ($10 million fund, $5 million grand prize, 65th IMO in Bath July 2024) agree with it.

## 22 — ungrammatical "were be able"
OLD:
```
so that they were be able to give
```
NEW:
```
so that they were able to give
```
Evidence: Grammar (the official https://www.imo2024.uk/ page has the same slip: "comfortable environment so that they were be able to give of their best in the exams."). Other facts checked against Wikipedia: List_of_International_Mathematical_Olympiads raw: "[[London]] |align=center|1979", "[[Glasgow]] |align=center|2002", "[[Bath, Somerset|Bath]] |align=center|2019" (UK hosted 1979, 2002, 2019 - correct); International_Mathematical_Olympiad raw: "Seven countries entered" (correct); Adelard_of_Bath raw: "He is known as one of the first to introduce the [[Arabic numeral system]] to Europe." (correct).

## 23 — dead English exam 2017 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2017/FinalRound/Exam/englishFinalRound2017.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2017/FinalRound/Exam/germanFinalRound2017.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2017 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2017/Selection/Exam/englishSelection2017.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2017/Selection/Exam/germanSelection2017.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2016 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2016/FinalRound/Exam/englishFinalRound2016.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2016/FinalRound/Exam/germanFinalRound2016.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2016 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2016/Selection/Exam/englishSelection2016.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2016/Selection/Exam/germanSelection2016.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2015 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2015/FirstRound/Exam/englishFirstRound2015.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2015/FirstRound/Exam/germanFirstRound2015.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2015 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2015/FinalRound/Exam/englishFinalRound2015.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2015/FinalRound/Exam/germanFinalRound2015.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2015 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2015/Selection/Exam/englishSelection2015.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2015/Selection/Exam/germanSelection2015.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2014 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2014/FirstRound/Exam/englishFirstRound2014.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2014/FirstRound/Exam/germanFirstRound2014.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2014 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2014/FinalRound/Exam/englishFinalRound2014.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2014/FinalRound/Exam/germanFinalRound2014.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2014 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2014/Selection/Exam/englishSelection2014.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2014/Selection/Exam/germanSelection2014.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2013 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2013/FirstRound/Exam/englishFirstRound2013.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2013/FirstRound/Exam/germanFirstRound2013.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2013 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2013/FinalRound/Exam/englishFinalRound2013.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2013/FinalRound/Exam/germanFinalRound2013.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2013 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2013/Selection/Exam/englishSelection2013.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2013/Selection/Exam/germanSelection2013.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2012 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2012/FirstRound/Exam/englishFirstRound2012.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2012/FirstRound/Exam/germanFirstRound2012.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2012 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2012/FinalRound/Exam/englishFinalRound2012.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2012/FinalRound/Exam/germanFinalRound2012.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2012 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2012/Selection/Exam/englishSelection2012.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2012/Selection/Exam/germanSelection2012.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2011 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2011/FirstRound/Exam/englishFirstRound2011.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2011/FirstRound/Exam/germanFirstRound2011.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2011 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2011/FinalRound/Exam/englishFinalRound2011.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2011/FinalRound/Exam/germanFinalRound2011.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2011 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2011/Selection/Exam/englishSelection2011.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2011/Selection/Exam/germanSelection2011.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2010 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2010/FirstRound/Exam/englishFirstRound2010.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2010/FirstRound/Exam/germanFirstRound2010.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2010 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2010/FinalRound/Exam/englishFinalRound2010.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2010/FinalRound/Exam/germanFinalRound2010.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2010 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2010/Selection/Exam/englishSelection2010.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2010/Selection/Exam/germanSelection2010.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2009 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2009/FirstRound/Exam/englishFirstRound2009.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2009/FirstRound/Exam/germanFirstRound2009.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2009 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2009/FinalRound/Exam/englishFinalRound2009.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2009/FinalRound/Exam/germanFinalRound2009.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2009 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2009/Selection/Exam/englishSelection2009.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2009/Selection/Exam/germanSelection2009.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2008 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2008/FirstRound/Exam/englishFirstRound2008.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2008/FirstRound/Exam/germanFirstRound2008.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2008 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2008/FinalRound/Exam/englishFinalRound2008.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2008/FinalRound/Exam/germanFinalRound2008.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2008 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2008/Selection/Exam/englishSelection2008.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2008/Selection/Exam/germanSelection2008.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2007 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2007/FirstRound/Exam/englishFirstRound2007.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2007/FirstRound/Exam/germanFirstRound2007.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2007 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2007/FinalRound/Exam/englishFinalRound2007.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2007/FinalRound/Exam/germanFinalRound2007.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2007 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2007/Selection/Exam/englishSelection2007.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2007/Selection/Exam/germanSelection2007.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2006 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2006/Selection/Exam/englishSelection2006.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2006/Selection/Exam/germanSelection2006.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2005 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2005/FirstRound/Exam/englishFirstRound2005.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2005/FirstRound/Exam/germanFirstRound2005.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2005 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2005/FinalRound/Exam/englishFinalRound2005.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2005/FinalRound/Exam/germanFinalRound2005.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2005 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2005/Selection/Exam/englishSelection2005.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2005/Selection/Exam/germanSelection2005.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2004 FirstRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2004/FirstRound/Exam/englishFirstRound2004.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2004/FirstRound/Exam/germanFirstRound2004.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2004 FinalRound
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2004/FinalRound/Exam/englishFinalRound2004.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2004/FinalRound/Exam/germanFinalRound2004.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2004 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2004/Selection/Exam/englishSelection2004.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2004/Selection/Exam/germanSelection2004.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2003 PreSelection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2003/PreSelection/Exam/englishPreSelection2003.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2003/PreSelection/Exam/germanPreSelection2003.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2003 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2003/Selection/Exam/englishSelection2003.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2003/Selection/Exam/germanSelection2003.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2002 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2002/Selection/Exam/englishSelection2002.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2002/Selection/Exam/germanSelection2002.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 2000 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2000/Selection/Exam/englishSelection2000.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/2000/Selection/Exam/germanSelection2000.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 1999 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/1999/Selection/Exam/englishSelection1999.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/1999/Selection/Exam/germanSelection1999.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 1998 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/1998/Selection/Exam/englishSelection1998.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/1998/Selection/Exam/germanSelection1998.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 23 — dead English exam 1997 Selection
OLD:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/1997/Selection/Exam/englishSelection1997.pdf"
```
NEW:
```
href="https://mathematical.olympiad.ch/fileadmin/user_upload/Archiv/Intranet/Olympiads/Mathematics/deploy/exams/1997/Selection/Exam/germanSelection1997.pdf"
```
Evidence: curl: English PDF -> 404, German PDF at same path -> 200 (application/pdf).

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ab90ba11b1128242527bb15a5165f35.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ"/>
```
NEW:
```
\[\left\{\begin{array}{l} x^4-y^4=240 \\ x^3-2y^3=3(x^2-4y^2)-4(x-8y) \end{array}\right.\]
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0de8e3ab30173ad84faa06f2c6782f46.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(29\times 29\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ac627ab1ccbdb62ec96e702f07f6425b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(99\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6388105c494f1610d57ec1a1c2b51bdf.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(2\times 2\).
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(ABCD\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dae65bad4b5e46f87c46b58a336aef8b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(AB\lt CD\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(P\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e182ebbc166d73366e7986813a7fc5f1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(AD\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(BC\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/64bd82be2f900e31c0c58b47fb919c28.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(PCD\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(AB\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f09564c9ca56850d4cd6b3319e541aee.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(Q\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1e1d3d40573127e9ee0480caf1283d6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(R\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(S\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b9ece18c950afbfa6b0fdbfa4ff731d3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(T\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(P\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(ABCD\)
```
Evidence: see "## LX 1" (md5 check)

## 1 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e02b0a86075b2b1828478f8471e53b26.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 46ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(QRST\)
```
Evidence: see "## LX 1" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7d1efbc382d3662dc2ae4be47ec4f92c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ"/>
```
NEW:
```
\(a_1,a_2,...,a_{2008}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b5585f72c2dca7f5ca73796340da155c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(1,2,...,2008\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6958723e05e0d5dc29691b5daa048fac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(i\in\{a_1,a_2,...,a_i\}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/15d5ddc8ee8072fafebbb0c103f75e86.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(2\le i \le2008\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0fdb8c0de31b75f1fe3926f61cd85767.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(a_1,a_2,...,a_{10}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/15152c5a74b8907fc70749d595a8e6df.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(1,2,...,10\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/991a475817391e10e2104635660a7a42.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(a_i\gt a_{2i}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e73ad2e4526e4896148f3b8639d847b0.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(1 \le i \le 5\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ffc6a8882eba00f9b5ffec619929c1c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(a_i\gt a_{2i+1}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/74c60aa3d1affe76600acce0b6c0f367.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(1 \le i \le 4\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9dd4e461268c8034f5c8564e155c67a6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(x\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/415290769594460e2e485922904f345d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(y\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/20ccca28b6c2c49348566617b46c19a3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(x^n-2x=y^n-2y\).
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d0e826f3feca4b278320c46481c22306.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(x = y\).
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/96bee3237a70bf8577da50732cca3b6b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(n \geq 2\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ca6cb0cb754d8326a30b55107b5b378.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(0\lt x_1\leq x_2\leq ...\leq x_n\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ef566f2c2eedaa0f7004706358a0b463.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(x_1 + x_2 + ... + x_n = 1\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1fc277c6b6981c6321a6036b34f7519b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(x_n \leq \dfrac{2}{3}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c7212c5a3bdbf45b7b0e00dddbd941a3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(1 \leq k \leq n\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e000b18f70e140e90231f44170e86997.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(\dfrac{1}{3} \leq x_1+x_2+...+x_k \lt \dfrac{2}{3}\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/20a63113f1b0aef361ef0be9aa12cd3e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(15n\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a85803f14639bef7f4539bad631d088c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(5\).
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2e0a8f7435e9e48c3f86c8d72266a034.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 25"/>
```
NEW:
```
\(6n\)
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d2f552bacd4762b250afd8e3df08e5d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 26"/>
```
NEW:
```
\(3n\).
```
Evidence: see "## LX 2" (md5 check)

## 2 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cf326524548b2cf10050459e96fc97ad.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 44ο ΤΕΣΤ - Εικόνα 27"/>
```
NEW:
```
\(10n\)
```
Evidence: see "## LX 2" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/70623d96ac2e03af814c12d092c446fc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ"/>
```
NEW:
```
\(2\),
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c59471f3ce70ca3107957a84ae0d3d9d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(4\),
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c4ba836de333cd4139f111ca69ea03c8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(6\),
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/08f90c1a417155361a5c4b8d297e0d78.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(2000\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c233fa4ba7235c390adff9b53b6bbb07.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(A=\left\{\frac{1}{2},\frac{1}{3},\frac{1}{4},...,\frac{1}{2000},\frac{1}{2001}\right\}\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(ABCD\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(M\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(AB\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(P\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(B\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/64354f9f808374d56e3e634260fd115a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(CM\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(N\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/70aca988968a6365b77cd49b992ccbae.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(CP\).
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e17375cb9d9eb821799f9b966e74320d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(\angle DAN\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e2fca8135c2fadca093abd79a6b1c0d2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(DP\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/12f31853fb6eae539a2a6883f2fca0ea.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(Q\).
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fa8558aef80dc8761178e214d4dd31fc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(BMQN\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2e0a8f7435e9e48c3f86c8d72266a034.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(6n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fa7674a88b1ff1139a00caf969933a8c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(3n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fa7674a88b1ff1139a00caf969933a8c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\(3n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/32b7955f9b36651f0303b1fd2a5d02c2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(1\),
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2ad50262a729bb40781f00b78fabf7cc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 25"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/70623d96ac2e03af814c12d092c446fc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 26"/>
```
NEW:
```
\(2\),
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 27"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d9cb741476305f454667e117d9e4f7ba.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 28"/>
```
NEW:
```
\(3\).
```
Evidence: see "## LX 3" (md5 check)

## 3 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/944d5432e92670da42f79d2ce60b758d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 43ο ΤΕΣΤ - Εικόνα 29"/>
```
NEW:
```
\[x^yy^x=(x+y)^z\]
```
Evidence: see "## LX 3" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ"/>
```
NEW:
```
\(ABC\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/48d2e15ac57bfe8e0490312bd6a5d0ee.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(\angle B\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(AC\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b69137a4d7f1bc5b9fa27e655151af34.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(P\).
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dd7536794b63bf90eccfd37f9b147d7f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(I\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(ABC\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/89d0093de97625e12a19cbc3a2519bb7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\[AP+AB = CB\]
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/db974238714ca8de634a7ce1d083a14f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(API\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d98c56dbf48c159c64798af0071933f3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(K=\{1,2,3,...,2012\}\),
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6c30b42101939c7bdf95f4c1052d615c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(A,B\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a5f3c6a11b03839d46af9fb43c97c188.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(K\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b147e45ab8021f09746971725c5b5705.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(|A |\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f183a41a692b99381adfe436e7238d04.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(|B |\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(A\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(B\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fbe4bcb31c4fe910572a6b77f19a2904.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(|A|\cdot|B|\geq 4023\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5a672b3584c6f591ce83fa68d11947b9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(A-A\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e571762497fbf76ab8dfa2065c05e935.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(B-B\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f0d5c6d3ac060d900bc2ac18b5d014e5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(X-X\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b0d595e76763af3373ae48ffc2ed953.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(\{k-r:k,r\in X,k\neq r\}\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a44c56c8177e32d3613988f4dba7962e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\(a,b,c\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9fa09ff69ef9c8716945a7e3f3bc0502.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(a+b+c=3\)
```
Evidence: see "## LX 4" (md5 check)

## 4 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/874cc4348921de52484187fda152c61c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 42ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(\frac{1}{2+a^2+b^2}+\frac{1}{2+b^2+c^2}+\frac{1}{2+c^2+a^2}\leqslant\frac{3}{4}\)
```
Evidence: see "## LX 4" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/802c85e2fc61bf5e479543f5bde7c591.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ"/>
```
NEW:
```
\(\alpha, \beta\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3cf4a79a4535cfc8292e341b0f76aada.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(\left ( \alpha + 2 \right ) \left ( \beta + 2 \right ) = 8\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e7d310d7c2ab393866f1568e8a803eb6.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\[\Pi=\alpha\beta+2\sqrt{\alpha^2+\beta^2+8-\sqrt{2(\alpha^2+4)(\beta^2+4)}}\]
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/aa88c580f7bb1d49c9e28fe153d9839d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(1, 2, . . . , 10\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fe95ae6060618172311e1c8b16995d1c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(1, 3, 5, 4, 6, 7, 8, 9, 10,2\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c4ca4238a0b923820dcc509a6f75849b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(1\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a87ff679a2f3e71d9181a67b7542122c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(4\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f10bc3c94b77e1d6b9f98106daf335c1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(x,y\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ba48273974406b9cd44b14f463f1edf0.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(\sqrt{n}+\sqrt{n+1}\lt \sqrt{x}+\sqrt{y}\lt \sqrt{4n+2}\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cb08ca4a7bb5f9683c19133a84872ca7.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(ABCD\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/17a420b06b8283c59f9d2fa6dc5826cc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(\angle DAB + \angle ABC = 120^{\circ}\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ecd4d2b213709dcc0b290fc7bdac6796.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(ACE, \ BDF, \ CDG\),
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9e4f26770c6790bf9928de7638130d79.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(E,F,G\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ca11a02be68e153e44cac52ad74284b2.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(AC,BD,CD\)
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0c6ed112a9eb109891082295b6e83622.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(AB\).
```
Evidence: see "## LX 5" (md5 check)

## 5 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9e4f26770c6790bf9928de7638130d79.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 41ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(E,F,G\)
```
Evidence: see "## LX 5" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2237cb8311a5112741c0d35ae8e56656.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ"/>
```
NEW:
```
\(ABC ( AB=AC)\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9efe378b6b25f199db311a009051234b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\(D,E\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1c82f1f08f1e0404dda6a37e41292e65.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\(AB,AC\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0c349a59b6070c0834d964b4bda35c7a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(AD=CE\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(M\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4170acd6af571e8d0d59fdad999cc605.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(CD\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(N\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ea8a1a99f6c94c275a58dcd78f418c1f.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(AE\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/615527b14b2fbd51151e9cab86d1b1ad.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(MN\perp BC\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(k\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(n\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b6901e43ddfbf3a929c938a5d7bd635.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(n2^k-7\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6b5249037f93c505fa25e29513829294.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(x,y,z\gt 0\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dd642e48cb7ab5408035078ebde72a82.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(x+y+z=xy+yz+zx\)
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4427257256beb581d91d104de2b6efe9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\[\mathcal{F}=\frac{xy}{x+y}+\frac{yz}{z+y}+\frac{zx}{z+x}\gt 1\]
```
Evidence: see "## LX 6" (md5 check)

## 6 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/34a1daa525357407b6d649a9abf72941.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 40ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(\mathcal{F}\).
```
Evidence: see "## LX 6" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3eb75e1f19f25102856eb4fd0c90e195.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ"/>
```
NEW:
```
\[a^3+b^5+c^7+d^{11}=e^{13}\]
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bab07a8d585ac51c785590b1f383de3a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\((A, B)\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3e455472f31a889a6b9ab7084cbd1798.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 4"/>
```
NEW:
```
\(A, B\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fc43eb65c1975d3091a1f5c07589dc24.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(\{1, 2, ... , 5\}\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1d692925920a6f5ff7d9b834b166debc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(A\subseteq B\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/07293031e4ec09f6cb4c67388e29f5ab.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(B\subseteq A\).
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f477c185aa844eb54d7fb16d1210f5a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(A B C D E F\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(P\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/16aff38a3bb5aaa9b2fbcc286e79ffbd.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(PABC\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b0740abd3646fdb8ccfd82e3baa2b840.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(P D E F\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/41158a3feb3dd76247a9fb35a93e8217.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(PA = BC = PD = EF\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e7c9f7031a9d64ec3e93fe44d2c159a9.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(AB = PC = DE = PF\).
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2db95e8e1a9267b7a1188556b2013b33.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(l\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/06fa567b72d78b7e3ea746973fbbd1d5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(AF\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5fe8be8142928742303689dc92c83c5a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(PCD\).
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2db95e8e1a9267b7a1188556b2013b33.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(l\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b69137a4d7f1bc5b9fa27e655151af34.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(P\).
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e119038ee4ea86c884d21a6ac4d2ac66.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(a,b,c\in\mathbb{R}\)
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1f0a63a52c3c83b38f07ba4eabbf534c.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\(a+b+c=0\).
```
Evidence: see "## LX 8" (md5 check)

## 8 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f0eaf7ea82e15ae788fced3a77440b14.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 38ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\[a^2b^2+b^2c^2+c^2a^2+3\geq 6abc.\]
```
Evidence: see "## LX 8" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f45369d4a6858eb22149b47924e14eda.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ"/>
```
NEW:
```
\(a^3+b^3+c^3=4abc\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/54791e3bbf31efa2d5f911e611f1ff96.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 2"/>
```
NEW:
```
\[a^2+b^2+c^2=ab+ac+bc+1\]
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ee6bae0eb4d3873772ede3c5b8c4351a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 3"/>
```
NEW:
```
\[\left(\frac{a+b}{c}+\frac{a+c}{b}+\frac{b+c}{a}\right)-(ab+ac+bc).\]
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 5"/>
```
NEW:
```
\(ABC\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0050aa3bcb229e22a16b2d17d6ef0eee.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 6"/>
```
NEW:
```
\(AB \lt AC\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 7"/>
```
NEW:
```
\(E\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 8"/>
```
NEW:
```
\(AC\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1747c709fb4d1d1a52c9f424b3ccdf44.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 9"/>
```
NEW:
```
\(AB = AE\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e182ebbc166d73366e7986813a7fc5f1.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 10"/>
```
NEW:
```
\(AD\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 11"/>
```
NEW:
```
\(ABC\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 12"/>
```
NEW:
```
\(S\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 13"/>
```
NEW:
```
\(BC\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1354cc842cc323c307b3424ed3dfa81.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 14"/>
```
NEW:
```
\(A\).
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/800618943025315f869e4e1f09471012.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 15"/>
```
NEW:
```
\(F\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 16"/>
```
NEW:
```
\(D\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 17"/>
```
NEW:
```
\(S\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/30f2a19aa72b7844b258670b0666f5f5.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 18"/>
```
NEW:
```
\(F E\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4144e097d2fa7a491cec2a7a4322f2bc.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 19"/>
```
NEW:
```
\(AC\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f28870bead41dfc864160bba3e66aa60.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 20"/>
```
NEW:
```
\((m, n, p)\),
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/83878c91171338902e0fe0fb97a8c47a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 21"/>
```
NEW:
```
\(p\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/af1f77c349275a5da6f2c89fe9196c4b.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 22"/>
```
NEW:
```
\((m^3+n)(n^3+m)=p^3\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2449942a550471d92ccd4bec88f74327.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 23"/>
```
NEW:
```
\(A\triangle B\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 24"/>
```
NEW:
```
\(A\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 25"/>
```
NEW:
```
\(B\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f420f82a3b4e4b29decc5a1a5b62764a.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 26"/>
```
NEW:
```
\(A\triangle B=(A\cup B)\setminus (A\cap B)\).
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/693a3b974c23e87e8c941211cd45cfb8.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 27"/>
```
NEW:
```
\(A_i\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/865c0c0b4ab0e063e5caa3387c1a8741.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 28"/>
```
NEW:
```
\(i\)
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5f1d66ac4ebcd3c91b5d87d98bf765b0.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 29"/>
```
NEW:
```
\(\{1, 2, ... , 1000\}\),
```
Evidence: see "## LX 11" (md5 check)

## 11 — latexrender image -> MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,400px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/52832033dc54763ebac404dd2e8bf9a3.png" alt="Τεστ εξάσκησης για την Ελληνική Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - 36ο ΤΕΣΤ - Εικόνα 30"/>
```
NEW:
```
\[A_1\triangle (A_2\triangle (A_3\triangle ...\triangle (A_{999}\triangle A_{1000})...)).\]
```
Evidence: see "## LX 11" (md5 check)

## LX 1
- 8ab90ba11b1128242527bb15a5165f35 | \left\{\begin{array}{l} x^4-y^4=240 \\ x^3-2y^3=3(x^2-4y^2)-4(x-8y) \end{array}\right. | READ
- 0de8e3ab30173ad84faa06f2c6782f46 | 29\times 29 | VERIFIED
- ac627ab1ccbdb62ec96e702f07f6425b | 99 | VERIFIED
- 6388105c494f1610d57ec1a1c2b51bdf | 2\times 2. | VERIFIED
- cb08ca4a7bb5f9683c19133a84872ca7 | ABCD | VERIFIED
- dae65bad4b5e46f87c46b58a336aef8b | AB<CD | VERIFIED
- 44c29edb103a2872f519ad0c9a0fdaaa | P | VERIFIED
- e182ebbc166d73366e7986813a7fc5f1 | AD | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- 64bd82be2f900e31c0c58b47fb919c28 | PCD | VERIFIED
- b86fc6b051f63d73de262d4c34e3a0a9 | AB | VERIFIED
- f09564c9ca56850d4cd6b3319e541aee | Q | VERIFIED
- e1e1d3d40573127e9ee0480caf1283d6 | R | VERIFIED
- 5dbc98dcc983a70728bd082d1a47546e | S | VERIFIED
- b9ece18c950afbfa6b0fdbfa4ff731d3 | T | VERIFIED
- e02b0a86075b2b1828478f8471e53b26 | QRST | VERIFIED
## LX 2
- 7d1efbc382d3662dc2ae4be47ec4f92c | a_1,a_2,...,a_{2008} | READ
- b5585f72c2dca7f5ca73796340da155c | 1,2,...,2008 | VERIFIED
- 6958723e05e0d5dc29691b5daa048fac | i\in\{a_1,a_2,...,a_i\} | READ
- 15d5ddc8ee8072fafebbb0c103f75e86 | 2\le i \le2008 | VERIFIED
- 0fdb8c0de31b75f1fe3926f61cd85767 | a_1,a_2,...,a_{10} | VERIFIED
- 15152c5a74b8907fc70749d595a8e6df | 1,2,...,10 | VERIFIED
- 991a475817391e10e2104635660a7a42 | a_i>a_{2i} | VERIFIED
- e73ad2e4526e4896148f3b8639d847b0 | 1 \le i \le 5 | VERIFIED
- 8ffc6a8882eba00f9b5ffec619929c1c | a_i>a_{2i+1} | VERIFIED
- 74c60aa3d1affe76600acce0b6c0f367 | 1 \le i \le 4 | VERIFIED
- 9dd4e461268c8034f5c8564e155c67a6 | x | VERIFIED
- 415290769594460e2e485922904f345d | y | VERIFIED
- 20ccca28b6c2c49348566617b46c19a3 | x^n-2x=y^n-2y. | READ
- d0e826f3feca4b278320c46481c22306 | x = y. | VERIFIED
- 96bee3237a70bf8577da50732cca3b6b | n \geq 2 | VERIFIED
- 8ca6cb0cb754d8326a30b55107b5b378 | 0<x_1\leq x_2\leq ...\leq x_n | READ
- ef566f2c2eedaa0f7004706358a0b463 | x_1 + x_2 + ... + x_n = 1 | VERIFIED
- 1fc277c6b6981c6321a6036b34f7519b | x_n \leq \dfrac{2}{3} | VERIFIED
- c7212c5a3bdbf45b7b0e00dddbd941a3 | 1 \leq k \leq n | VERIFIED
- e000b18f70e140e90231f44170e86997 | \dfrac{1}{3} \leq x_1+x_2+...+x_k < \dfrac{2}{3} | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 20a63113f1b0aef361ef0be9aa12cd3e | 15n | VERIFIED
- a85803f14639bef7f4539bad631d088c | 5. | VERIFIED
- 2e0a8f7435e9e48c3f86c8d72266a034 | 6n | VERIFIED
- 9d2f552bacd4762b250afd8e3df08e5d | 3n. | VERIFIED
- cf326524548b2cf10050459e96fc97ad | 10n | VERIFIED
## LX 3
- 70623d96ac2e03af814c12d092c446fc | 2, | VERIFIED
- c59471f3ce70ca3107957a84ae0d3d9d | 4, | VERIFIED
- c4ba836de333cd4139f111ca69ea03c8 | 6, | VERIFIED
- 08f90c1a417155361a5c4b8d297e0d78 | 2000 | VERIFIED
- c233fa4ba7235c390adff9b53b6bbb07 | A=\left\{\frac{1}{2},\frac{1}{3},\frac{1}{4},...,\frac{1}{2000},\frac{1}{2001}\right\} | READ
- cb08ca4a7bb5f9683c19133a84872ca7 | ABCD | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- b86fc6b051f63d73de262d4c34e3a0a9 | AB | VERIFIED
- 44c29edb103a2872f519ad0c9a0fdaaa | P | VERIFIED
- 9d5ed678fe57bcca610140957afab571 | B | VERIFIED
- 64354f9f808374d56e3e634260fd115a | CM | VERIFIED
- 8d9c307cb7f3c4a32822a51922d1ceaa | N | VERIFIED
- 70aca988968a6365b77cd49b992ccbae | CP. | VERIFIED
- e17375cb9d9eb821799f9b966e74320d | \angle DAN | VERIFIED
- e2fca8135c2fadca093abd79a6b1c0d2 | DP | VERIFIED
- 12f31853fb6eae539a2a6883f2fca0ea | Q. | VERIFIED
- fa8558aef80dc8761178e214d4dd31fc | BMQN | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 2e0a8f7435e9e48c3f86c8d72266a034 | 6n | VERIFIED
- fa7674a88b1ff1139a00caf969933a8c | 3n | VERIFIED
- 32b7955f9b36651f0303b1fd2a5d02c2 | 1, | VERIFIED
- 2ad50262a729bb40781f00b78fabf7cc | n | READ
- d9cb741476305f454667e117d9e4f7ba | 3. | VERIFIED
- 944d5432e92670da42f79d2ce60b758d | x^yy^x=(x+y)^z | VERIFIED
## LX 4
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 48d2e15ac57bfe8e0490312bd6a5d0ee | \angle B | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- b69137a4d7f1bc5b9fa27e655151af34 | P. | VERIFIED
- dd7536794b63bf90eccfd37f9b147d7f | I | VERIFIED
- 89d0093de97625e12a19cbc3a2519bb7 | AP+AB = CB | VERIFIED
- db974238714ca8de634a7ce1d083a14f | API | VERIFIED
- d98c56dbf48c159c64798af0071933f3 | K=\{1,2,3,...,2012\}, | VERIFIED
- 6c30b42101939c7bdf95f4c1052d615c | A,B | VERIFIED
- a5f3c6a11b03839d46af9fb43c97c188 | K | VERIFIED
- b147e45ab8021f09746971725c5b5705 | |A | | VERIFIED
- f183a41a692b99381adfe436e7238d04 | |B | | VERIFIED
- 7fc56270e7a70fa81a5935b72eacbe29 | A | VERIFIED
- 9d5ed678fe57bcca610140957afab571 | B | VERIFIED
- fbe4bcb31c4fe910572a6b77f19a2904 | |A|\cdot|B|\geq 4023 | READ
- 5a672b3584c6f591ce83fa68d11947b9 | A-A | VERIFIED
- e571762497fbf76ab8dfa2065c05e935 | B-B | VERIFIED
- f0d5c6d3ac060d900bc2ac18b5d014e5 | X-X | VERIFIED
- 7b0d595e76763af3373ae48ffc2ed953 | \{k-r:k,r\in X,k\neq r\} | READ
- a44c56c8177e32d3613988f4dba7962e | a,b,c | VERIFIED
- 9fa09ff69ef9c8716945a7e3f3bc0502 | a+b+c=3 | VERIFIED
- 874cc4348921de52484187fda152c61c | \frac{1}{2+a^2+b^2}+\frac{1}{2+b^2+c^2}+\frac{1}{2+c^2+a^2}\leqslant\frac{3}{4} | READ
## LX 5
- 802c85e2fc61bf5e479543f5bde7c591 | \alpha, \beta | VERIFIED
- 3cf4a79a4535cfc8292e341b0f76aada | \left ( \alpha + 2 \right ) \left ( \beta + 2 \right ) = 8 | VERIFIED
- e7d310d7c2ab393866f1568e8a803eb6 | \Pi=\alpha\beta+2\sqrt{\alpha^2+\beta^2+8-\sqrt{2(\alpha^2+4)(\beta^2+4)}} | READ
- aa88c580f7bb1d49c9e28fe153d9839d | 1, 2, . . . , 10 | VERIFIED
- fe95ae6060618172311e1c8b16995d1c | 1, 3, 5, 4, 6, 7, 8, 9, 10,2 | VERIFIED
- c4ca4238a0b923820dcc509a6f75849b | 1 | VERIFIED
- a87ff679a2f3e71d9181a67b7542122c | 4 | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- f10bc3c94b77e1d6b9f98106daf335c1 | x,y | VERIFIED
- ba48273974406b9cd44b14f463f1edf0 | \sqrt{n}+\sqrt{n+1}<\sqrt{x}+\sqrt{y}<\sqrt{4n+2} | READ
- cb08ca4a7bb5f9683c19133a84872ca7 | ABCD | VERIFIED
- 17a420b06b8283c59f9d2fa6dc5826cc | \angle DAB + \angle ABC = 120^{\circ} | VERIFIED
- ecd4d2b213709dcc0b290fc7bdac6796 | ACE, \ BDF, \ CDG, | VERIFIED
- 9e4f26770c6790bf9928de7638130d79 | E,F,G | VERIFIED
- ca11a02be68e153e44cac52ad74284b2 | AC,BD,CD | VERIFIED
- 0c6ed112a9eb109891082295b6e83622 | AB. | VERIFIED
## LX 6
- 2237cb8311a5112741c0d35ae8e56656 | ABC ( AB=AC) | VERIFIED
- 9efe378b6b25f199db311a009051234b | D,E | VERIFIED
- 1c82f1f08f1e0404dda6a37e41292e65 | AB,AC | VERIFIED
- 0c349a59b6070c0834d964b4bda35c7a | AD=CE | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- 4170acd6af571e8d0d59fdad999cc605 | CD | VERIFIED
- 8d9c307cb7f3c4a32822a51922d1ceaa | N | VERIFIED
- ea8a1a99f6c94c275a58dcd78f418c1f | AE | VERIFIED
- 615527b14b2fbd51151e9cab86d1b1ad | MN\perp BC | VERIFIED
- 8ce4b16b22b58894aa86c421e8759df3 | k | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 7b6901e43ddfbf3a929c938a5d7bd635 | n2^k-7 | READ
- 6b5249037f93c505fa25e29513829294 | x,y,z>0 | READ
- dd642e48cb7ab5408035078ebde72a82 | x+y+z=xy+yz+zx | READ
- 4427257256beb581d91d104de2b6efe9 | \mathcal{F}=\frac{xy}{x+y}+\frac{yz}{z+y}+\frac{zx}{z+x}>1 | READ
- 34a1daa525357407b6d649a9abf72941 | \mathcal{F}. | VERIFIED
## LX 8
- 3eb75e1f19f25102856eb4fd0c90e195 | a^3+b^5+c^7+d^{11}=e^{13} | READ
- bab07a8d585ac51c785590b1f383de3a | (A, B) | VERIFIED
- 3e455472f31a889a6b9ab7084cbd1798 | A, B | VERIFIED
- fc43eb65c1975d3091a1f5c07589dc24 | \{1, 2, ... , 5\} | VERIFIED
- 1d692925920a6f5ff7d9b834b166debc | A\subseteq B | VERIFIED
- 07293031e4ec09f6cb4c67388e29f5ab | B\subseteq A. | VERIFIED
- 6f477c185aa844eb54d7fb16d1210f5a | A B C D E F | VERIFIED
- 44c29edb103a2872f519ad0c9a0fdaaa | P | VERIFIED
- 16aff38a3bb5aaa9b2fbcc286e79ffbd | PABC | VERIFIED
- b0740abd3646fdb8ccfd82e3baa2b840 | P D E F | VERIFIED
- 41158a3feb3dd76247a9fb35a93e8217 | PA = BC = PD = EF | VERIFIED
- e7c9f7031a9d64ec3e93fe44d2c159a9 | AB = PC = DE = PF. | VERIFIED
- 2db95e8e1a9267b7a1188556b2013b33 | l | VERIFIED
- 06fa567b72d78b7e3ea746973fbbd1d5 | AF | VERIFIED
- 5fe8be8142928742303689dc92c83c5a | PCD. | VERIFIED
- b69137a4d7f1bc5b9fa27e655151af34 | P. | VERIFIED
- e119038ee4ea86c884d21a6ac4d2ac66 | a,b,c\in\mathbb{R} | READ
- 1f0a63a52c3c83b38f07ba4eabbf534c | a+b+c=0. | READ
- f0eaf7ea82e15ae788fced3a77440b14 | a^2b^2+b^2c^2+c^2a^2+3\geq 6abc. | READ
## LX 11
- f45369d4a6858eb22149b47924e14eda | a^3+b^3+c^3=4abc | VERIFIED
- 54791e3bbf31efa2d5f911e611f1ff96 | a^2+b^2+c^2=ab+ac+bc+1 | VERIFIED
- ee6bae0eb4d3873772ede3c5b8c4351a | \left(\frac{a+b}{c}+\frac{a+c}{b}+\frac{b+c}{a}\right)-(ab+ac+bc). | READ
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- 0050aa3bcb229e22a16b2d17d6ef0eee | AB <AC | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- 4144e097d2fa7a491cec2a7a4322f2bc | AC | VERIFIED
- 1747c709fb4d1d1a52c9f424b3ccdf44 | AB = AE | VERIFIED
- e182ebbc166d73366e7986813a7fc5f1 | AD | VERIFIED
- 5dbc98dcc983a70728bd082d1a47546e | S | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- e1354cc842cc323c307b3424ed3dfa81 | A. | VERIFIED
- 800618943025315f869e4e1f09471012 | F | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 30f2a19aa72b7844b258670b0666f5f5 | F E | VERIFIED
- f28870bead41dfc864160bba3e66aa60 | (m, n, p), | VERIFIED
- 83878c91171338902e0fe0fb97a8c47a | p | VERIFIED
- af1f77c349275a5da6f2c89fe9196c4b | (m^3+n)(n^3+m)=p^3 | VERIFIED
- 2449942a550471d92ccd4bec88f74327 | A\triangle B | READ
- 7fc56270e7a70fa81a5935b72eacbe29 | A | VERIFIED
- 9d5ed678fe57bcca610140957afab571 | B | VERIFIED
- f420f82a3b4e4b29decc5a1a5b62764a | A\triangle B=(A\cup B)\setminus (A\cap B). | READ
- 693a3b974c23e87e8c941211cd45cfb8 | A_i | VERIFIED
- 865c0c0b4ab0e063e5caa3387c1a8741 | i | VERIFIED
- 5f1d66ac4ebcd3c91b5d87d98bf765b0 | \{1, 2, ... , 1000\}, | VERIFIED
- 52832033dc54763ebac404dd2e8bf9a3 | A_1\triangle (A_2\triangle (A_3\triangle ...\triangle (A_{999}\triangle A_{1000})...)). | READ

## TITLE 9: Mathematical Excalibur: Olympiad Corner | Canadian Mathematical Olympiad 2015
(typo «Ollympiad»)

## TITLE 10: Mathematical Olympiads 1997-1998: Problems and Solutions from Around the World
(the linked PDF is the 1997-1998 volume; see fix #10 evidence)

Title notes: #7 «Canada IMO Training: 2022 Winter Camp », #14 «Canada IMO Training: 2008 Winter Camp », #20 «UK Mathematical Olympiad for Girls - PAST PAPERS (2011 - 2023) » have trailing spaces. Practice tests #1–#6, #8, #11 are 107 chars (standard mo5 fix applies). No author names and no single-Latin-letter starts in titles 0–24. #16 title contains "CHATGPT" — genuine news content, not an AI artifact. No AI artifacts (contentReference, oaicite, nnn, "As an AI") found in 0–24.

## DEAD 14
All 14 Google Drive links (the only content: handouts, Buffet Contest, Mock Olympiad of the 2008 Winter Camp) return 404 "<title>Page Not Found" (curl, all 14 checked). No replacement found.

## LINKS 7 (not DEAD)
#7 has 104 Drive links: the 11 links of the 2022 Winter Camp section (the subject of the title) are alive (200; e.g. "PreCampProblems.pdf", "NT_Dani.pdf", "MockProblems.pdf", "RandomWalks_Edgar.pdf"), but all 93 links of the 2009–2021 sections return 404 "Page Not Found". Suggest deleting the 2021…2009 sections (or the whole post if only complete archives are wanted). Also: the "2018 Winter Camp" section is a verbatim copy of "2019 Winter Camp" (same 11 Drive file ids, same handout authors) — a copy error, now moot since both are dead.

## LINKS 23 (not DEAD)
143 exam/solution links: 98 → 200 (application/pdf), 45 → 404. All 45 dead ones are the English exam PDFs of 1997–2017 (".../Exam/english<Round><Year>.pdf"); the German version at the same path ".../Exam/german<Round><Year>.pdf" exists for all 45 (200, application/pdf) — fixes above. The new official archive https://imosuisse.github.io/exams/ (linked from https://mathematical.olympiad.ch/de/alte-pruefungen, "Archive of the Swiss Mathematical Olympiad") shows that no English version exists for those years (e.g. Selection 2017: en "--", de, fr only), so German is the best verified replacement.

## LINKS 12 / 21
matholympiad.org.bd/questions/* → 404 for all 20 years (site re-built). Verified replacements: the official Drive folders (fixes for #12 above). The "(1)", "(3)" file counts after each year refer to the old site and no longer match the Drive folders (e.g. BdMO 2004 folder has 6 items) — consider removing them.

## DUP 12 21
Same content: both posts are the same list of 20 links matholympiad.org.bd/questions/3-bdmo-2004 … 24-bdmo-2023 with identical "(1)/(3)" counts and the same Bangladesh MO logo. KEEP 12 (2023-12-17; compact 4-per-row layout, one <!--more-->), DELETE 21 (2023-12-07; same links one-per-line, two <!--more--> markers, nothing extra). If #21 is kept instead, apply the same Drive-folder replacements to it.

No other DUPs: #1–#6, #8, #11 (tests 46, 44, 43, 42, 41, 40, 38, 36) have no other post with the same test number or the same distinctive latexrender formulas in any batch; #9 (CMO 2015 Olympiad Corner) vs #27 (list of all Excalibur issues) is topic overlap only; #17 vs mo3 «Baltic Way … (1990 - 2023)» uses a different resource (Tartu archive vs AoPS); #19 (Drive "APMO (1989 - 2023).pdf") vs mo3 «APMO … (AoPS) 1989 - 2024» (Drive "APMO_merged.pdf") and mo4/mo5 (apmo-official.org links) are different files; #23 vs mo1 «Swiss Mathematical Olympiad — All Years Papers» (that one only has 2025–2026 links); #22 vs mo5 «Preview of IMO 2024» (YouTube video only); #24 (a tweet) vs #22 — topic only.

## UNVERIFIED
- #20: all 26 ukmt.org.uk PDFs → 403, but https://ukmt.org.uk/ itself also returns 403 ("403 - Forbidden", nginx/SiteGround CDN) to our honest UA → bot block, not proven dead.
- #13 (c3234), #15 (c3229_iberoamerican), #17 (c3231_baltic_way): AoPS returns 403 even for the home page (bot block). Wayback availability: c3229 and c3231 archived with status 200 in Sept/Oct 2025; c3234 has no snapshot. Not proven dead.
- #0: the post gives no source link and no solution; the answer (perimeter 12037, computed) is not stated, so nothing to verify beyond the 120° fix.
- #18 and #19: Drive files are public (200: "Francophone.pdf", "APMO (1989 - 2023).pdf"); content of the PDFs not checked page by page.

## IMG 0
The image is the logo of the Dutch *physics* olympiad ("NATUURKUNDE OLYMPIADE JUNIOR"), not of the mathematics olympiad (nl.wikipedia "Natuurkunde" raw: "'''Natuurkunde''' of '''fysica''' is de [[wetenschap]] …"). Suggest replacing or removing it.

## IMG 10
The cover image carries a hand-added caption "1996 - 1997", but the linked book is the 1997-1998 volume (pdfinfo Title "Mathematical Olympiads 1997-1998: Problems and Solutions from Around the World"). Replace the caption/image.

## IMG2TEX
- 9: Πρόβλημα 1. Έστω \(\mathbb{N}=\{1,2,3,\ldots\}\) το σύνολο των θετικών ακεραίων. Να βρεθούν όλες οι συναρτήσεις \(f\), ορισμένες στο \(\mathbb{N}\) και με τιμές στο \(\mathbb{N}\), τέτοιες ώστε \((n-1)^2\lt f(n)f(f(n))\lt n^2+n\) για κάθε θετικό ακέραιο \(n\). Πρόβλημα 2. Έστω \(ABC\) οξυγώνιο τρίγωνο με ύψη \(AD\), \(BE\) και \(CF\), και έστω \(H\) το ορθόκεντρο, δηλαδή το σημείο τομής των υψών. Να αποδειχθεί ότι \(\dfrac{AB\cdot AC+BC\cdot BA+CA\cdot CB}{AH\cdot AD+BH\cdot BE+CH\cdot CF}\le 2\). Πρόβλημα 3. Σε ένα τετραγωνικό πλέγμα \((4n+2)\times(4n+2)\) μια χελώνα μπορεί να μετακινείται μεταξύ τετραγώνων που έχουν κοινή πλευρά. Η χελώνα ξεκινά από ένα γωνιακό τετράγωνο, μπαίνει σε κάθε τετράγωνο ακριβώς μία φορά και τελειώνει στο τετράγωνο από το οποίο ξεκίνησε. Συναρτήσει του \(n\), ποιος είναι ο μεγαλύτερος θετικός ακέραιος \(k\) για τον οποίο υπάρχει οπωσδήποτε μια γραμμή ή μια στήλη στην οποία η χελώνα έχει μπει τουλάχιστον \(k\) διαφορετικές φορές; Πρόβλημα 4. Έστω \(ABC\) οξυγώνιο τρίγωνο με περίκεντρο \(O\). Έστω \(\Gamma\) κύκλος με κέντρο πάνω στο ύψος από το \(A\) του \(ABC\), που διέρχεται από την κορυφή \(A\) και από σημεία \(P\) και \(Q\) των πλευρών \(AB\) και \(AC\). Υποθέτουμε ότι \(BP\cdot CQ=AP\cdot AQ\). Να αποδειχθεί ότι ο \(\Gamma\) εφάπτεται στον περιγεγραμμένο κύκλο του τριγώνου \(BOC\). Πρόβλημα 5. Έστω \(p\) πρώτος αριθμός για τον οποίο και ο \((p-1)/2\) είναι πρώτος, και έστω \(a,b,c\) ακέραιοι που δεν διαιρούνται με τον \(p\). Να αποδειχθεί ότι υπάρχουν το πολύ \(1+\sqrt{2p}\) θετικοί ακέραιοι \(n\) με \(n\lt p\) τέτοιοι ώστε ο \(p\) να διαιρεί τον \(a^n+b^n+c^n\).
  (Read from the two Excalibur images of the post; the notation note "If V and W are two points, then VW denotes the line segment … as well as its length" is also in the image.)

## DESC
- 0: Πρόβλημα από την Ολλανδική Μαθηματική Ολυμπιάδα Εφήβων 2008: εξάγωνο με όλες τις γωνίες ίσες, γνωστές τέσσερις διαδοχικές πλευρές και ζητούμενη την περίμετρο.
- 1: Το 46ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με σύστημα εξισώσεων, αθροίσματα ακεραίων, σκακιέρα 29×29 και εγγράψιμο τετράπλευρο.
- 2: Το 44ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με μεταθέσεις, ρητούς αριθμούς, ανισότητα μερικών αθροισμάτων και γλώσσες συνέδρων.
- 3: Το 43ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με άθροισμα γινομένων κλασμάτων, παραλληλόγραμμο σε τετράγωνο, τόξα κύκλου και εκθετική εξίσωση.
- 4: Το 42ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με έγκεντρο τριγώνου, σύνολα διαφορών, βάρδιες γιατρού και ανισότητα με a+b+c=3.
- 5: Το 41ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με παράσταση με ρίζες, σταθερά σημεία μεταθέσεων, ανισότητα ριζών και συνευθειακά σημεία.
- 6: Το 40ό τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με καθετότητα σε ισοσκελές τρίγωνο, μοτίβα αλήθειας και ψέματος, τέλεια τετράγωνα και ανισότητα.
- 7: Φυλλάδια και διαγωνίσματα (Buffet Contest, Mock Olympiad) από τα χειμερινά camp της Καναδικής ομάδας IMO, από το 2009 έως το 2022.
- 8: Το 38ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με διοφαντική εξίσωση, τριψήφιους αριθμούς, ζεύγη υποσυνόλων, εξάγωνο και ανισότητα.
- 9: Τα πέντε προβλήματα της Καναδικής Μαθηματικής Ολυμπιάδας 2015, όπως δημοσιεύτηκαν στη στήλη Olympiad Corner του περιοδικού Mathematical Excalibur.
- 10: Το βιβλίο Mathematical Olympiads 1997-1998 με λύσεις προβλημάτων από 34 εθνικούς και περιφερειακούς διαγωνισμούς και επιλεγμένα προβλήματα του 1998.
- 11: Το 36ο τεστ εξάσκησης για τον «Αρχιμήδη» των μικρών, με τιμή παράστασης, καθετότητα σε τρίγωνο, τριάδες με πρώτο αριθμό και συμμετρική διαφορά συνόλων.
- 12: Σύνδεσμοι προς τα θέματα της Μαθηματικής Ολυμπιάδας του Μπαγκλαντές (BdMO) για κάθε έτος από το 2004 έως το 2023.
- 13: Σύνδεσμος προς τη συλλογή του AoPS με όλα τα προβλήματα και τις λύσεις της Μαθηματικής Ολυμπιάδας Cono Sur από το 1989 έως το 2023.
- 14: Φυλλάδια, Buffet Contest και Mock Olympiad του χειμερινού camp 2008 της Καναδικής ομάδας για τη Διεθνή Μαθηματική Ολυμπιάδα.
- 15: Σύνδεσμος προς τη συλλογή του AoPS με όλα τα προβλήματα και τις λύσεις της Ιβηροαμερικανικής Μαθηματικής Ολυμπιάδας από το 1985 έως το 2023.
- 16: Η XTX Markets ανακοινώνει ταμείο 10 εκατ. δολαρίων (AI-MO Prize) για μοντέλο τεχνητής νοημοσύνης με επίδοση χρυσού μεταλλίου στη Διεθνή Ολυμπιάδα.
- 17: Σύνδεσμος προς τη συλλογή του AoPS με όλα τα προβλήματα και τις λύσεις του διαγωνισμού Baltic Way από το 1990 έως το 2023.
- 18: Ένα αρχείο pdf με όλα τα προβλήματα της Γαλλόφωνης Μαθηματικής Ολυμπιάδας (Olympiade Francophone de Mathématiques) από το 2020 έως το 2023.
- 19: Ένα αρχείο pdf με όλα τα προβλήματα της Μαθηματικής Ολυμπιάδας Ασίας-Ειρηνικού (APMO) από το 1989 έως το 2023.
- 20: Θέματα και λύσεις της Βρετανικής Μαθηματικής Ολυμπιάδας Κοριτσιών (UK Mathematical Olympiad for Girls) για τα έτη 2011 έως 2023.
- 21: Σύνδεσμοι προς τα παλαιά θέματα της Μαθηματικής Ολυμπιάδας του Μπαγκλαντές (BdMO), ένα έτος ανά γραμμή, από το 2004 έως το 2023.
- 22: Πληροφορίες για την 65η Διεθνή Μαθηματική Ολυμπιάδα (IMO 2024) στο Μπαθ: χώρος, προθεσμίες, διαδικασία του διαγωνισμού και πρόγραμμα.
- 23: Θέματα και λύσεις της Ελβετικής Μαθηματικής Ολυμπιάδας ανά γύρο (προκριματικός, τελικός, επιλογή) από το 1997 έως το 2023.
- 24: Ανάρτηση της IMO 2024 στο X με βίντεο για την 65η Διεθνή Μαθηματική Ολυμπιάδα, που επιστρέφει στο Ηνωμένο Βασίλειο το 2024.
