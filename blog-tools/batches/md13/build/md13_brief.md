# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md13)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md13_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md13/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md13<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md13 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md13_rep_<G>.md):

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

Extra for md13: thirteenth batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), older posts 1/2018–4/2020. Short posts «🏅 …» with ONE IMAGE holding the problem (images in /tmp/claude-0/s/436192197584/md13i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription to add under the image (image error/unreadable → DRAFT). mathematica.gr latexrender images (file name = md5 of LaTeX; verify with hashlib.md5) → MathJax via OLD/NEW. #49 title «Έστω   Ποια από τις παρακάτω σχέσεις είναι σωστή;» — the formula is missing from title/text (check images; propose a title). Mostly ΕΜΕ/Cyprus/local contests 2017–2020 (Θαλής 79ος/80ός, Ευκλείδης 79ος/80ός and winners, Αρχιμήδης 2019/2020, Καραθεοδωρή, Υπατία, Βοιωτικός, Χανίων «Σταμάτης Μπάτσης», Διόφαντος, Επιμενίδης, Βαρόπουλος, Πυθαγόρας 2019/2020, Παιχνίδι και Μαθηματικά 12ος/13ος, Παγκύπριος 2018), archives (AIME 2020 #0, Berkeley Math Circle 2017–18 #20, Putnam #46, Kangaroo #45 thalescyprus.com, «Mathematical Competitions in the US» link list #8), books (#3 «415 θέματα», #22 «381 προβλήματα», #26 Καγκουρό τόμος 6), Moscow MO 2019 (#24, #25). Already reviewed batches (md1–md12, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main content, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP". Never rewrite a problem statement by guessing: if a statement is broken and no source gives the right one → DRAFT.

MATH: re-solve EVERY problem with python and compare with any answer given; for named contests check the statement against the official source.
LINKS (many old dead ones): #45 Kangaroo thalescyprus.com 120 PDFs 404 (find the new location on thalescyprus.com; verify each; else DEAD), #8 link list 49 errors (if most dead → DEAD, else unlink dead ones), #15 (8×404) and #16 (11×404) Drive files and schooleasymaths page, #11 one Drive 404 (main file?), #23/#48 old hms.gr/sites/default/files/… 404 (ΕΜΕ moved to hms.gr/wp-content/uploads/… — find; else unlink/DEAD), #41 pe03.gr 404. Check every Drive file (/view) and YouTube (oembed). Use "## RELINK <index>" ("OLDURL -> NEWURL", each NEW verified), "## DEADLINKS <index>", DEAD for gone main content.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE one): #21 vs b76#9 «ΓΡΙΦΟΣ: Απονομή βραβείων» (1.00); #46 vs md6#12 / md11#49 (Putnam; md11#49 already deleted, md6#12 kept); #20 vs md3#30 (Berkeley); #3 vs md4#45 («415 Θέματα»); #24 vs #25 (Moscow 2019: problem vs full set); Θαλής/Ευκλείδης posts vs same-year posts elsewhere (grep «79ος», «80ος», «Θαλής 2018», «Ευκλείδης 2019»); every problem post vs other batches. The tool flagged many posts vs a47#9 — boilerplate, ignore.
Titles: uninformative titles («🏅 Διαγωνισμοί: Μέγιστη τιμή», «Γινόμενο», «Άθροισμα ψηφίων», «Άλματα βάτραχου») → propose a short descriptive Greek title from the problem; keep contest names. ≤100 chars; no single Latin letter word at start; no author names; no leading/double spaces; fix Latin letters/symbols in Greek titles («79oς» with Latin o, «Ηµαθιώτικος/Διαγωνισµός» with micro sign µ instead of μ, «Α ́» combining accent).
Images: in /tmp/claude-0/s/436192197584/md13i/ as <index>_<n>.jpg (contact sheets md13s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
