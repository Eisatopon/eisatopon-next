"""eibrief.py: οδηγίες για τις παρτίδες ei1–ei3 (ετικέτα «Αϊνστάϊν»), από το gn1_brief.md."""
import re
S='/tmp/claude-0/s/436192197584/scratchpad/';t=open(S+'sk1_brief.md').read()
i=t.index('CHESS POSTS (label');j=t.index('PROBLEMS, EXERCISES, RIDDLES')
new='''EINSTEIN POSTS (label «Αϊνστάϊν»; the posts already have their label: no «## LABELS» section). Photographs, quotations, anecdotes, short biographies, relativity articles, videos; many from social media or AI-assisted.
0. LINKS: S/q/eilink.json (S = the scratch dir) = [url, status, content type, final url, title or first bytes, posts]; while the check runs, single results are in S/q/eil/*.json.
1. QUOTATIONS are the main danger. For EVERY quotation look for the source: Wikiquote «Albert Einstein» (sections Quotes / Attributed / Misattributed), Quote Investigator, «The Ultimate Quotable Einstein» (Calaprice), the Collected Papers (einsteinpapers.press.princeton.edu), einstein-website.de. Traced → name the source and year in the text (letter to …, article …). Not traced → «αποδίδεται στον Αϊνστάιν, χωρίς πηγή» in the text AND not as a fact in the title. Known to be false → say so («δεν το είπε ο Αϊνστάιν»), name the real origin; such a post is worth keeping as a correction, otherwise DRAFT.
2. ANECDOTES (train ticket, driver giving the lecture, failing in mathematics, IQ 160, compound interest, bees, the dream about sledding, the refused presidency …): find out what is documented; tell a legend as a legend. IQ: he never took a known test. School: he was excellent in mathematics; the Aarau marks scale 1–6 with 6 best.
3. PHOTOGRAPHS: say who, where, when, photographer/archive, only from a source (Wikimedia Commons, AIP Emilio Segrè Archives, Caltech, ETH-Bibliothek, Library of Congress, Leo Baeck Institute, Getty/Bettmann description pages). Check names left to right. Colourised or AI-made/edited pictures must be called so; an AI «photo» presented as historical → «## IMG <index>», remove by an edit or replace by a real free picture (Commons FILE URL + credit line; copy to S/gnnew/<batch>_<index>.jpg, max 960 px, one download at a time, on 429 wait 10 s).
4. PHYSICS: formulas, numbers, dates of papers (Annalen der Physik 1905: 17:132 light quantum, 17:549 Brownian motion, 17:891 electrodynamics, 18:639 E=mc²; field equations 25 November 1915; eclipse 29 May 1919; Nobel prize for 1921 awarded in November 1922 for the photoelectric effect): check against the source, recompute. The term «γενική σχετικότητα» results of 2025–26: check the paper.
5. Bare pictures or one-line posts: 40–100 Greek words with checked facts. English texts → Greek.
6. The name in Greek running text: «Αϊνστάιν» (one accent form everywhere: Αϊνστάιν, not Αϊνστάϊν); in titles «Αϊνστάιν».
7. TITLES: the concrete content («Ο Αϊνστάιν με τον Λορέντζ στο Λέιντεν το 1921: …»), no emoji, no hype, no untraced quotation as a fact, unique on the blog.
8. Dead pictures/GIF/videos: S/q/eiimgbad.json; try the original address once; no other substance → «## DEADLINK <index>»; good text → remove the dead thing by an edit.
9. DUPLICATES: the same photograph or anecdote was posted several times (e.g. the picnic at the Oslofjord twice, Bohr, Gödel, Princeton) → keep the best; append every decision at once to S/ei_dup.txt («delete<TAB>keep<TAB>reason») and read this file first; compare also with the finished posts in all12.json.
10. OLD blocks: edits are applied before the automatic unwrapping of google.com/search links and before comments are stripped; keep any <!--more--> or <a name='more'></a> inside an OLD block.

'''
t=t[:i]+new+t[j:];t=re.sub(r'\nLIVENESS LIST[^\n]*','',t)
for b in(1,2,3):
    n=len(open(f'/home/user/eisatopon-next/blog-tools/batches/ei{b}/ids.txt').read().split())
    x=t.replace('sk1',f'ei{b}').replace('sk_index','ei_index').replace('all6.json','all12.json').replace('«Σκάκι»','«Αϊνστάϊν»')
    x=re.sub(r'batch ei\d: \d+ posts',f'batch ei{b}: {n} posts',x).replace('lists all 260 posts','lists all 152 posts').replace('all 31,176 live posts, 30 Dec evening','all 31,035 live posts, 31 Dec morning')
    open(S+f'ei{b}_brief.md','w').write(x);open(S+f'zbei{b}.sh','w').write(open(S+'zbsk1.sh').read().replace('sk1',f'ei{b}'))
