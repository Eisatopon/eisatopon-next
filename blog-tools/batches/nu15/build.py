import json,re,sys,html
sys.path.insert(0,'.');import bl
o=open('batches/nu15/ids.txt').read().split();C={i:json.load(open(f'batches/nu15/{i}.json')) for i in o}
def sub(c,pat,new):
    c2,n=re.subn(pat,lambda m:new,c,flags=re.S);assert n==1,(n,pat[:60]);return c2
T=['Παράξενοι αριθμοί: Γιατί ο 70 είναι ο μικρότερος και αν υπάρχει περιττός','Γιατί οι υπολογιστές μετρούν από το 0; Η θέση, η απόσταση και το επιχείρημα του Dijkstra','Υπερβατικοί αριθμοί: Τι γνωρίζουμε για τα e^π, π^e, π^π και e^e','Project Euler: Τα πρώτα 50 προβλήματα μαθηματικών και προγραμματισμού με συνδέσμους']
D=['Ο 70 έχει γνήσιους διαιρέτες με άθροισμα 74, αλλά κανένα υποσύνολό τους δεν δίνει 70. Τι είναι οι παράξενοι αριθμοί (weird numbers).','Γιατί στις περισσότερες γλώσσες προγραμματισμού ο πρώτος δείκτης είναι το 0: μετατόπιση από την αρχή, διαστήματα και το κείμενο του Dijkstra.','Οι π, e και e^π είναι υπερβατικοί. Τι έδειξε το θεώρημα Gelfond–Schneider, τι ανακοινώθηκε το 2026 για το e^e και τι μένει ανοιχτό.','Τι είναι το Project Euler και κατάλογος με τα 50 πρώτα προβλήματά του, από τα πολλαπλάσια του 3 και του 5 έως το 50ό.']
N={}
c=C[o[0]]['content'];c=sub(c,r'Μέχρι σήμερα δεν έχει ανακαλυφθεί κανένας\.','Μέχρι σήμερα δεν έχει ανακαλυφθεί κανένας, παρά την εκτεταμένη αναζήτηση με υπολογιστή.');N[o[0]]=c
c=C[o[1]]['content'];c=sub(c,r'\\\[\s*a\\leq i<b div="">','\\\\[\na\\\\leq i\\\\lt b\n\\\\]\n\n</div>'.replace('\\\\','\\'))
c=c.replace('0\\leq i&lt;n','0\\leq i\\lt n').replace('0\\leq i<n','0\\leq i\\lt n');c=sub(c,r'</b></div>\s*</article>','</article>');N[o[1]]=c
c=C[o[2]]['content']
c=sub(c,r'Και όμως, σήμερα δεν γνωρίζουμε αν τα:','Όταν γράφτηκε αυτή η ανάρτηση, δεν ήταν γνωστό αν οι αριθμοί:')
c=sub(c,r'είναι υπερβατικοί αριθμοί\.\s*Ίσως να μη μάθουμε ποτέ\.','είναι υπερβατικοί. Για τον \\(e^e\\) υπάρχει από τον Δεκέμβριο του 2026 απόδειξη ελεγμένη με υπολογιστή (δείτε την ενημέρωση στο τέλος).')
c=sub(c,r'κανένα γνωστό μαθηματικό εργαλείο δεν προσφέρει απάντηση, προς τα πάνω ή προς τα κάτω','το θεώρημα αυτό δεν δίνει απάντηση')
c=sub(c,r'🏆 Μια ιστορία με δύο νικητές, μία στα κρεμασμένα','Οι τρεις εικασίες του Hilbert')
c=sub(c,r'κατέταξε μαζί τρεις εικασίες τις οποίες θεωρούσε εξίσου δύσκολες:','μίλησε για τρεις εικασίες:')
c=sub(c,r'Δύο από τις τρεις έχουν πλέον λυθεί — το Τελευταίο Θεώρημα','Οι δύο λύθηκαν μέσα στον 20ό αιώνα: το Τελευταίο Θεώρημα')
c=sub(c,r'από τους Gelfond και Schneider, ήδη το 1934\.','πρώτα από τον Kuzmin το 1930 και γενικότερα από τους Gelfond και Schneider το 1934.')
c=sub(c,r'Το κείμενο αυτής της ανάρτησης γράφτηκε πριν από την ανακοίνωση\.','Τον ίδιο μήνα ο Andrew Sutherland του MIT επιβεβαίωσε, σύμφωνα με το <a href="https://mathworld.wolfram.com/TranscendentalNumber.html">MathWorld</a>, τον έλεγχο με υπολογιστή μιας απόδειξης ότι ο \\(e^e\\) είναι υπερβατικός. Για τους \\(\\pi^e\\) και \\(\\pi^\\pi\\) το MathWorld αναφέρει το ερώτημα ως ανοιχτό.')
N[o[2]]=c
c=C[o[3]]['content'];c=re.sub(r'(?<=[ ;"])--tw-[a-z-]+: [^;"]*;? ?','',c)
c=sub(c,r'<table class="grid"','<div style="text-align: justify;">Το Project Euler είναι ένας ιστότοπος με προβλήματα που συνδυάζουν μαθηματικά και προγραμματισμό. Παρακάτω είναι τα 50 πρώτα, με τους τίτλους τους στα αγγλικά και με σύνδεσμο για το καθένα. Η τελευταία στήλη δείχνει πόσοι το είχαν λύσει όταν γράφτηκε η ανάρτηση (Αύγουστος 2024).</div><table class="grid"')
N[o[3]]=c
json.dump(N,open('batches/nu15/n.json','w'),ensure_ascii=False)

W={}
for i,t,d in zip(o,T,D):
    c=re.sub(r'<!--(?!more).*?-->','',N[i],flags=re.S).rstrip()+f'\n<div class="eis-meta" data-desc="{html.escape(d,quote=True)}" style="display:none"></div>'
    assert c.count('<div')==c.count('</div>') or print(i,c.count('<div'),c.count('</div>')) is None
    assert len(t)<=95 and 60<=len(d)<=180,(len(t),len(d));W[i]={'title':t,'content':c}
json.dump(W,open('batches/nu15/new-content.json','w'),ensure_ascii=False,indent=1);json.dump([C[i]['url'] for i in o],open('batches/nu15/urls.json','w'))
if 'pub' in sys.argv:
    for i in o:
        assert bl.get(i)['content']==C[i]['content'];bl.patch(i,W[i]);print(i,bl.get(i)['title'])
