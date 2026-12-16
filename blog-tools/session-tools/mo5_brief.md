# Fact-check brief (blog eisatopon.gr, label «Μαθηματικές Ολυμπιάδες», batch mo5)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/031302909318/scratchpad/mo5_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/mo5/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/031302909318/scratchpad, file names prefixed mo5<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error but cannot verify it, list it under "## UNVERIFIED", do not propose a fix.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/mo5 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/031302909318/scratchpad/mo5_rep_<G>.md):
First a short paragraph listing what you verified and how. Then for each fix:

## <index> — short title
OLD:
```
<exact substring>
```
NEW:
```
<replacement>
```
Evidence: <computation output or Wikipedia quote>

Then "## UNVERIFIED", "## DRAFT <index>", "## DUP a b" sections as needed. Your final message: just the report path and counts.

Extra for mo5: fifth batch of label «Μαθηματικές Ολυμπιάδες» (50 posts, indices 0–49). Already reviewed: mo1–mo4 (same label), ta1–ta15, sy1–sy8, a*, st*, e*, c*, and others in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text). Grep them for the same content.

DUPLICATES — NEW RULE: when two posts have the same problem/content, the one to delete is the WORSE in quality (less complete, no solution, broken formatting, fewer/garbled details), NOT simply the newer one. Report "## DUP <a> <b>" stating clearly "KEEP <x>, DELETE <y>" with a quality reason (and dates). Topic-only overlap (same contest but different text/resources) is not a DUP. Likely suspects: #12 vs #33 (both «IMO 2021, Problem 2»), #15/#16/#25 (Balkan MO 2024), #3 vs mo4#4 (USAMO), #6/#7/#8/#20 vs others (Gillis #8 vs #20), #28 vs mo4#17 (Top 10 Country by IMO gold – same video/post?), #31 vs mo2#49 (IMO 1959–2000 book), #40 vs mo4#3 (APMO, r=0.81), #41 vs #47 (Archimedes juniors practice tests; #47 r=1.00 with e4#18 «x^(yˣ)=y^(xʸ)»), #48 vs mo3#31 (Estonian, r=0.96), #22 vs mo2#22 (UKMT – different contests?), #45/#46 (Tournament of Towns, different volumes), #37 vs mo3#1 (Archimedes 2024 vs 2025 – different), #10 vs mo3#24 (JBMO compendium/book), #44 vs #36 (Indian olympiads).

