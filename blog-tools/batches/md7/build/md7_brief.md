# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md7)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md7_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md7/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md7<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md7 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md7_rep_<G>.md):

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

Extra for md7: seventh batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 12/2023–3/2024. Many short posts «🏅 Διαγωνισμοί: …» / «Problem of the Week: …» with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md7i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (image error/unreadable → DRAFT). Other posts: KöMaL problem archives by year (#3, #19, #21–#25, #33, #35 — check each links to the right year and works), In The World Of Mathematics journal (#26), UKMT POTW 55 (#27), ΕΜΕ: Ευκλείδης 2024 winners (#28), Ευκλείδης 2024 θέματα (#32), Πυθαγόρας 6ος 2024 (#16), Αρχιμήδης practice tests (#38, #39), Β΄ Γυμνασίου syllabus (#14); archives RMM 2008–2024 (#31), Mathematical Reflections (#37), Schweitzer 1987–2023 (#40), Baltic Way (#41), NMC 1987–2011 (#44), CHMMC 2010–2022 (#49); Cyprus ΚΜΕ (#47, #48); a lecture video (#46); «Διαγωνισμός μαθηματικών EISATOPON» (#2: check what it is). Already reviewed batches (md1–md6, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for named contests check the statement against the official source.
LINKS: checker found: #26 19 Google Drive links 404 (drive.google.com/open?id=… — check each with https://drive.google.com/file/d/<id>/view; if the journal's files are mostly gone → DEAD), #16 and #32 old hms.gr/sites/default/files/subsites/competitions/2024/… PDFs 404 (ΕΜΕ moved its files to hms.gr/wp-content/uploads/… — find the new ones on hms.gr pages), #37 awesomemath 403 and #41 AoPS 403 = likely bot blocks (check via archive.org/wayback/available). For moved files use "## RELINK <index>" with lines "OLDURL -> NEWURL" (each NEW verified 200 + right content type); unmappable links "## DEADLINKS <index>" (one per line); main content gone → DEAD. Check every Drive file (/view), YouTube (oembed), other links with curl.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): #31 RMM vs md1#33 (batches/md1) and mo* RMM posts; #40 Schweitzer vs md1#8 (book) and mo*; #41 Baltic Way, #44 NMC, #49 CHMMC vs md6#32 / other batches; KöMaL posts vs each other and other batches (same year twice?); #38/#39 vs other Αρχιμήδης test posts (mo* batches, «Τεστ εξάσκησης»); every problem post vs other batches (grep its numbers).
Titles: uninformative titles («🏅 Διαγωνισμοί: abcd», «Οκτώ κύβοι», «Γραφική παράσταση», «Διαδοχικοί θετικοί», English «Problem of the Week: …») → propose a short descriptive title (Greek) from the problem; keep contest names. ≤100 chars; no single Latin letter word at start (#48 starts with Latin «H» → Greek «Η»); no author names in titles (#46 «Paul Zeitz - Lecture…» → remove the name).
Images: in /tmp/claude-0/s/436192197584/md7i/ as <index>_<n>.jpg (contact sheets md7s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
