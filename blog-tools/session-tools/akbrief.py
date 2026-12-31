"""akbrief.py: οδηγίες για τις παρτίδες ak1–ak3 (ετικέτα «Άρθρα», δεύτερο μέρος)."""
import re
S='/tmp/claude-0/s/436192197584/scratchpad/';t=open(S+'sk1_brief.md').read()
i=t.index('CHESS POSTS (label');j=t.index('PROBLEMS, EXERCISES, RIDDLES')
new='''ARTICLE POSTS (label «Άρθρα»; the posts already have their label: no «## LABELS» section). Three kinds: (I) Greek articles by named authors or newspapers, (II) the blog's own, often AI-assisted articles 2025–26 on mathematics, AI, physics, (III) the first paragraphs of an English article (Quanta, Scientific American, The Conversation, +Plus …) with a link to the original.
0. LINKS: S/q/aklink.json (S = the scratch dir) = [url, status, content type, final url, title or first bytes, posts]; while the check runs, single results are in S/q/akl/*.json.
1. Kind III: the blog is Greek. Replace the copied English paragraphs by a Greek presentation in your own words, 120–250 words: what the article is about, who did what and when (names, paper, journal/arXiv, year: checked in the original article and, if possible, in the paper), one plain explanation or small example of the mathematics (computed), and at the end the source line: author, title in the original language, magazine, date, link (target="_blank" rel="noopener"). Do not translate the article sentence by sentence and do not copy long passages. Has the result been confirmed, refuted or improved since? Say it with the date. If the original link is dead and nothing else is there → DEADLINK.
2. Kind II: every sentence checked as in the ARTICLES section below; invented studies, numbers, quotations and formulas without meaning are cut; «νέα» results: look for the paper. News that has passed (launch crews, prizes, announcements): past tense with the date and what happened afterwards.
3. Kind I: keep the author's text and the credit; correct facts, typos, broken words, broken LaTeX/layout, dead links; no rewriting. An author's opinion stays his opinion. Without any credit: NOTES.
4. HEALTH/medicine: only what a recognised source supports, plus «Δεν αντικαθιστά τη συμβουλή γιατρού»; otherwise DRAFT.
5. PERSONAL DATA: remove private phone numbers and e-mails by an edit (OLD as short as possible, do not repeat them elsewhere in the report); photographs of pupils → «## PRIVACY <index>».
6. PICTURES: look at every one; AI pictures with wrong formulas/labels or fake portraits → «## IMG <index>» and remove or replace: real free picture (Wikimedia Commons FILE URL + credit line; copy to S/gnnew/<batch>_<index>.jpg, max 960 px; one download at a time; on 429 wait 10 s, stop after 4 tries) or a simple exact inline SVG.
7. TITLES: Greek, the concrete content with the names people search for, no emoji, no hype, unique on the blog.
8. «## OFFTOPIC <index> <id> — title — reason»: no relation to science, mathematics, education, history, language or technology, or a momentary party-political comment. Be sparing. Religion: never OFFTOPIC, never DRAFT.
9. DUPLICATES: append every decision at once to S/ak_dup.txt («delete<TAB>keep<TAB>reason») and read this file first; compare with the whole blog (all14.json): many of these subjects have a second article.
10. OLD blocks: edits are applied before the automatic unwrapping of google.com/search links and before comments are stripped; keep any <!--more--> or <a name='more'></a> inside an OLD block. For a whole-body replacement use the shortest possible unique OLD blocks one after the other. Honest user agent «eisatopon-image-research/1.0» in every request, also in test scripts and browsers: never a browser user agent, never consent cookies, no bypass of bot checks.

'''
t=t[:i]+new+t[j:];t=re.sub(r'\nLIVENESS LIST[^\n]*','',t)
for b in(1,2,3):
    n=len(open(f'/home/user/eisatopon-next/blog-tools/batches/ak{b}/ids.txt').read().split())
    x=t.replace('sk1',f'ak{b}').replace('sk_index','ak_index').replace('all6.json','all14.json').replace('«Σκάκι»','«Άρθρα»')
    x=re.sub(r'batch ak\d: \d+ posts',f'batch ak{b}: {n} posts',x).replace('lists all 260 posts','lists all 159 posts').replace('all 31,176 live posts, 30 Dec evening','all live posts, 31 Dec morning')
    open(S+f'ak{b}_brief.md','w').write(x);open(S+f'zbak{b}.sh','w').write(open(S+'zbsk1.sh').read().replace('sk1',f'ak{b}').replace(' ABC',' ABCD'))
