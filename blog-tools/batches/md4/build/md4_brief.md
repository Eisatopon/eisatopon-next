# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md4)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md4_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md4/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md4<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md4 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md4_rep_<G>.md):

## <index> — short title
OLD:
```
<exact substring>
```
NEW:
```
<replacement>
```
Evidence: <computation output, quoted source line>

Then "## UNVERIFIED", "## DRAFT <index>", "## DEAD <index>", "## DUP a b", "## TITLE <index>: <new title>", "## IMG <index>", "## DESC" sections as needed. Your final message: just the report path and counts.

Extra for md4: fourth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 10/2024–3/2025. MANY posts are short: a title «🏅 Διαγωνισμοί: …» plus ONE IMAGE that holds the whole problem (images in /tmp/claude-0/s/436192197584/md4i/<index>_<n>.jpg; look at every one). For each such post: (1) read the problem from the image, (2) solve it with python, (3) write "## IMG <index>" with a Greek LaTeX transcription of the statement (and answer choices) to be added under the image — the transcription must match the image exactly, do not "improve" the problem; if the image itself contains an error or is unreadable → DRAFT. Other posts: PDF books/compendia on Google Drive (#16, #20, #28, #29, #30, …), ΕΜΕ/local contests (Θαλής 2022 συμπληρωματικός #33/#34, Θαλής 2024 #18/#19/#38, Πυθαγόρας #12, Καραθεοδωρή #17, Υπατία #37, Βοιωτικός #36, Κύπρος επαρχιακός #24, ΕΜΕ τοπικοί #32), archives (HMMT #5, AMC/AIME/USAMO #7, Italian Esame di Stato #9), YouTube video list (#49). Already reviewed batches (md1–md3, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main link / deleted Drive file, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP".

MATH: re-solve EVERY problem with python and compare with any answer given.
LINKS: check EVERY Google Drive file: curl -sL -A "eisatopon-image-research/1.0" -o /dev/null -w '%{http_code}' "https://drive.google.com/file/d/<id>/view" (404 or a "file does not exist"/access-request page = dead; check the HTML title). YouTube: https://www.youtube.com/oembed?url=<video url>&format=json (404/401 = gone). AoPS 403 = bot block (not dead). mathematica.gr links: just keep. Check other links with curl.
FACTS: ΕΜΕ contests — dates, ordinal numbers (85ος Θαλής = 2024–25, 83ος = 2022–23), names; check against hms.gr pages or the post's own PDFs.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE-quality one): compare each archive/book post with similar posts in other batches (grep titles in batches/*/*.json and */new-content.json: HMMT vs md1#12, AMC compendium, Contest Problem Book, Kangaroo compendium, Θαλής 2022/2024 posts); every problem post vs other batches (grep its numbers). The similarity tool flagged #18 and #30 against many posts — that is shared boilerplate, ignore unless the content really matches.
Titles: titles like «🏅 Διαγωνισμοί: Last digit», «(x,y)=?», «Eisatopon Math Ld», «Μέτρο 1», «30 Νοεμβρίου 2023» are uninformative → propose a short descriptive Greek title from the problem. Fix Latin letters in Greek words (#19 «O Θαλής» with Latin O; #14 «Οκιμασία» → «Δοκιμασία»). ≤100 chars; no single Latin letter word at start; no author names.
Images: in /tmp/claude-0/s/436192197584/md4i/ as <index>_<n>.jpg (contact sheets md4s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
