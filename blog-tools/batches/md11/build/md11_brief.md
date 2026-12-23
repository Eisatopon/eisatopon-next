# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md11)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md11_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md11/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md11<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md11 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md11_rep_<G>.md):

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

Extra for md11: eleventh batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 11/2022–3/2023. Short posts «🏅 Διαγωνισμοί: …» etc. with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md11i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (image error/unreadable → DRAFT). mathematica.gr latexrender images (file name = md5 of the LaTeX; verify with hashlib.md5) → MathJax via OLD/NEW (say hash-verified or read). Archives: HK Kangaroo #1, Kangaroo 2009–2022 #2 (matematica.pt), Australian AMC 2018/2019/2020 #13/#10/#3 (intereseducation.com), Canadian Math Challengers #5, Columbus State #38, Stanford #40, Berkeley Math Circle #37, ARML #35, Putnam #49, ITYM #48; books #6; ΕΜΕ: Πυθαγόρας 5ος (#8, #16, #18), Επιτυχόντες (#23, #24 — same title, compare), Πρότυπα Γυμνάσια (#12), Μαγνησία (#27), Κεντρική Μακεδονία μαθήματα (#34); news SEEMOUS 2023 ΕΚΠΑ (#4: verify with official results). Already reviewed batches (md1–md10, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for named contests check the statement against the official source.
LINKS: checker found: #3 (5/5), #10 (5/5), #13 (11/11) intereseducation.com download links 404 → find the files at a new official location (Australian Maths Trust) only if verifiable, else DEAD; #2 matematica.pt Kangaroo PDFs 2 soft-404 (check all its links); #5 egbc.ca 403 (bot block? Wayback); #34 Google Form 401 (old form; just a registration link → remove link). Check every Drive file (/view) and YouTube (oembed). Use "## RELINK <index>" ("OLDURL -> NEWURL", each NEW verified), "## DEADLINKS <index>", DEAD for gone main content.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): #10 vs md10#30 (both «AMC Past Papers 2019», similarity 1.00); #23 vs #24 (same title «Επιτυχόντες»); #35 ARML vs md10#13; #37 Berkeley vs md3#30; #40 Stanford vs md6#19; #49 Putnam vs md6#12; #2 Kangaroo vs md2/md6 Kangaroo posts; #8/#16/#18 Πυθαγόρας 5ος vs md8#15 and each other; every problem post vs other batches (grep its numbers). The tool flagged #36 against many posts — boilerplate, ignore unless content matches.
Titles: uninformative titles («🏅 Διαγωνισμοί: Εκτός έδρας», «13άρι», «Bold γραμμή», «BENJAMIN», «Διάφορα σχήματα», «Widgets and whoosit», «Άντε να βγει από εκεί») → propose a short descriptive Greek title from the problem; keep contest names. ≤100 chars; no single Latin letter word at start; no author names in titles (the label «Κώστας Δόρτσιος» is fine); no leading/double spaces (#1, #4 have leading spaces); #21 starts with «'Αθροισμα» (wrong accent) → «Άθροισμα».
Images: in /tmp/claude-0/s/436192197584/md11i/ as <index>_<n>.jpg (contact sheets md11s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
