# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md2)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md2_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md2/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md2<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md2 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md2_rep_<G>.md):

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

Extra for md2: second batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), posts 7/2025–9/2025: mostly short contest problems with solutions (AMC, AIME, Putnam «Math Contest Challenge», Náboj, Kangaroo), archives of past papers (Náboj, Bath, BMT, ARML, Houston, Maryland, IMB), IMC 2025 (#43, Greek results), VIMC 2025 Cyprus (#23), articles (#20). Already reviewed batches (md1, mo1–mo14, ta*, sy*, a*, b*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main link, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP".

MATH: re-solve EVERY problem with python (brute force / sympy / mpmath) and compare with the post's answer, including multiple-choice keys. For «Putnam Exam <year> Problem <X>» posts (#17, #26, #31, #44) and «AMC 8 2025 Problem 21» (#48) verify that the statement matches the official problem (kskedlaya.org/putnam-archive/<year>.pdf, AoPS wiki via Wikipedia-like raw if reachable; AoPS may 403 = bot block) and that the problem number/year is right.
FACTS: #43 IMC 2025 (dates, place, Greek students and their medals — imc-math.org.uk results pages); #23 VIMC 2025 Cyprus awards (find the source); #1/#7/#11/#19/#42/#46/#33 archives: year ranges and links.
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE-quality one, not simply the newer):
- #8 vs #9 (same lattice-points problem, titles «Ευθεία…» / «Γραμμή…»).
- #1 (Náboj 2005–2025) vs md1#23 (Náboj 2005–2026, already reviewed): if one contains everything the other has, keep the more complete one.
- Search the other batches for posts on the same problem (same numbers) for every problem post (grep the numbers in batches/*/new-content.json and */*.json).
LINKS: #15 and #41 link to https://www.eisatopon.gr/2012/03/blog-post_3582.html which is 404 → find the right internal post (Blogger search/feeds: https://www.eisatopon.gr/feeds/posts/default?q=<words>&alt=json) or remove the link (keep the text). #39 has a link to chat.openai.com/?q=… (AI artifact) → remove the link. #7 bath.ac.uk 403 = bot block (check via archive.org/wayback/available). Check every other link with curl -sL -o /dev/null -w '%{http_code}'. Never bypass bot blocks.
#0 title is just «📐 Γεωμετρία: » (empty) → propose a proper title from the content.
Titles: ≤100 chars; no single Latin letter word at start; no author names; propose "## TITLE <index>: <new>" only when needed.
Images: in /tmp/claude-0/s/436192197584/md2i/ as <index>_<n>.jpg (contact sheets md2s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
