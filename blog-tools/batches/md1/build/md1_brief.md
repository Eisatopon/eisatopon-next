# Fact-check brief (blog eisatopon.gr, label «Μαθηματικοί διαγωνισμοί», batch md1)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/md1_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/md1/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed md1<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as official competition sites (hms.gr for ΕΜΕ, ukmt.org.uk, maa.org, artofproblemsolving wiki, kangaroo sites), Wikipedia raw, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/md1 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/md1_rep_<G>.md):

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

Extra for md1: first batch of label «Μαθηματικοί διαγωνισμοί» (50 posts, 0–49; AB = 0–24, CD = 25–49), newest posts 9/2025–12/2026: problems of the week, AIME/Putnam/Kangaroo/HMMT problems with solutions, ΕΜΕ news (Θαλής, Ευκλείδης, Μικρός Θαλής, Υπατία, Πυθαγόρας winners/prizes), ΔΕΠΠΣ entrance exams for Πρότυπα σχολεία, archives of past papers (UKMT, SA Olympiad, Náboj, Alberta, Kangaroo Schweiz/Germany), some English-language posts (#29–#39; leave the language as is). Already reviewed batches (mo1–mo14, ta*, sy*, a*, b*, g*, kb*, …) are in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text).

OWNER'S RULE: posts with some problems (an error not fixable from a source, wrong text inside an image, main content that cannot be verified) → "## DRAFT <index>" with reason; serious problems (dead main link, fabricated content, false statements, worse duplicate) → "## DEAD <index>" or "## DUP".

MATH: re-solve EVERY problem with python (brute force / sympy) and compare with the post's answer, including multiple-choice keys. Check every percentage, age, length, count.
FACTS to verify: #6 Euler sum-of-powers conjecture counterexample (Lander & Parkin 1966) and which AIME problem / year («23 χρόνια αργότερα»); #7 claims about Grok 3 and Putnam 2024 (which problem, «8 λεπτά») — find a real source or mark UNVERIFIED/DRAFT; #8 book (Schweitzer competition, editor, years, publisher); #12 HMMT facts; #17, #35 general articles: check any concrete numbers/dates; ΕΜΕ posts (#3, #4, #25–#28, #41, #42, #46): dates, ordinal of the competition (Θαλής 2025 = 86ος?), names of competitions, links to hms.gr; #33 RMM (UK participation years/results — check against ukmt/RMM official results).
DUPLICATES ("## DUP a b" + "KEEP x, DELETE y", delete the WORSE-quality one, not simply the newer):
- #2 vs #5: identical text (similarity 1.00).
- #18 vs b306#10 (batches/b306, already reviewed, similarity 0.96).
- #47 vs #48 (both Kaenguru Schweiz) — same content or only same topic? Only same topic → keep both.
- #40 (mathe-kaenguru.de) vs other posts on the German Kangaroo site.
- #29 shows 0.95 similarity to many short posts — probably shared boilerplate only; confirm it's not a real duplicate.
- Search the other batches for posts on the same problem (same numbers) for every problem post.
LINKS: many origin 403s are datacenter bot blocks (even the home page gives 403): ukmt.org.uk, saolympiads.co.za, depps.minedu.gov.gr, ualberta.ca. Do NOT treat them as dead and never try to bypass the block. Check whether each file exists via the Wayback API: curl -s -A "eisatopon-image-research/1.0" "https://archive.org/wayback/available?url=<url without scheme>" (status 200 snapshot = exists). Only a link that is 404/410/DNS-dead (or Wayback shows only 404) is dead. #40: http://mathe-kaenguru.de has no DNS, but https://www.mathe-kaenguru.de/ answers 200 → repoint. Check every other link with curl -sL -o /dev/null -w '%{http_code}'.
Titles: ≤100 chars; no single Latin letter word at start; no author names; propose "## TITLE <index>: <new>" only when needed (also for titles that are clearly too long, e.g. #24 which is a sentence).
Images: in /tmp/claude-0/s/436192197584/md1i/ as <index>_<n>.jpg (contact sheets md1s*.jpg in /tmp/claude-0/s/436192197584/). An image that contains ONLY a formula/problem statement → "## IMG <index>" with a LaTeX transcription to add under it. Wrong data in an image → IMG + DRAFT. flagcdn flags are decorative (ignore).
"## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>".
Note on R: never turn a point/radius named R into \mathbb{R}. In math use \lt instead of a bare «<».
