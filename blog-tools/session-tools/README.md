# Εργαλεία συνεδρίας (αντίγραφο του scratchpad της προηγούμενης συνεδρίας)

Τα scripts έχουν σκληροκωδικοποιημένη τη διαδρομή `/tmp/claude-0/s/031302909318/scratchpad`.
Σε νέα συνεδρία: αντιγράψτε τα στο νέο scratchpad ($S) και αντικαταστήστε τη διαδρομή:

    cp -r blog-tools/session-tools/* $S/ && sed -i "s#/tmp/claude-0/s/031302909318/scratchpad#$S#g; s#/tmp/claude-0/s/031302909318/#$(dirname $S)/#g" $S/*.py $S/*.sh $S/*.cjs $S/*.md

(οι εικόνες κάθε παρτίδας πάνε στο `$(dirname $S)/<batch>i`.)

Ροή ανά παρτίδα (βλ. docs/blog-handoff.md για τους κανόνες):
- `cd blog-tools; POSTS=$S/posts.json TL=420 python3 lprep.py "Μαθηματικές Ολυμπιάδες" batches/<b> 50 > $S/lp<b>.txt` (όχι pipe σε head)
- `cd $S && python3 dump.py <b>`; `cd batches/<b> && python3 $S/lk29.py > $S/lk<b>.txt`; `(cd batches; python3 $S/dupa.py <b>)`; `python3 $S/txt.py $(seq 0 24) > $S/<b>_txt_AB.txt` (και 25–49 → _CD)
- brief από το mo5_brief.md (αλλαγή ονόματος παρτίδας, ύποπτα, λίστα συνδέσμων), 2 subagents (AB, CD)
- συναρμολόγηση: <b>_ty.json, <b>_img.json, _t<b>.py (TITLE, D), _d<b>a.py (SKIP/DRAFT/DELS/EXTDEL όπως _dmo5a.py)
- build: `sed 's/ta15_ty.json/<b>_ty.json/;s/ta15_img.json/<b>_img.json/' _dta15b0.py > _d<b>b0.py; head -18 _df8b.py > _d<b>b.py; cat _d<b>b0.py >> _d<b>b.py; sed "s/kb2/<b>/g" _hkb2.py > _h<b>.py; cat _d<b>a.py _hlp.py _d<b>b.py > _d<b>.py; (cd blog-tools && git checkout -- userimgs/usage.json); (cat _h<b>.py _d<b>.py; echo; cat _m21.py _t<b>.py; echo; cat _l21.py) > build<b>.py`, μετά patch: `c=j['content']` → `c=KX(PREKX.get(k,lambda x:x)(j['content']))` και πριν από `\ndef GEN(c):` εισαγωγή katex2tex/prekx_frag/`PREKX={}`· τρέξιμο στο batches/<b>
- έλεγχοι: postchk.py, tdiff.py, kxloss.py <b>
- δημοσίευση: pubmo2.py (με sed mo2→<b>), μετά `xargs -0 python3 review/purge/delposts.py 2026-12-16<γράμμα> < del.args`
- browser: chkrun.sh <b> (background), anchk.py <b>
