# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md5)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md5_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md5/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md5<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md5 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md5_rep_<G>.md):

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

Extra for md5: fifth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 7/2024–10/2024. Many short posts «🏅 Διαγωνισμοί: …» / «🧮 Άλγεβρα: …» with ONE IMAGE that holds the whole problem (images in /tmp/claude-0/s/436192197584/md5i/<index>_<n>.jpg; look at every one): read it, solve it with python, and give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (if the image has an error or is unreadable → DRAFT). Other posts: big past-paper archives (UNG #6, Mathex Auckland #20, UNM-PNM #27, St. Cloud #32, IMC 2024 #38, Snow College #40, USAMTS #42, CME/CEMC Waterloo #44, South Carolina #45, UKMT #48, Canguro #49, Kangourou #1, FFJM #19), YouTube lists (#3), Putnam/CSAT problems (#7, #17, #43, #46), news (#26 ΕΚΠΑ students' medals). Already reviewed batches (md1–md4, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for Putnam/CSAT/IMC check the statement against the official source (kskedlaya.org/putnam-archive, imc-math.org.uk).
LINKS (most important in this batch): the link checker found mass 404s: #44 has ~677 dead CEMC links (cemc.uwaterloo.ca/contests/past_contests/<year>/<file>.pdf), #32 has 39 dead St. Cloud links (stcloudstate.edu/mathstat/_files/documents/...), #19 the FFJM archive page is 404, #38 a few 404 at imc-math.org.uk, #42 usamts.org connection resets (retry slowly), #27 mathcontest.unm.edu 403 (bot block? check Wayback). For each archive post: find whether the site moved the files to a new URL pattern (fetch the site's current past-contests page with curl and read the real links). If a NEW pattern exists and you can VERIFY each new URL returns 200 + application/pdf, give a mapping: write it as a section "## RELINK <index>" with lines "OLDURL -> NEWURL" (one per link; only verified ones) instead of OLD/NEW blocks. Links you cannot map stay listed under "## DEADLINKS <index>" (one per line). If the main content of the post is gone (most links dead, no new location) → DEAD. Check every Drive file (/view), YouTube (oembed), other links with curl. AoPS/ukmt 403 = bot block, not dead.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): compare archive posts with similar posts in other batches (grep titles in batches/*/*.json: Kangaroo/Canguro/Kangourou, UKMT, IMC, USAMTS, CEMC, Putnam problems); every problem post vs other batches (grep its numbers).
Titles: uninformative titles («🏅 Διαγωνισμοί: Απλοποίηση», «Max ενός», «Πράξη ♣», «Υπαρξιακό ερώτημα», «Πολύπλοκος υπολογισμός») → propose a short descriptive Greek title from the problem. Typos: #9 «Ισσοροποημένο» → «Ισορροπημένο». ≤100 chars; no single Latin letter word at start; no author names.
Images: in /tmp/claude-0/s/436192197584/md5i/ as <index>_<n>.jpg (contact sheets md5s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
