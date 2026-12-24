# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md15)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md15_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md15/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md15<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md15 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md15_rep_<G>.md):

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

Extra for md15: fifteenth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), old posts 5/2016–2/2017. Short posts «🏅 …» / «Problem of the Week: <year> AMC…» with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md15i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription (image error/unreadable → DRAFT); for named AMC problems check the official statement/number. mathematica.gr latexrender images (file name = md5 of LaTeX; verify with hashlib.md5) → MathJax via OLD/NEW. Series «Kangaroo Past Papers (All Levels) - Year 2005…2015» (#9, #10, #12, #14, #22–#24, #26–#29): ALL their links go to ikmc.kangaroo.org.pk which returns 522 (origin down) → check whether the site/files exist at all (Wayback availability API, the IKMC Pakistan site's current address); if the files are gone with no verifiable new location → DEAD for each. ΕΜΕ/Cyprus 2016–2017 (Ευκλείδης 77ος #4/#5, Θαλής 77ος #20/#32, winners #6/#7, local branches #3, #15–#19, #21, Κύπρος #8/#13 — cms.org.cy 403, check), «Παιχνίδι και Μαθηματικά» 10ος (#35, #48), class collections (#31, #36, #37, #33), OMO (#11, 20×404 internetolympiad.org), Colorado APPM 1350 (#49, 102×404 — find new location or DEAD), «Άσκηση της ημέρας» (#25), book (#38 Mandelbrot). Already reviewed batches (md1–md14, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for named contests check the statement against the official source.
LINKS: see above; also #5/#6 old hms.gr 404 (find on hms.gr/wp-content/uploads/… — e.g. 2023/02/ — else unlink/DEAD), #32 pe03.gr 404, #20 one Drive 404. Check every Drive file (/view) and YouTube (oembed). Use "## RELINK <index>" ("OLDURL -> NEWURL", each NEW verified), "## DEADLINKS <index>", DEAD for gone main content.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): Kangaroo yearly posts vs other Kangaroo archive posts (md2, md6, md11, md13#45 Cyprus — e.g. a working archive elsewhere makes a dead one simply DEAD); Θαλής/Ευκλείδης 2016–17 posts vs same-year posts elsewhere; AMC POTW vs other batches with the same AMC problem; every problem post vs other batches (grep its numbers). The tool flagged many posts vs b79#9/a47/a49/a22 — boilerplate, ignore.
Titles: uninformative titles («🏅 Διαγωνισμοί: Συν και πλην», «Πόσο κάνει;», «Εις την εβδόμη», «Απ΄ όλα», «113A/61=?», «Η άσκηση της ημέρας (26-10-2016)») → propose a short descriptive Greek title from the problem; keep contest names. ≤100 chars; no single Latin letter word at start; no author names in titles (#38 «Sam Vandervelde – …» → remove the name); no leading/double spaces (#2 leading space).
Images: in /tmp/claude-0/s/436192197584/md15i/ as <index>_<n>.jpg (contact sheets md15s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
