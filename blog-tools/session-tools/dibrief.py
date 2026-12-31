"""dibrief.py: οδηγίες για τις παρτίδες di1–di3 (ετικέτα «Διάφορα»)."""
import re
S='/tmp/claude-0/s/436192197584/scratchpad/';t=open(S+'sk1_brief.md').read()
i=t.index('CHESS POSTS (label');j=t.index('PROBLEMS, EXERCISES, RIDDLES')
new='''MISCELLANEOUS POSTS (label «Διάφορα»; the posts already have their label: no «## LABELS» section). Everything that fitted nowhere: curiosities, photographs of places, nature, technology, health, language, sport, school news, politics 2012, book and software tips, copied newspaper articles, events.
0. LINKS: S/q/dilink.json (S = the scratch dir) = [url, status, content type, final url, title or first bytes, posts]; while the check runs, single results are in S/q/dil/*.json.
1. For every post decide first: KEEP (science, mathematics, education, history, language, a real curiosity with a checkable fact, a useful tool that still works) / DEADLINK (dead main content, passed event or offer without lasting content) / DRAFT (false or invented, cannot be repaired) / OFFTOPIC.
2. «## OFFTOPIC <index> <id> — title — reason»: the post has no relation to science, mathematics, education, history, language or general knowledge, or it is a momentary political/personal comment of 2012, an advertisement, or a health/finance claim without scientific basis. No edits needed; the owner decides (deletion proposal). Be sparing: a good curiosity stays. Posts about religion or God: never OFFTOPIC, never DRAFT; text, facts and layout only.
3. FACTS: the main claim of every kept post must be true: find the source (official site, museum, paper, encyclopedia, Snopes and similar for viral pictures). «το μεγαλύτερο/ψηλότερο/πρώτο στον κόσμο», «όγδοο θαύμα»: check who holds the record in December 2026. Numbers, distances, dates recomputed or sourced; time-dependent data with their date.
4. VIRAL PICTURES: is the place real, the caption right, the picture unedited? AI-made or manipulated → say so or replace/remove by an edit; a real free picture from Wikimedia Commons (FILE URL + credit line; copy to S/gnnew/<batch>_<index>.jpg, max 960 px; one download at a time; on 429 wait 10 s, stop after 4 tries) or a simple exact inline SVG may replace a wrong one. «## IMG <index>».
5. COPIED ARTICLES (newspapers, other sites) with credit: keep the credit, correct facts, typos, broken layout; do not rewrite. If the original link is dead: remove the link, keep the name of the source. Without any credit: say it in NOTES.
6. HEALTH/medicine: only what a recognised source supports, plus «Δεν αντικαθιστά τη συμβουλή γιατρού»; otherwise DRAFT.
7. PERSONAL DATA: names, phone numbers, e-mails, addresses of private persons, photographs of pupils: do not copy them into the report; write «## PRIVACY <index>» with one neutral sentence; remove private phone numbers and e-mails by an edit (OLD block necessarily quotes them: keep OLD as short as possible).
8. TITLES: the concrete content in the words people search for, no emoji, no «Διάφορα», no hype, unique on the blog. English posts → Greek.
9. Bare pictures/GIFs/videos: 40–100 checked Greek words. Dead GIF/picture: S/q/diimgbad.json (try the original address once).
10. DUPLICATES: append every decision at once to S/di_dup.txt («delete<TAB>keep<TAB>reason») and read this file first; compare with the whole blog (all13.json).
11. OLD blocks: edits are applied before the automatic unwrapping of google.com/search links and before comments are stripped; keep any <!--more--> or <a name='more'></a> inside an OLD block. Honest user agent in every request, also in test scripts: never a browser user agent, never consent cookies.

'''
t=t[:i]+new+t[j:];t=re.sub(r'\nLIVENESS LIST[^\n]*','',t)
for b in(1,2,3):
    n=len(open(f'/home/user/eisatopon-next/blog-tools/batches/di{b}/ids.txt').read().split())
    x=t.replace('sk1',f'di{b}').replace('sk_index','di_index').replace('all6.json','all13.json').replace('«Σκάκι»','«Διάφορα»')
    x=re.sub(r'batch di\d: \d+ posts',f'batch di{b}: {n} posts',x).replace('lists all 260 posts','lists all 197 posts').replace('all 31,176 live posts, 30 Dec evening','all live posts, 31 Dec morning')
    open(S+f'di{b}_brief.md','w').write(x);open(S+f'zbdi{b}.sh','w').write(open(S+'zbsk1.sh').read().replace('sk1',f'di{b}'))
