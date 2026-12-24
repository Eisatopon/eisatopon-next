# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md19)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md19_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md19/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md19<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md19 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md19_rep_<G>.md):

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

Extra for md19: nineteenth batch of label «Μαθηματικοί διαγωνισμοί», posts 6/2012–12/2012 (AB = 0–24, CD = 25–49).
ALREADY DECIDED — SKIP COMPLETELY (no checks, no DESC): #1, #32, #47.
Many posts are short problems («🏅 Διαγωνισμοί: …»), some with the problem only in ONE IMAGE (/tmp/claude-0/s/436192197584/md19i/<index>_<n>.jpg; look at every one): read it, solve it with python, give "## IMG <index>" with a faithful Greek LaTeX transcription in a ``` block (plain text with \( \) and \[ \], no HTML); image error/unreadable → DRAFT. mathematica.gr latexrender images (file name = md5 of the LaTeX; verify with hashlib.md5) → MathJax via OLD/NEW. Many problems come from Cyprus (ΚΥΜΕ), ΕΜΕ and Kangaroo contests 2009–2012 (an English copy of Kangaroo papers is at https://profved.com/wp-content/uploads/2024/12/<year>_Junior.pdf / _Student.pdf; ΚΥΜΕ olympiad papers sit on cdn.b3web.xyz/web/cms/). #0 is a result list with pupils' names (Θαλής 2012–13, Ν. Πέλλας): compare every row with an official source; found and agrees → keep and add the source link; no source → DRAFT. #2: the title says Tournament of Towns 1993-1997 «Book 5»: look at the cover image and the linked PDF (post «…1997-2002 (Book 5)» of batch md18 #0 was just corrected; check for a duplicate and the right book number). #29: list of ΕΜΕ exam centres of 20-10-2012 with a malformed link «e.m.e»: find the ΕΜΕ page (hms.gr). Already reviewed batches (md1–md18, mo1–mo14, ta*, sy*, a*, b*, e*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULES: an error not fixable from a source, wrong text inside an image, unverifiable main content → "## DRAFT <index>" with reason; fabricated/false content or worse duplicate → "## DEAD <index>" / "## DUP". Never rewrite a problem statement by guessing. Lists of names of minors with no source → DRAFT.
DEAD LINKS (owner, 24 Dec): a post with 2 or more dead links → "## DEAD <index>" with dead/total counts, NO searching. Search for a replacement only when exactly ONE link is dead ("## RELINK <index>" with "OLDURL -> NEWURL", verified). A 403 from a host whose home page also gives 403 is a bot block, not dead (e.g. mediafire.com, ukmt.org.uk).

SINGLE DEAD LINKS: only #29 (malformed). Also watch for links that return 200 but only open a home page.

MATH: re-solve EVERY problem with python (scripts must finish in about a minute); for named contests check the official statement.
DUPLICATES ("## DUP a b" + "KEEP x (<post id>), DELETE y"; check the kept post is live: curl its URL → 200): every problem post vs other batches (grep its numbers in batches/*/*.json). The tool's matches against c32/a37/c38 are boilerplate.
Titles: uninformative titles («Kangaroo/Game», «Math tours», «Μεγαλύτερος;», «Λόγοι», «Mm», «Ελάχιστο του max», «2011ος», «f(x,y,z)», «Τριψήφιος 5ab», «Τετρά - σφαιρα», «Στυλό», «(S-digits)²», «Ίσα εμβαδά;», «7oς», «Ν οµάδες», «Ανισότητες - 97η», «Θετικές τιμές», «Ζεύγη (x,y)»…) → short descriptive Greek title from the problem. ≤100 chars; no single Latin letter word at start; no author names; no leading/trailing/double spaces; Latin letters in Greek words (#13 «Aκέραιες», #43 «7oς»); micro sign µ instead of μ (#44); titles that are cut problem statements (#20 «Έτος Ν-1: i) Σήμερα…») → clean title.
Images: in /tmp/claude-0/s/436192197584/md19i/ as <index>_<n>.jpg (contact sheets md19s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
IMG format (strict, machine-parsed): "## IMG <index>" then a ``` block containing ONLY the Greek transcription text with \( \) and \[ \] math (no HTML tags, no $), then optionally a line "Answer: …". One IMG section per post.
