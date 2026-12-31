"""ilbrief.py: οδηγίες για τις παρτίδες il1–il3 (ετικέτα «Illusion»)."""
import re
S='/tmp/claude-0/s/436192197584/scratchpad/';t=open(S+'sk1_brief.md').read()
i=t.index('CHESS POSTS (label');j=t.index('PROBLEMS, EXERCISES, RIDDLES')
new='''OPTICAL ILLUSION POSTS (label «Illusion»; the posts already have their label: no «## LABELS» section). Mostly ONE picture without text, or one short question («Ποια γραμμή είναι μεγαλύτερη;»). The aim: the reader sees the picture, understands what to look at, and learns what is really there and why the eye is misled.
0. LINKS: S/q/illink.json (S = the scratch dir) = [url, status, content type, final url, title or first bytes, posts]; while the check runs, single results are in S/q/ill/*.json.
1. LOOK AT THE PICTURE ITSELF, large. MEASURE what the illusion claims with PIL/numpy: equal lengths or diameters (pixels), parallel or straight lines (fit), the same colour (RGB of both patches), number of black dots or faces, circle against spiral. Write in the Evidence what you measured. If the claim is false in this picture (lines really unequal, colours really different) → say so in the text, or DRAFT if nothing is left.
2. TEXT for every kept post (30–90 Greek words, more only when the subject has it): what to look at, a question for the reader, and in <details><summary>Απάντηση</summary> what is really there with the measured numbers, the NAME of the illusion (Müller-Lyer, Ponzo, Ebbinghaus/Titchener, Zöllner, Poggendorff, Hering, café wall, Hermann/scintillating grid, Kanizsa, Ehrenstein, Fraser spiral, Rubin, Penrose triangle, Schröder stairs, checker shadow, Munker–White, peripheral drift …), who described it and when — from a fetched source (Wikipedia, Michael Bach's site, the paper, Scholarpedia) — and the usual explanation, worded as it is known («η πιθανότερη εξήγηση»). Posts whose name you cannot establish: describe without a name; never invent a name, an artist or a year. The alt text describes the picture without giving the answer away.
3. AUTHOR of the picture (Kitaoka, Escher, Reutersvärd, Shepard, Gianni Sarcone, Viktoria Skye, Oscar Reutersvärd, street artists): only when a source or the signature in the picture says so. Keep existing credits.
4. MOVING pictures (GIF): check all frames; a dead one without other substance → «## DEADLINK <index>».
5. «Βρείτε το …» pictures (hidden animals, faces, differences): find it yourself and say in the answer where it is (e.g. «πάνω δεξιά, ανάμεσα στα κλαδιά»); check that it is there. If you cannot find it → say so in NOTES and do not write a location.
6. PICTURES that are only curious photos (perspective, sculptures, street painting): say what it is and where, only from a source; otherwise describe it plainly.
7. AI-made pictures: say so when it is evident and matters; an AI picture that does not show the illusion it claims → replace by a simple exact inline SVG (viewBox, max-width:100%) drawn by your script, or DRAFT.
8. TITLES: what the picture asks or shows + the name of the illusion when known: «Ψευδαίσθηση Ponzo: Ποια από τις δύο γραμμές είναι μεγαλύτερη;», «Αδύνατο τρίγωνο Penrose από ξύλο: Πού είναι το τέχνασμα;». No «ILLUSION:», no emoji, no answer in the title when the post asks a question, unique on the blog.
9. DUPLICATES: S/il_sim.txt lists pairs of similar pictures; the same picture or the same illusion in the same drawing → keep the better or larger one. The same illusion in clearly another drawing or application → both stay, unless one is a bare small picture. Append every decision at once to S/il_dup.txt («delete<TAB>keep<TAB>reason») and read this file before you decide; compare also with the finished posts in all11.json.
10. The blog's own diagrams with interactive scripts: test them.

'''
t=t[:i]+new+t[j:];t=re.sub(r'\nLIVENESS LIST[^\n]*','',t)
for b in(1,2,3):
    x=t.replace('sk1',f'il{b}').replace('sk_index','il_index').replace('all6.json','all11.json').replace('«Σκάκι»','«Illusion»')
    x=re.sub(r'batch il\d: \d+ posts',f'batch il{b}: 57 posts',x).replace('lists all 260 posts','lists all 171 posts').replace('all 31,176 live posts, 30 Dec evening','all 31,049 live posts, 31 Dec morning')
    open(S+f'il{b}_brief.md','w').write(x);open(S+f'zbil{b}.sh','w').write(open(S+'zbsk1.sh').read().replace('sk1',f'il{b}'))
