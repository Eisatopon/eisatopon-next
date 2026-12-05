import json,sys,time
sys.path.insert(0,'..');import bl
P=json.load(open('/tmp/claude-0/s/897822146710/scratchpad/posts.json'))
M={'αρι':None,'συν':None,'θεω':'Θεωρήματα','ιστ':'Ιστορικά στοιχεία',
'Περιοδικό "Ευκλείδης"':'Περιοδικό Ευκλείδης','Γκέντελ':'Gödel','IQ':'IQ Test','IQ Challenge Question':'IQ Test',
'Ιστορικά σημειώματα':'Ιστορικά στοιχεία','μαθηματικά άρθρα':'Άρθρα','Τέχνες':'Τέχνη και Μαθηματικά',
'Βιογραφίες μαθηματικών':'Διάσημοι Μαθηματικοί','Augustin Cauchy':'Διάσημοι Μαθηματικοί',
'Θέματα Εισαγωγικών εξετάσεων':'Πανελλήνιες εξετάσεις','Πολυτεχνείο':'Πανελλήνιες εξετάσεις',
'Σενάρια μαθημάτων':'Σχέδια Μαθήματος','Αριθμο-σταυρόλεξα':'Αριθμογρίφοι','Μαγικοί κύβοι':'Μαγικά τετράγωνα',
'Επιστημονικά και Μαθηματικά Νέα':'Επιστήμη','Παγκύπριες εξετάσεις':'Κύπρος',"Βιντεομαθήματα Ανάλυσης Γ' Λυκείου:":'Video',
'Ιπποκράτης ο Χίος':'Ιστορικά στοιχεία','Tripos Mathematics':'Πανεπιστήμιο','Φυσικομαθηματική Σχολή':'Πανεπιστήμιο',
'Exam Papers':'Διαγωνίσματα','Εκδόσεις ΚΕΕ':'Βιβλία','Λογοτεχνία':'Βιβλία','Audiobook':'Βιβλία',
'ΑΣΕΠ':'Εκπαίδευση','PISA':'Εκπαίδευση','Διαθεματικά Μαθηματικά':'Εκπαίδευση',
'Απλά Μαθηματικά':'Μαθηματικά για Όλους','Math Bitesize':'Μαθηματικά για Όλους','Math in Movies':'Video'}
SPEC={'γρ':lambda t:'Πιθανότητες' if 'Σουλτάνος' in t else 'Αριθμοί',
      'Κοινωνία':lambda t:'Εκπαίδευση' if 'Equality' in t else 'Ιστορικά στοιχεία' if 'Σωκράτη' in t else 'DRAFT'}
assert set(M)|set(SPEC) <= {l for p in P for l in p['lab']}, set(M)-{l for p in P for l in p['lab']}
plan=[]
for p in P:
    if not any(l in M or l in SPEC for l in p['lab']): continue
    new=[];draft=False
    for l in p['lab']:
        if l in SPEC: r=SPEC[l](p['t'])
        elif l in M: r=M[l]
        else: r=l
        if r=='DRAFT': draft=True; r=l
        if r and r not in new: new.append(r)
    plan.append(dict(id=p['id'],t=p['t'],old=p['lab'],new=new,draft=draft))
json.dump(plan,open('plan.json','w'),ensure_ascii=False,indent=0)
print(len(plan),'posts;',sum(x['draft'] for x in plan),'draft')
if '--go' in sys.argv:
    done=set(l.split('\t')[0] for l in open('done.log')) if __import__('os').path.exists('done.log') else set()
    log=open('done.log','a')
    for x in plan:
        if x['id'] in done: continue
        cur=bl.get(x['id'])
        if cur['status']!='LIVE' or sorted(cur.get('labels',[]))!=sorted(x['old']): print('SKIP changed',x['id'],x['t'][:50]);continue
        if x['new']!=x['old']: bl.patch(x['id'],{'labels':x['new']})
        if x['draft']: bl.revert(x['id'])
        log.write(x['id']+'\tok\n');log.flush()
    print('done')
