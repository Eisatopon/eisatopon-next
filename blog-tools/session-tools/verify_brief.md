# Verification pass (blog eisatopon.gr) — find the CORRECT facts, do not just mark UNVERIFIED

Owner's rule: never fix from memory, BUT you must actively search for the correct information in verifiable sources. "Unverified" is acceptable only after a real search failed.

Inputs: live post JSON files (field 'content' = current HTML) in /tmp/claude-0/s/436192197584/scratchpad/ver/live/ (index.txt lists them: <batch>#<k> <id> ...). Background notes on each open item are in the earlier reports:
/home/user/eisatopon-next/blog-tools/batches/mo6/build/mo6_rep_AB.md, mo6_rep_CD.md, /home/user/eisatopon-next/blog-tools/batches/mo7/build/mo7_rep_AB.md, mo7_rep_CD.md, /home/user/eisatopon-next/blog-tools/batches/mo8/build/mo8_rep_AB.md, mo8_rep_CD.md (sections "## UNVERIFIED").

Allowed evidence (quote the exact supporting line):
- Official pages fetched with curl -sL -A "eisatopon-image-research/1.0" (imo-official.org works: e.g. https://www.imo-official.org/results/team/year/<Y>/ , /results/team/year/<Y>/country/<CODE>/ , /editions/<Y>/ , /results/individual/country/<CODE>/).
- Wikipedia raw wikitext: curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw" (if 429, wait 60 s and retry a few times).
- Publisher/library pages (e.g. AMT, MAA, Springer, worldcat, Google Books API https://www.googleapis.com/books/v1/volumes?q=...), contest leaders' reports (e.g. https://www.imo-register.org.uk/<year>-balkan-report.pdf — pdftotext works), molympiad.net (English Mathematics and Youth problems: https://www.molympiad.net/2022/03/mym-<year>.html), prase.cz/kalva.
- Your WebSearch tool to locate sources (then fetch and quote the source itself).
- Computation (python/sympy) in /tmp/claude-0/s/436192197584/scratchpad/ver/, files prefixed with your group letter.
Honest user agent only, never disable TLS, never bypass bot checks (Cloudflare challenge → note it, move on).

Output: /tmp/claude-0/s/436192197584/scratchpad/ver/rep_<G>.md. For each item:
## <batch>#<k> — <short title>
FINDING: what the correct fact is (or why it is already correct), with Evidence (URL + quoted line / computation output).
Then zero or more fixes:
OLD:
```
<exact substring of the live 'content' (content.count(OLD)==1 — verify with python)>
```
NEW:
```
<replacement>
```
If the post's own source is itself defective and no correct original exists, say so and recommend (KEEP AS IS / REMOVE that problem / DRAFT post) with reason. Keep math delimiters as in the post; never bare "<" inside math (\lt). Do NOT change anything online. Final message: report path + one line per item (fixed / confirmed correct / still unverifiable after search, with the reason).
