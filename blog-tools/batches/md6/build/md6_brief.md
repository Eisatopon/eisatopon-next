# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md6)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md6_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md6/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md6<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md6 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md6_rep_<G>.md):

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

Extra for md6: sixth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 3/2024–7/2024. Many short posts «🏅 Διαγωνισμοί: …» / «Problem of the week: …» with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md6i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (image error/unreadable → DRAFT). Other posts: archives (Simon Marais #3, VJIMC #5, Canguro #6/#8, Virginia Tech #9, IMC 2024 #11, Putnam archive #12, COMC #17, Stanford #19, Kangaroo 2021–2023 #22/#24/#27, HKUST #25, Caltech #32/#33, Pink Kangaroo #39, Alberta #48, North Alabama #49), ΕΜΕ «Παιχνίδι και Μαθηματικά» 2024 (#26 results, #42 problems), «Μαθηματικά για μικρούς σκακιστές» (#35), books (#28; #29 is an IELTS English-exam book — not mathematics, judge whether it belongs to this label: just report), Tournament of the Towns 2005 (#1, #13), Bundeswettbewerb 1972 (#36). Already reviewed batches (md1–md5, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; check statements of named contests (ToT 2005, Bundeswettbewerb 1972, Caltech 2019, Putnam) against official/known sources.
LINKS: checker found: #22 Drive file 401 (restricted? check /view HTML), #35 Drive 404, #42 four iep.edu.gr/images/IEP/hms.gr/2024/…pdf 404 (find the ΕΜΕ/IEP current location), #6 ebinaria.com 404, #19 one Stanford past-tests/2023 404, #5 vjimc.osu.cz certificate error (check with curl; do NOT disable TLS — report), #8 cangurudematematicabrasil 502 (retry), #39 ukmt and #48 ualberta 403 = bot blocks. For moved files use "## RELINK <index>" with lines "OLDURL -> NEWURL" (each NEW verified 200 + right content type); unmappable links "## DEADLINKS <index>" (one per line); if the main content is gone → DEAD. Check every Drive file (/view), YouTube (oembed), other links with curl.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): the similarity tool says #48 = md3#5 (Alberta, 1.00) and #49 = md3#36 (North Alabama, 1.00); #23 vs g40#47 (0.97); #31 vs g41#33 / g57#35 (0.83); #1 vs #13 (both Tournament of the Towns 2005 Junior); #11 vs md5#38 (IMC 2024); #12 vs other Putnam archive posts; Kangaroo #22/#24/#27 vs other Kangaroo posts; every problem post vs other batches (grep its numbers).
Titles: uninformative titles («🏅 Διαγωνισμοί: (a,b,c)=?», «a+b=?», «Μεγάλη σύγκριση», «Γλυκιές καραμέλες», English «Problem of the week: …») → propose a short descriptive title (Greek) from the problem; keep contest names. ≤100 chars; no single Latin letter word at start; no author names in titles (#28 has authors «Alexander Zawaira, Gavin Hitchcock» → remove them from the title). Typo #25 «talended».
Images: in /tmp/claude-0/s/436192197584/md6i/ as <index>_<n>.jpg (contact sheets md6s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
