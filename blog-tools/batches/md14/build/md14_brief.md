# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md14)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md14_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md14/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md14<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md14 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md14_rep_<G>.md):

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

Extra for md14: fourteenth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), old posts 2/2017–1/2018. Short posts «🏅 …» / «Problem of the Week: <year> AMC…» with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md14i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (image error/unreadable → DRAFT); for named AMC/AIME problems check the official statement and number. mathematica.gr latexrender images (file name = md5 of LaTeX; verify with hashlib.md5) → MathJax via OLD/NEW. Mostly ΕΜΕ/Cyprus/local contests 2017–2018 (Ευκλείδης 78ος, Θαλής 78ος, Καραθεοδωρή, Βοιωτικός 6ος/7ος, Δωδεκάνησα, Σέρρες «Διόφαντος», Ηράκλειο, Κεντρική Μακεδονία, «Δημήτρης Ζούνης», Κύπρος επαρχιακός 2017, «Παιχνίδι και Μαθηματικά» 11ος/12ος, Μικρός Ευκλείδης 2017, Αρχιμήδης 2017, Ευκλείδης 2017 results), winners lists (#4, #5, #6, #46, #48 — check links; old hms.gr node/«sites/default/files» pages are mostly gone → DEAD if main content gone), Πανρωσική 2017–18 7η τάξη (#7), SEEMOUS 2018 (#8, forum.math.uoa.gr DNS dead), Αρχή του Περιστερώνα (#9), books (#11 Καγκουρό τόμος 6, #33 Tournament of Towns book 1), Math Kangaroo USA 2012/2013 (#26, #29). Already reviewed batches (md1–md13, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for named contests check the statement against the official source.
LINKS: checker found: #1, #2 Drive files 401 (restricted → main content? → DEAD if inaccessible), #8 forum.math.uoa.gr no DNS, #39 emeimathias.gr soft-404 (Μικρός Ευκλείδης 2017 PDF), #44/#48 old hms.gr 404 (find on new hms.gr wp-content), #35 kathimerini image 403, AoPS 403 = bot block. Many posts embed Drive files: check every Drive file (/view) and YouTube (oembed). Use "## RELINK <index>" ("OLDURL -> NEWURL", each NEW verified), "## DEADLINKS <index>", DEAD for gone main content.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): #10 «Aμερικανική σημαία» vs md10#43 (US flag problem, already fixed in md10); #11 vs md13#26 (Καγκουρό τόμος 6); #6 Επιτυχόντες Θαλή 2017–18 vs md13#48 (tool says 1.00 — check); #26/#29 Math Kangaroo USA vs other Kangaroo posts; #36–#49 AMC POTW vs other batches with the same AMC problem (grep problem numbers/years); #7 Πανρωσική vs mo* posts; every problem post vs other batches. The tool flagged many posts vs a47#9 — boilerplate, ignore.
Titles: uninformative titles («🏅 Διαγωνισμοί: Μονοπάτια», «Σύγκριση», «Διαγωνισμός χορού», «Linked rings: …» in English) → propose a short descriptive Greek title from the problem; keep contest names (e.g. «Problem of the Week: 2007 AMC 8, Problem 20» may stay but fix «WeekQ» in #45 and «Week 2001: AMC 10» in #47). ≤100 chars; no single Latin letter word at start; no author names; no leading/double spaces; fix Latin letters in Greek words («Aμερικανική» #10) and zero-width spaces (#22, #23).
Images: in /tmp/claude-0/s/436192197584/md14i/ as <index>_<n>.jpg (contact sheets md14s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
