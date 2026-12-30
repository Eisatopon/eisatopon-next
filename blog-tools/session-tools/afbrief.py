"""afbrief.py: οδηγίες για τις παρτίδες af1–af3 (ετικέτα «Αριθμογρίφοι»), από το sk1_brief.md."""
import re
S='/tmp/claude-0/s/436192197584/scratchpad/';t=open(S+'sk1_brief.md').read()
i=t.index('CHESS POSTS (label');j=t.index('PROBLEMS, EXERCISES, RIDDLES')
new='''NUMBER PUZZLES (label «Αριθμογρίφοι»; the posts already have their label: no «## LABELS» section). Most posts are one picture with a title such as «Αριθμογρίφος Νο 392» and no text or answer.
0. Overview sheets with 20 pictures each: S/q/af<b>_sheet<n>.jpg (S = the scratch dir). Still open the single picture of every post: a number read wrongly is the worst defect here.
1. Read the numbers and their places twice. Put under the picture (separate <div>/<p>, never inside div.separator) the question as a full Greek sentence AND the data in words or in a small HTML table / LaTeX line, so that the riddle can be read without the picture («Στις τρεις πρώτες γωνίες … 7, 5, 3 και στο κέντρο 26 …»). If the text is already there and right, keep it. Remove the «pic.sopili.net» emoji pictures and the raw <img …> code inside alt texts and titles.
2. Find the rule with a SCRIPT: the rule must reproduce EVERY given number of the picture, not only some, and give the missing one. Write a small search program (sums, differences, products, quotients, squares, digit sums, digit swaps, concatenation, rows/columns/diagonals/opposite places, +constant, recurrences, letters of number words in English) and share it: /tmp/claude-0/s/436192197584/scratchpad/af_rule.py if you find it there, otherwise create your own afN<G>_rule.py. For cryptarithms, crosswords, magic shapes, target numbers, matchsticks: brute force over all cases; say whether the solution is unique; several solutions → make the question precise or say how many there are.
3. The answer in <details><summary>Απάντηση</summary>: the rule in one sentence, the check for each given group, the missing number. If two equally simple rules give different numbers (typical for «8+8=?» chains), give the simplest one and name the other in one line. Say «ένας κανόνας που ταιριάζει είναι…» when the rule is not forced by the data; never claim uniqueness that you did not prove. If a rule has as many free choices as there are data, it is not a rule: do not write it.
4. «Ποιος δεν ταιριάζει;»: a property that three have and the fourth does not; name the simplest one, mention a second reading if it points to another number.
5. No convincing rule after an honest search (script plus a short web search of the picture's numbers): no answer is written; keep the post with statement and data and list it under «## NOANSWER <index>» with what was tried. If the picture itself is wrong (contradictory data, a printed number that breaks the rule of all others) → say it and give the repaired number in the text only when the repair is unique; otherwise «## DRAFT <index>».
6. The text or the picture may already show an answer: check it with the rule.
7. TITLES: unique on the blog and in the job (af_index.txt, all7.json); no serial number («Νο 392» goes away), no emoji. Say what is seen, with the numbers of this riddle: «Ποιος αριθμός λείπει στο τρίγωνο με 7, 5, 3 και 26 στο κέντρο;», «Ποιος αριθμός δεν ταιριάζει: 54, 64, 81 ή 144;», «Αν 5+4 = 25 και 6+2 = 18, πόσο κάνει 8+1;». Never the answer. Start with a Greek word. Vary the wording.
8. DESC: the shape, the task and some of the numbers; never the answer or the rule.
9. DUPLICATES: same numbers = duplicate, even with other colours. The list of similar pictures is /tmp/claude-0/s/436192197584/scratchpad/af_sim.txt. Append one line for every post, as soon as you have read the picture, to /tmp/claude-0/s/436192197584/scratchpad/af_data_<batch><G>.tsv: «batch#index<TAB>post id<TAB>all numbers of the picture sorted, comma separated<TAB>shape or question<TAB>answer or ?». At the end compare your lines with all af_data_*.tsv files and with the finished riddles in all7.json. KEEP the post with the better text or the larger, clearer picture; DELETE the other. The same numbers but another question → both stay.
10. Cryptarithms and word sums: each letter another digit, first digit not 0; list all solutions by brute force.

'''
t=t[:i]+new+t[j:]
sizes={1:77,2:77,3:77}
for b in(1,2,3):
    x=t.replace('sk1',f'af{b}').replace('sk_index','af_index').replace('all6.json','all7.json').replace('«Σκάκι»','«Αριθμογρίφοι»')
    x=re.sub(r'batch af\d: \d+ posts',f'batch af{b}: 77 posts',x).replace('lists all 260 posts','lists all 231 posts').replace('all 31,176 live posts, 30 Dec evening','all 31,157 live posts, 30 Dec night')
    open(S+f'af{b}_brief.md','w').write(x)
    open(S+f'zbaf{b}.sh','w').write(open(S+'zbsk1.sh').read().replace('sk1',f'af{b}'))
