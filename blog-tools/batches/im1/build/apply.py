import json,re,sys,base64,html
sys.path.insert(0,'.');import bl
from concurrent.futures import ThreadPoolExecutor as E
O='/tmp/claude-0/s/436192197584/scratchpad/im1/'
P=json.load(open('batches/im1/before.json'));A=json.load(open('batches/im1/build/alts.json'))
R={'nu1_30':[('Η εικόνα είναι καλλιτεχνική αναπαράσταση της σελίδας 341 του «χαμένου τετραδίου» (lost notebook), την οποία ο Ramanujan έγραψε','Οι σχέσεις της εικόνας προέρχονται από τη σελίδα 341 του «χαμένου τετραδίου» (lost notebook), την οποία ο Ramanujan έγραψε'),(' Στην αναπαράσταση της εικόνας ορισμένα ψηφία του πρωτοτύπου δεν έχουν αποδοθεί σωστά.','')],
'nu5_18':[(' (Προσοχή στο σχήμα: ο −13,333… με περίοδο το 3 ισούται με −40/3, άρα είναι ρητός και η σωστή του θέση είναι στο ℚ, όχι έξω από αυτό.)',' Για παράδειγμα, ο −13,333… με περίοδο το 3 ισούται με −40/3, άρα είναι ρητός.')],
'nu6_26':[('Διορθώσεις στον πίνακα: το $6$ διαβάζεται roku, το $8$ hachi και το $21$ γράφεται 二十一. Στην','Οι ενδιάμεσοι αριθμοί σχηματίζονται με σύνθεση, π.χ. το $21$ γράφεται 二十一. Στην'),('από το 0 ως το 10¹²: χαρακτήρες, ανάγνωση και διορθώσεις.','από το 1 ως το 10¹²: χαρακτήρες και ανάγνωση.')],
'nu6_28':[('<div style="text-align: justify;">Διόρθωση στην εικόνα: στη γραμμή $1, 13, 78, \\dots$ ο αριθμός $186$ πρέπει να είναι $286$.</div>','')],
'nu1_16':[('στο κινούμενο σχήμα','στην εικόνα')]}
def f(k):
    p=P[k];c=p['content'];q=bl.get(p['id'])
    if html.escape(A[k],quote=True)[:60] in q['content']: return k,p['url'],'data:image' in q['content'],'already',re.findall(r'<img[^>]*?src="([^"]{0,60})',q['content'])[0]
    assert q['content']==c,k
    for a,b in R.get(k,[]): assert c.count(a)>=1,(k,c.count(a),a[:50]); c=c.replace(a,b)
    u='data:image/jpeg;base64,'+base64.b64encode(open(O+k+'.jpg','rb').read()).decode()
    w=680 if k!='nu7_24' else 560
    new=f'<img loading="eager" fetchpriority="high" border="0" alt="{html.escape(A[k],quote=True)}" src="{u}" style="display:block;margin-left:auto;margin-right:auto;height:auto;width:{w}px;max-width:100%;"/>'
    m=re.search(r'<a\b[^>]*>\s*<img[^>]*>\s*</a>|<img[^>]*>',c);assert m
    c=c[:m.start()]+new+c[m.end():]
    bl.patch(p['id'],{'content':c});q=bl.get(p['id'])
    return k,p['url'],'data:image' in q['content'],q['content'].count('<img')==p['content'].count('<img'),re.findall(r'<img[^>]*?src="([^"]{0,60})',q['content'])[0]
r=list(E(5).map(f,P));json.dump([x[1] for x in r],open('batches/im1/urls.json','w'))
for x in r: print(x[0],x[2:])
