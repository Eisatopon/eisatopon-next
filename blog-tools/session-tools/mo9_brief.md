# Fact-check brief (blog eisatopon.gr, label «Μαθηματικές Ολυμπιάδες», batch mo9)

You are checking Greek math blog posts for factual/mathematical errors and text defects. You do NOT edit anything online; you only write a report file.

Inputs
- Plain-text dump of your posts: /tmp/claude-0/s/436192197584/scratchpad/mo9_txt_<G>.txt (sections "===== <index>").
- Raw post JSON (field 'content' = HTML): directory /home/user/eisatopon-next/blog-tools/batches/mo9/, file name = the id on line <index>+1 of ids.txt there (0-based index). OLD blocks must be copied from the 'content' field, not from the text dump.

Rules (strict)
1. NEVER fix from memory. Every correction must be backed by (a) a computation you ran (python/sympy, in the scratchpad dir /tmp/claude-0/s/436192197584/scratchpad, file names prefixed mo9<G>_), or (b) Wikipedia raw wikitext fetched with curl: `curl -s -A "eisatopon-image-research/1.0" "https://en.wikipedia.org/w/index.php?title=<Title>&action=raw"` (honest user agent only; never fake a browser UA). Quote the exact supporting line in Evidence.
2. If you suspect an error, ACTIVELY SEARCH for the correct fact in verifiable sources (official pages such as imo-official.org results/team/year/<Y>/ and results/individual/country/HEL/, leaders' reports like https://www.imo-register.org.uk/<year>-balkan-report.pdf, Wikipedia raw, kalva at prase.cz/kalva, molympiad.net, publisher pages, WebSearch to locate them). Owner's rule: "no work from memory" does NOT mean "don't look for the correct answer". List under "## UNVERIFIED" only after a real search failed, and say what you searched.
3. If a post is seriously wrong/nonsensical in a way not fixable by a small edit, put "## DRAFT <index>" with the reason.
4. Also report: typos, Latin letters inside Greek words, leftover AI artifacts (contentReference, oaicite, "chatgpt", "nnn", "As an AI"), broken/raw LaTeX, broken HTML visible in text, author names in titles (just note).
5. Note posts whose main content duplicates another post in your group or in the batch list (e.g. two posts on the same theorem with largely the same text/examples): "## DUP <a> <b>" with a sentence. Batch titles are in /home/user/eisatopon-next/blog-tools/batches/mo9 (read the JSONs).
6. Each OLD must be an exact, unique substring of that post's 'content' (verify with python: content.count(OLD)==1). Keep OLD short (a sentence or less). NEW is the replacement HTML. Keep the existing math delimiters (\( \), \[ \], $ $) exactly as used in the post. Don't put Greek words inside math.

Report format (write to /tmp/claude-0/s/436192197584/scratchpad/mo9_rep_<G>.md):
First a short paragraph listing what you verified and how. Then for each fix:

## <index> — short title
OLD:
```
<exact substring>
```
NEW:
```
<replacement>
```
Evidence: <computation output or Wikipedia quote>

Then "## UNVERIFIED", "## DRAFT <index>", "## DUP a b" sections as needed. Your final message: just the report path and counts.

Extra for mo9: ninth batch of label «Μαθηματικές Ολυμπιάδες» (50 posts, indices 0–49, dates 2/2015–5/2017). Already reviewed: mo1–mo8 (same label), ta*, sy*, a*, st*, e*, c*, kb*, br*, lt1 and others in /home/user/eisatopon-next/blog-tools/batches/<batch>/ (new-content.json = current text). Grep them for the same content.

DUPLICATES — RULE: when two posts have the same content, delete the WORSE in quality (less complete, no solution, broken formatting), NOT simply the newer one. "## DUP <a> <b>" with "KEEP <x>, DELETE <y>" and reason. Topic-only overlap is not a DUP. Suspects: #39 vs #28 (both «Διαγωνισμοί: Διαδρομές»); #29 vs #30 (33η Αρχιμήδης 2016, two posts); #47 vs #48 (32η Αρχιμήδης 2015, two posts); #1 vs #27 (BMO final ranking 2017/2016 — different years?); #12 vs mo8#31 (St Petersburg Olympiad); #9 (IMO 1959–1977) vs mo7#14 / mo1#28 / mo2#49; #17 / #34 (books for olympiads) vs mo8#3 / mo8#6 / books*; #44 (IMO Shortlists 2001–2013) vs the per-year shortlist posts in mo7; #20 (List of JBMO 1997–2015) vs mo3#24 (JBMO compendium); #19/#21 (APMO) vs mo4#3 / mo6#19; IMO shortlist posts #3, #5, #6, #7, #10, #24, #32, #33, #35, #45 vs br*/mo1/other batches — and CHECK THEY ARE REAL: in mo8 two «IMO 199x Shortlisted Problems» posts turned out to be fabricated (problems not on the real kalva shortlist page, false statements). For each shortlist post compare a few problems with the real kalva page https://prase.cz/kalva/short/sh<yy>.html (or the linked pages) and verify statements by computation; fabricated → "## DRAFT <index>" with evidence; worse duplicate of a real one elsewhere → DUP.

LINKS (urllib; verify with curl -L -A "eisatopon-image-research/1.0"; Drive: https://drive.google.com/file/d/<id>/view, 404/401; AoPS 403 = bot block):
- prase.cz kalva links 404 in the shortlist posts #3 (3), #5 (11), #6 (12), #7 (9), #10 (10), #24 (10), #32 (9), #33 (10), #35 (9), #45 (9): kalva uses e.g. sh91.html / sh911.html patterns — find the correct live kalva URL (curl 200 and right content) and repoint, else remove the anchor.
- #17: 43 links isinj.com → 404 (book PDFs, main content?): search for the same documents elsewhere only on legitimate hosts (publisher/author/university); if the main content is dead → DEAD.
- #4: 22 Drive links 404 → if main content → DEAD. #25: 5 Drive 401 (private) → if main content → DEAD.
- Others:
```
[2] 404  http://www.hms.gr/sites/default/files/subsites/competitions/2016/Arximides%202017_Ekfoniseissolutions_final.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1876JJnt2S5UBrNzxsMpdZOaSxBL https://matematiikkakilpailut.fi/valmennus/2014/vt2014_11he_eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1Y4JZskoTofkxmbk5owql0JeXY-6 https://matematiikkakilpailut.fi/valmennus/2014/vt2014_11va_eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1Cctl-Q1NovOtIWXRfw9hDLgAkzf https://matematiikkakilpailut.fi/valmennus/2014/vt2014_9he_en.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/11pLRwX2YIQjCioT2V-myhoUMyiR https://matematiikkakilpailut.fi/valmennus/2014/vt2014_9va_en.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1My4E1YcSmDoeN14SDWTHIxHPzAl https://matematiikkakilpailut.fi/valmennus/2014/vt2014_6_en.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1tNlNAFo-DxWTHBmLB7P2KjWtkjF https://matematiikkakilpailut.fi/valmennus/2014/vt2014_4_en.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1dw2IaloEhIpka-HZPqMQFXjsJ-4 https://matematiikkakilpailut.fi/valmennus/2014/vt2014_2_en.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1T0Lh1nViafIxcdu0UD-jmL6-rUw https://matematiikkakilpailut.fi/valmennus/2012/helpot_02_2012eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1k4fnnap7C751VyH772nH0ou8j-D https://matematiikkakilpailut.fi/valmennus/2012/vaikeat_02_2012eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1eYaQA9GqOnwcdhriLk1ED_To6Jk https://matematiikkakilpailut.fi/kirjallisuus/fhsmc.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1xNqp_EOB7rQpTeJEgYp_qW23UlU https://matematiikkakilpailut.fi/valmennus/English/ps07eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1TuM7we0epqiSSLEQIho3azzg8Q5 https://matematiikkakilpailut.fi/valmennus/English/2008alkueng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1BS3T_VFYIbFr9C_ecREfztbEHLy https://matematiikkakilpailut.fi/valmennus/English/MAOL2009_10.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/16NnnITzSeOfxybWujZudChROtpF https://matematiikkakilpailut.fi/valmennus/English/alku2010eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1nuXd7OSwq1DJVM87EOMLZ10Ebuk https://matematiikkakilpailut.fi/valmennus/English/loppu2011eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1Pbdzy1J6nzAn26a5nHXWrYDKc_l https://matematiikkakilpailut.fi/valmennus/English/alku2011eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1wocnekgzIsRFw1MH-tOc2-fY46e https://matematiikkakilpailut.fi/valmennus/English/loppu2012eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1KUXbFhSYc3wr6yMvZGi2GyT94Em https://matematiikkakilpailut.fi/valmennus/English/maolkilp2011_12eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1O4kzpQIEl0BgcGDbtOx2y5ID0kM https://matematiikkakilpailut.fi/valmennus/English/maolkilp2012_14eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1LHkEULTspG-twJNXoCaxLCwhtqj https://matematiikkakilpailut.fi/valmennus/English/maol2014_15engl.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1XlAKh12ZGkyxLzIsGjxSA1WPWik https://matematiikkakilpailut.fi/valmennus/English/alku2015eng.pdf
[4] 404 SOFT404-HTML:https://drive.google.com/file/d/1MSNJmXSg3pcOf832ljK7Z5k64o- https://matematiikkakilpailut.fi/valmennus/English/alkuk2016_eng.pdf
[16] 404  http://www.hms.gr/node/1101
[20] 404  http://www.jbmo2014.smm.com.mk/
[20] <urlopen error [Errno -2] Name or service not know  http://infima.ba/2012/02/04/jbmo-2011/
[20] 404  http://fmi.unibuc.ro/jbmo2010/
[25] 401  https://drive.google.com/file/d/0B9uh0VymSVrpaXY0YVFweUxueVk/view?usp=sharing
[25] 401  https://drive.google.com/file/d/0B9uh0VymSVrpQVVoT20tbWZ5TnM/view?usp=sharing
[25] 401  https://drive.google.com/file/d/0B9uh0VymSVrpcGQ5OTVlVUxfM3c/view?usp=sharing
[25] 401  https://drive.google.com/file/d/0B9uh0VymSVrpaGcwSnFacWt2VXM/view?usp=sharing
[25] 401  https://drive.google.com/file/d/0B9uh0VymSVrpbDVodmZXbHEwdk0/view?usp=sharing
[26] <urlopen error [Errno -5] No address associated wi  http://docplayer.com.br/docview/19/280376/
[27] 404  http://www.hms.gr/sites/default/files/subsites/competitions/2016/katataxi_gymnasiou2016.pdf
[27] 404  http://www.hms.gr/sites/default/files/subsites/competitions/2016/katataxi_lykeiou2016.pdf
[34] 404  http://imomath.com/index.php?options=347&lmm=0
[40] 404  http://www.hms.gr/sites/default/files/news/32BMO_AFIEROMA.pdf
```
Hot-linked images from mathematica.gr/forum/download/file.php are blocked by Cloudflare for visitors: note them ("## NOTE").

Titles: max 100 chars; no single Latin letter word at start (regex ^\W*[a-zA-Z]\b); no author names (#22 «Andy Liu»); Latin/Greek letter mixups; «33th» → 33rd (#23); «1 - st» (#31); missing spaces (#40 «ΒαλκανικήΜαθηματικήΟλυμπιάδα»); trailing spaces. Propose in "## TITLE <index>: <new title>".

Images: in /tmp/claude-0/s/436192197584/mo9i/ as <index>_<n>.jpg (contact sheets mo9s*.jpg in /tmp/claude-0/s/436192197584/). Problem only in an image → "## IMG2TEX" line ("- <index>: <Greek statement with \( \) math>", never bare "<", use \lt). Wrong math in images → "## IMG <index>". "## DESC": per post one Greek sentence (60–170 chars) based only on what the post says: "- <index>: <sentence>". Riddle/problem posts (#11, #13, #28, #37, #39, #46): verify answers by computation. News posts (#0, #1, #16, #23, #27, #40, #41, #42, #43): verify numbers/medals/rankings against imo-official / leaders' reports / official results.
