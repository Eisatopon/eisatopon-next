# Fact-check brief (blog eisatopon.gr, label «Μαθηματικές Ολυμπιάδες», batch mo6)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/031302909318/scratchpad/mo6_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/mo6/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/031302909318/scratchpad, file names prefixed mo6<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error but cannot verify it, list it under "## UNVERIFIED", do not propose a fix.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/mo6 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/031302909318/scratchpad/mo6_rep_<G>.md):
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

Extra for mo6: sixth batch of label «Μαθηματικές Ολυμπιάδες» (50 posts, indices 0–49). Already reviewed: mo1–mo5 (same label), ta1–ta15, sy1–sy8, a*, st*, e*, c*, kb*, and others in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text). Grep them for the same content.

DUPLICATES — RULE: when two posts have the same problem/content, the one to delete is the WORSE in quality (less complete, no solution, broken formatting, fewer/garbled details), NOT simply the newer one. Report "## DUP <a> <b>" stating clearly "KEEP <x>, DELETE <y>" with a quality reason (and dates). Topic-only overlap (same contest but different text/resources) is not a DUP. Suspects from the shingle checker: #12 vs #21 (Bangladesh MO, r=1.00), #22 vs #26 (IMO 2024 website, r=0.93), #40 vs mo3#27 (EGMO past and future, r=0.81), #19 vs mo4#3 / mo5#40 (APMO all problems), #32 vs mo1#7 / mo3#26 (Irish compendium), #31 vs mo2/mo3 IMO compendium posts, #9 vs #27 (Mathematical Excalibur), #24 vs #22/#26/#44 (IMO 2024), #45 vs mo-batches (IMO 2023 problems in pdf), #7/#14 vs other "Canada IMO Training" posts in mo1–mo5, practice tests #1–#6,#8,#11,#34–#36,#39 vs the same test numbers elsewhere (grep "ΤΕΣΤ" in mo*/new-content.json), #47 Poland archive, #38 Austria, #28 Czech-Polish-Slovak, #23 Switzerland, #18 Francophone, #13 Cono Sur, #15 IbMO, #17 Baltic Way vs earlier batches (grep titles).

LINKS. Automated checker results (urllib; verify yourself with curl -L -A "eisatopon-image-research/1.0"; Drive files: check https://drive.google.com/file/d/<id>/view and look for "does not exist"/404; AoPS/UKMT 403 = bot block, not dead, unless curl proves otherwise):
- #7 (Canada IMO Training 2022 Winter Camp): ALL 93 Google Drive links → 404. #14 (2008 Winter Camp): all 14 Drive links → 404. If confirmed, the main content is dead → "## DEAD <index>".
- #12 and #21 (Bangladesh MO): 20 links matholympiad.org.bd/questions/... → 404. Check whether the site moved (curl the home page, find the new question archive path) and give verified replacements; otherwise judge if MAIN content is dead.
- #23 (Switzerland): 45 links mathematical.olympiad.ch/fileadmin/.../exams/... → 404. Look for the new archive location on mathematical.olympiad.ch (verified with curl, e.g. the exam archive page) and give verified replacements; else DEAD if main content.
- #20 (UK MOG): 26 ukmt.org.uk PDFs → 403 (probably bot block; verify a couple with curl).
- #43: embedded Drive file 1_s__kbCoe2H4GpAeIPrQp3tVuOdS4g1S → 401 (private?). Verify; if it is the main content and not public → DEAD.
- Others:
```
[2] 403  https://artofproblemsolving.com/community/c6h287200_arrangements
[13] 403  https://artofproblemsolving.com/community/c3234
[15] 403  https://artofproblemsolving.com/community/c3229_iberoamerican
[17] 403  https://artofproblemsolving.com/community/c3231_baltic_way
[30] 403  https://artofproblemsolving.com/community/c3174_hong_kong_contests
[33] 403  https://www.awesomemath.org/wp-pdf-files/math-reflections/mr-2019-02/mr_2_2019_polynomial_approximation_b.pdf
[34] <urlopen error [Errno 104] Connection reset by pee  https://mathematica.gr/forum/viewtopic.php?f=19&t=18520
[34] <urlopen error [Errno 104] Connection reset by pee  https://mathematica.gr/forum/viewtopic.php?f=109&t=43168
[34] <urlopen error [Errno 104] Connection reset by pee  https://mathematica.gr/forum/viewtopic.php?f=109&t=52712
[40] <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] ce  https://egmo2020.nl/
[40] 503  http://www.egmo2018.org/
[40] 500  https://www.egmo2017.ch/
[43] 401  https://drive.google.com/file/d/1_s__kbCoe2H4GpAeIPrQp3tVuOdS4g1S/preview
[43] 401  https://drive.google.com/file/d/1_s__kbCoe2H4GpAeIPrQp3tVuOdS4g1S/view
checked 826
```
- mathematica.gr latexrender images (posts #1–#6, #8, #11, #34–#36, #39): these load fine with curl -L (redirect to www). They are downloaded (by a background job, still running — about 3 per minute; wait/poll for your files, do NOT download them yourself, the site resets parallel connections) to /tmp/claude-0/s/031302909318/mo6i/lx/<index>_<md5>.png; full list (index url) in /tmp/claude-0/s/031302909318/mo6i/lx/list.txt in document order.
  KEY FACT: the file name hash is md5 of the exact LaTeX source of the formula (e.g. md5("1") = c4ca4238a0b923820dcc509a6f75849b, md5("a") = 0cc175b9c0f1b6a831c399e269772661). So you can VERIFY a transcription exactly: hashlib.md5(tex.encode()).hexdigest() == hash. Try plausible spacing variants (latexrender sources are usually typed with spaces as the forum user wrote them; try with/without spaces, \cdot vs \cdot, etc.). For each latexrender image give a line in a "## LX <index>" section: "- <md5> | <tex> | VERIFIED" (md5 matched) or "| READ" (read from the image, md5 not matched). These posts are mostly ONLY readable through these images, so for each such post the goal is a full replacement of every latexrender <img> by inline \( … \) (or display \[ … \]) math, in order. Never bare "<" inside math (use \lt). Also check the math of each test problem/solution where feasible (computation), as usual.

Titles over 100 chars: the practice tests are 106–107 chars; standard fix used in mo5: "Τεστ εξάσκησης για τη Μαθηματική Ολυμπιάδα «ΑΡΧΙΜΗΔΗΣ» των μικρών (κάτω των 15,5 ετών) - NNο ΤΕΣΤ" (I will apply it; no need to report). Other long titles: #38 107, #46 122 → propose ≤100-char titles in "## TITLE <index>: <new title>". Typos in titles: #9 «Ollympiad», #28 «ΑLL» (Greek Alpha), trailing spaces. Titles must not start with a single Latin letter word (regex ^\W*[a-zA-Z]\b). Note author names in titles (#37 Titu Andreescu, Zuming Feng; #42 Arthur Engel; #46 Γιώργος Τζαχρήστας) — propose titles without author names in "## TITLE".

Images: in /tmp/claude-0/s/031302909318/mo6i/ as <index>_<n>.jpg (contact sheets mo6s*.jpg in /tmp/claude-0/s/031302909318/). #46 images from ma8imatikos.gr failed to decode (check with curl -L whether they are real images; external images are the user's responsibility — just note). If a post's problem is only in an image (not latexrender), give an IMG2TEX line (single "## IMG2TEX" section, "- <index>: <Greek statement with \( \) math>", never bare "<" in math, use \lt). Wrong math in images → "## IMG <index>". "## DESC" section: per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>". #16 (XTX Markets AI fund news): check the facts against the post's own source link only.