Many posts here are link/archive/book/video posts (e.g. series "Romanian Mathematical Olympiad RMC <year>", "Junior Balkan MO <year> [Shortlists & Solutions]"). For these check that the MAIN link(s)/embedded documents are alive (curl with -A "eisatopon-image-research/1.0", follow redirects; a PDF link returning HTML is dead; retry after a pause for rate limits; SSL errors: retry with curl, never disable verification – if curl also fails TLS, report UNVERIFIED). Embedded Google Drive/Docs iframes: check the file id via https://drive.google.com/file/d/<id>/view (200 and not "not found"). Automated checker failures (verify yourself; mathematica.gr resets connections to bots → UNVERIFIED, not DEAD; but posts whose math is ONLY hot-linked mathematica.gr latexrender images (#41, #47 etc.) are unreadable if those images fail – check a few with curl and, if they fail, give an IMG2TEX-style full LaTeX rewrite only if you can get the exact text from a verifiable source; otherwise report UNVERIFIED):
```
[2] 403  https://www.nytimes.com/2024/01/17/science/ai-computers-mathematics-olympiad.html
[4] 403  https://www.math.hkust.edu.hk/~makyli/2731/2016-2017Fa/Li,Math%20Problem%20Book%20I_20160826.pdf
[15] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/viewtopic.php?f=58&t=75802&sid=a5cf495b573f8b46c675eb003bb0a15e
[16] 403  https://artofproblemsolving.com/downloads/printable_post_collections/3815407
[20] 403  https://artofproblemsolving.com/downloads/printable_post_collections/3677058
[20] 403  https://artofproblemsolving.com/downloads/printable_post_collections/3525428
[22] 403  https://ukmt.org.uk/wp-content/uploads/2024/03/Hamilton-Mathematical-Olympiad-2024-Question-Paper-1.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2024/03/Hamilton-Solutions-2024.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton_2023_Paper.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton-2023-Solutions.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton_2022_Paper.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton_2022_Solutions.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton-2021-paper.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton_2021_solutions.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton_2020_paper.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/Hamilton_2020_solutions.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2019-q.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2019-s.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2018-q.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2018-s.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2017-q.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2017-s.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2016-q.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2016-s.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2015-q.pdf
[22] 403  https://ukmt.org.uk/wp-content/uploads/2023/08/hamilton-2015-s.pdf
[24] 403  https://artofproblemsolving.com/community/c3785855_2024_usajmo
[26] 403  https://artofproblemsolving.com/community/c3781759_2024_australian_mathematical_olympiad
[27] 403  https://artofproblemsolving.com/community/c3776691_2024_canada_national_olympiad
[34] 403  https://artofproblemsolving.com/wiki/index.php/2023_USAMO_Problems
[37] 404  http://www.hms.gr/sites/default/files/subsites/competitions/2024/2024_LYSEIS_GYMNASIOY_ARXIMHDH_SITE.pdf
[37] 404  http://www.hms.gr/sites/default/files/subsites/competitions/2024/2024_LYSEIS_LYKEIOY_ARXIMHDH_SITE.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2023_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2022_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2021_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2020_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2019_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2018_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2017_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2016_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2015_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2014_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2013_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2012_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2011_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2010_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2009_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2008_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2007_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2006_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2005_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2004_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2003_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2002_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2001_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo2000_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1999_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1998_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1997_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1996_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1995_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1994_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1993_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1992_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1991_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1990_prb.pdf
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://www.apmo-official.org/static/problems/apmo1989_prb.pdf
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7a3ebad56757b60183eba69295725ab0.png
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c750f7ec48d39867815371ab3001877c.png
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8b796346550c9800a473d713620eac24.png
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eaab1a933e56845c43ed68480044e405.png
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/125d5ecfe228474b6ca66ea61f5026fc.png
[41] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0cc175b9c0f1b6a831c399e269772661.png
[41, 47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/app.php/tag/%25CE%25A4%25CE%25B5%25CF%2583%25CF%2584-%25CE%2595%25CE%25BE%25CE%25AC%25CF%2583%25C
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2023/10/rmo-combined.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2023/11/NonKV-or-Non-JNV.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2023/10/KVJNV_Bilingual.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2023/11/KV-n-JNV.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2022/12/IOQM_22_finalversion_for_publish.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2023/01/INMO23_qp.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2023/03/solutions.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2022/07/IOQM2021_partA_final.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2022/07/IOQM-Part-A-answer-key-.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2022/07/Part_B_2022_Solutions_revised.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2021/03/IOQM-question-paper.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2021/03/IOQM2021Anskey.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2021/03/INMO21FINAL.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2021/04/INMO_2021_solutions.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2019/08/PRMO-2019-Question-Paper.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2019/08/PRMO-2019-ans-key-19.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2019/10/rmoengfirst2019.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2019/10/rmosolutions2019.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2020/04/inmo-20-QP-4_0.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2020/02/sol-inmo-20.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2018/08/PRMO18_Question_Paper.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/answer-key-to-prmo-2018/
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2018/05/solutions-KL-TN-18.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2019/02/Inmo-2019-Solutions.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2017/08/prmo2017.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/key-for-prmo-2017/
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/08/sample-prmo-questions.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/08/sample-OMR-sheet-marking.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2017/10/rmo2017.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2017/10/sol-crmo-20171.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2017/01/inmo2017.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2017/01/sol-inmo_17.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/QPcrmo-16_1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/1sol.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/INMO-2016-English-Version.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/INMO-2016-hindi-version.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-inmo16.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/QPcrmo-16_2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/2sol.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/QPcrmo-16_3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/3sol.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/crmo-16_4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/11/4sol.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/prermo2015-1-a.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/prermo2015-1-b.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-15-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo15-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmosol-15.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-15-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo15-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-15-3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo15-3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-15-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo15-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-15-5.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo15-5.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/prermo2014.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2022/05/sol_crmo_14_1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo-14-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2014.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-14-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo-14-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-14-3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo-14-3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-14-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo-14-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-14-5.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/sol-crmo-14-5.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/prermo2013.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-paper-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-solutions-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo2013-solutions.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-paper-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-solutions-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-paper-3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-paper-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmo-2013-solutions-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2013-mumbai-region.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/solutions-to-rmo-2013-mumbai-region.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/prermo2012.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmosol-12-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2012.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmosol-12-2.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmosol-12-3.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/crmosol-12-4.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2012-mumbai-region.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2011-solutions.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-sol-2011.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2010.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/wp-content/uploads/2022/12/INMO2010.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2009.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2009-1.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2008.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2008.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2007.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2007.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2006.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2006.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2005.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2005.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-2004.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2004.pdf
[44] 503  http://158.144.44.253/olympiads/wp-content/uploads/2016/09/rmo-sol-2003.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2003.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-sol-2002.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-2002.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo2001.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-sol-2001.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/rmo-sol-2000.pdf
[44] 404  https://olympiads.hbcse.tifr.res.in/olympiads/wp-content/uploads/2016/09/inmo-sol-2000.pdf
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/20b7f883d7d525ee92e6eb9f17942e78.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ac665bf58e0f630116f0f1c1724ea76c.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d97543d6d162039158e808a7674fa906.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c45f80c650c95d1b2dc2b9115fe543b.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/943afaf25ac17fe7bc39fdaae916e3a4.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/025b3f94d79319f2067156076bf05243.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/78b70da0fb6369f45abaccaaef4cabe9.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4675773653557201b63811ae89973c60.png
[47] <urlopen error [Errno 104] Connection reset by pee  https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2204c2b4d60ae2fd5279ec54cfaed2a4.png
checked 270
```
Dead MAIN content → "## DEAD <index>" with reason. Dead secondary link → OLD/NEW removing the anchor (keep text), or a verified live replacement URL of the same document (Evidence; e.g. hms.gr PDFs may have moved to www.hms.gr/... new paths; HBCSE files moved).

Posts with problems (#1, #12, #17, #19, #23, #29, #33, #35, #39 etc.): verify every stated answer/claim and every solution step by computation (python/sympy). Contest statements: verify only via a verifiable source (Wikipedia raw; official PDFs if reachable); else UNVERIFIED. Titles over 100 chars (#11 101, #21 101, #41 107, #44 113, #47 107) – propose ≤100-char titles in "## TITLE <index>: <new title>"; title typos (#25 «41th» → 41st; trailing spaces). Titles must not start with a single Latin letter word (#2 "A.I.’s …" matches ^\W*[a-zA-Z]\b – propose a fix). Note author names in titles (#49 Maria Nogin).

Images: in /tmp/claude-0/s/031302909318/mo5i/ as <index>_<n>.jpg. If a post's problem is only in an image, give an IMG2TEX line (single "## IMG2TEX" section, "- <index>: <Greek statement with \( \) math>", never bare "<" in math, use \lt). Wrong math in images → "## IMG <index>". "## DESC" section: per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
