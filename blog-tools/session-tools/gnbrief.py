"""gnbrief.py: οδηγίες για τις παρτίδες gn1–gn3 (ετικέτα «Γνωρίζετε ότι»)."""
import re
S='/tmp/claude-0/s/436192197584/scratchpad/';t=open(S+'sk1_brief.md').read()
i=t.index('CHESS POSTS (label');j=t.index('PROBLEMS, EXERCISES, RIDDLES')
new='''«DID YOU KNOW» POSTS (label «Γνωρίζετε ότι»; the posts already have their label: no «## LABELS» section). 2025–26: short surprising facts about mathematics, physics, history, language, technology, biology, people; many come from social media or are AI-assisted. The point of such a post is that the fact is TRUE.
0. LINKS: S/q/gnlink.json (S = the scratch dir) = [url, status, content type, final url, title or first bytes, posts]; while the check runs, single results are in S/q/gnl/*.json.
1. THE CLAIM FIRST. For every post find the source of the main claim (paper, museum, archive, encyclopedia, official page; Snopes, Quote Investigator, Wikipedia «List of common misconceptions» for the well-known legends). Classify: true / true with corrections / legend / false. Legend or false: turn the post into a correct one by edits if that is interesting («Ο μύθος … και τι ξέρουμε»), otherwise DRAFT. Typical traps: invented quotations of Einstein, Newton, Descartes, Tesla, Feynman; «ο μοναδικός», «ο πρώτος», «ο μεγαλύτερος στον κόσμο»; wrong year of an anecdote; a film still or AI picture presented as a historical photo; the pyramid and the speed of light (state it as coincidence); records that have been beaten since.
2. NUMBERS: recompute everything; time-dependent values with their date (December 2026).
3. PICTURES: look at every one. Say what the picture really is: photograph (who, when, where, credit), reconstruction, artist's impression, AI-made. AI pictures as «historical photo» or «portrait» of a real person, or with wrong labels/garbled letters → «## IMG <index>» and remove by an edit, or replace by a real free picture (Wikimedia Commons with the credit line; give the FILE URL and save a copy as S/gnnew/<batch>_<index>.jpg, max 960 px wide, one download at a time, on 429 wait 10 s) or by a simple exact inline SVG. A post must not depend on a picture that says something false.
4. Dead GIFs/pictures (S/q/gnimgbad.json; try the original address once): the post without other substance → «## DEADLINK <index>»; with good text → remove the dead picture by an edit.
5. TITLES: say the fact as a question or statement with the words people search for («Γιατί ο Πύργος του Άιφελ ψηλώνει έως 15 cm το καλοκαίρι»), no «Γνωρίζετε ότι», no emoji, no hype, no category prefix. If the title is itself the wrong claim, correct it.
6. «Σαν σήμερα» → the full date. Bilingual posts keep both languages, corrected alike.
7. The frame «ΓΝΩΡΙΖΑΤΕ ΟΤΙ…; | 06» of the December 2026 series is the owner's design: keep it.
8. DUPLICATES: the same fact told twice in the blog (all10.json) → keep the better one. Append every decision at once to S/gn_dup.txt («delete<TAB>keep<TAB>reason») and read this file before you decide.
9. OLD blocks: edits are applied before the automatic unwrapping of google.com/search links and before comments are stripped; keep any <!--more--> or <a name='more'></a> that is inside an OLD block.

'''
t=t[:i]+new+t[j:];t=re.sub(r'\nLIVENESS LIST[^\n]*','',t)
for b in(1,2,3):
    n=len(open(f'/home/user/eisatopon-next/blog-tools/batches/gn{b}/ids.txt').read().split())
    x=t.replace('sk1',f'gn{b}').replace('sk_index','gn_index').replace('all6.json','all10.json').replace('«Σκάκι»','«Γνωρίζετε ότι»')
    x=re.sub(r'batch gn\d: \d+ posts',f'batch gn{b}: {n} posts',x).replace('lists all 260 posts','lists all 164 posts').replace('all 31,176 live posts, 30 Dec evening','all 31,069 live posts, 30 Dec night')
    open(S+f'gn{b}_brief.md','w').write(x);open(S+f'zbgn{b}.sh','w').write(open(S+'zbsk1.sh').read().replace('sk1',f'gn{b}'))
