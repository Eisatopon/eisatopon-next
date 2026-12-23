# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md9)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md9_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md9/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md9<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md9 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md9_rep_<G>.md):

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

Extra for md9: ninth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 6/2023–10/2023. Short posts «🏅 Διαγωνισμοί: …» etc. with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md9i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (image error/unreadable → DRAFT). Many «Τεστ εξάσκησης … «ΑΡΧΙΜΗΔΗΣ»» posts (#0, #2, #4, #5, #7, #9, #10, #12, #13) and «Προετοιμασία για τους μαθηματικούς διαγωνισμούς της Ε.Μ.Ε: Nο …» (#26, #29, #35, #42, #47, #48): formulas may be mathematica.gr latexrender images (file name = md5 of the LaTeX: verify with hashlib.md5) → replace each by MathJax with OLD/NEW (only hash-verified, or clearly read — say which); check every problem; check that test numbers are not duplicated with other batches (grep «ΤΕΣΤ» and «Προετοιμασία» titles in batches/*/*.json; md8 has the Αρχιμήδης tests 22–31). KöMaL archives (#6, #11, #14, #19, #30, #36, #46, #49: check every month link points to the right month — earlier batches had h=YYYY2 instead of YYYY12 and May→April errors). News: #3 ΕΚΠΑ gold medals (IMC 2023), #41 BMO 2023 (Greek medals) — verify with official results. #25 Καραθεοδωρή birth date (Wikipedia raw), #27 journal Mathematics Competitions Vol. 34, #31 εισαγωγικές εξετάσεις, #33 PISA 2022. Already reviewed batches (md1–md8, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for named contests check the statement against the official source.
LINKS: the checker found no dead links (427 checked), but mathematica.gr and AoPS cannot be checked (Cloudflare/bot block). Check every Drive file (/view) and YouTube (oembed) anyway. For moved files use "## RELINK <index>" with lines "OLDURL -> NEWURL" (each NEW verified); unmappable links "## DEADLINKS <index>".
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): the tool says #1 vs md5#2 (0.97), #22 vs g41#18 «Μπλε δέσμη» and g61#45 «Χριστουγεννιάτικό δέντρο» (1.00 — check whether the same problem/image or only boilerplate); Αρχιμήδης/Προετοιμασία tests vs same-numbered posts elsewhere; every problem post vs other batches (grep its numbers).
Titles: uninformative titles («🏅 Διαγωνισμοί: Υπάρχουν;», «Blue area», «Ακριβώς σε ένα», «Μίμησις πράξεως», «Κλίση ± 1») → propose a short descriptive Greek title from the problem; keep contest names. ≤100 chars (the Αρχιμήδης test titles are over 100: use «Τεστ εξάσκησης για τον «ΑΡΧΙΜΗΔΗ» των μικρών (κάτω των 15,5 ετών) - NNο ΤΕΣΤ» exactly as in md8); no single Latin letter word at start; no author names; no leading/double spaces.
Images: in /tmp/claude-0/s/436192197584/md9i/ as <index>_<n>.jpg (contact sheets md9s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
