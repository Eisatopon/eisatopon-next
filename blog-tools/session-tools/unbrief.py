import json,re,os
S='/tmp/claude-0/s/436192197584/scratchpad/'
L=json.load(open(S+'q/unlink.json')) if os.path.exists(S+'q/unlink.json') else {'R':{},'P':{}};R,P=L['R'],L['P'];V={}
for v in json.load(open(S+'q/unvid.json')):
    if v[1]!='img':V.setdefault(v[0],[]).append(f'{v[1]} -> {v[2]} {v[3]}')
U=json.load(open(S+'q/un.json'));VI={U[k]['id']:x for k,x in V.items()};O={p['id']:p for p in U}
LB='; '.join(l for l,n in json.load(open(S+'q/labels.json')) if n>=10 and l!='Πνευματικοί Λόγοι')
base=open(S+'ma10_brief.md').read()
extra=f'''THESE POSTS HAVE NO LABEL AT ALL. For every kept post add a line in one section "## LABELS": "- <index>: Label1 | Label2" with 1–3 labels, chosen ONLY from this list, spelled exactly like here:
{LB}
Pick what the content really is (a riddle → Γρίφοι; an integral → Ολοκληρώματα; geometry → Γεωμετρία plus Κύκλος/Τρίγωνα/Τετράγωνα/εμβαδόν…; a class label such as «Β Λυκείου» only for real exercises of that class; a contest only with the contest named in the post). Never «Πνευματικοί Λόγοι», never a new label.

PROBLEMS, EXERCISES, RIDDLES (most of this job; often the statement is only in a picture):
- Read the picture, type the full Greek statement with LaTeX in a <div> under the picture (never inside div.separator), English statements → Greek. The picture stays.
- Solve it yourself and check with a script (sympy, brute force, coordinates). The statement must be right, have a solution, and the picture must agree with it; ambiguous → make the statement precise by a small edit; wrong and not repairable → DRAFT.
- No answer in the post → add it, computed, with a short reasoning (2–6 lines) in <details><summary>Απάντηση</summary>…</details>. If the post already links to or contains a solution, check it; do not add a second one.
- The answer never appears in the title, the description or the alt text.
- «Το ολοκλήρωμα της ημέρας»: value checked numerically (mpmath), a short solution in <details>; the title says what integral it is, e.g. «Ολοκλήρωμα της ημέρας: ∫ …» in words or simple Unicode, not only a date.
- Series such as «Τεστ εξάσκησης για…», «Μαθηματικά κατεύθυνσης Γ΄ Λυκείου»: keep the class and subject in the title; PDF alive → describe exactly what it contains.
- Titles that say nothing («Απ' όλα μέσα», «Βιτρό», «📘») → concrete title, unique on the blog (check against all5.json).

'''
for b in range(1,11):
    ids=open(f'/home/user/eisatopon-next/blog-tools/batches/un{b}/ids.txt').read().split();o=[]
    for k,i in enumerate(ids):
        ls=[(R.get(u,'?').split('\t'),u) for u in P.get(i,[])];x=[f'  {s[0]} | {u} | {s[1] if len(s)>1 else ""}' for s,u in ls]+['  video '+v for v in VI.get(i,[])]
        if x:o.append(f'#{k} {i}\n'+'\n'.join(x))
    open(S+f'un{b}_links.txt','w').write('\n'.join(o)+'\n')
    t=base.replace('ma10',f'un{b}').replace('/436192197584/un','/436192197584/scratchpad/un')
    t=re.sub(r'label «Μαθηματικά», batch un\d+: \d+ posts',f'posts WITHOUT label, batch un{b}: {len(ids)} posts',t)
    t=t.replace('THE BATCH IS MIXED (label «Μαθηματικά»: articles, pictures, videos, sites, announcements, jokes, 2010–2026).',extra+'THE BATCH IS MIXED (problems, riddles, pictures, videos, documents, articles, 2010–2026).')
    t=t.replace('ma_index.txt lists all 1027','un_index.txt lists all 1006').replace('all4.json (all 31,787 live posts, 30 Dec:','all5.json (all 31,447 live posts, 30 Dec evening:').replace('all4.json','all5.json')
    t='\n'.join(l for l in t.split('\n') if not l.startswith('Already decided'))
    t=re.sub(r'Batches ma1–ma2 are finished: never keep[^\n]*','',t)
    open(S+f'un{b}_brief.md','w').write(t)
    open(S+f'zbun{b}.sh','w').write(open(S+'zbma10.sh').read().replace('ma10',f'un{b}'))
print('ok');b=open(S+'un1_brief.md').read()
print(len(b));print([l[:160] for l in b.split('\n') if re.search(r'\bma\d|Eisatopon»|all[34]\.json|Μαθηματικά»',l)])
