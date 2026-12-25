import sys,json,re
sys.path.insert(0,'.');import bl
B={}
def ed(i,R,t=None):
    p=bl.get(i);B[i]=p;json.dump(B,open('batches/nu14/ext-before.json','w'),ensure_ascii=False);c=p['content']
    for a,b in R: assert c.count(a)==1,(c.count(a),a); c=c.replace(a,b)
    d={'content':c}
    if t:d['title']=t
    bl.patch(i,d);print(i,bl.get(i)['content']==c);return c
ed('1826229540107349646',[('7928 = 89<sup>2</sup>&nbsp;- 7','7928 = 89<sup>2</sup>&nbsp;+ 7')],'Αριθμοί Friedman: Πίνακας με τους 72 αριθμούς που έχουν έως τέσσερα ψηφία')
ed('4006887657231254262',[('εμφανίζεται στον τρίτο τόμο του έργου, σχεδόν <strong data-end="1040" data-start="1022">στη σελίδα 379</strong>','προετοιμάζεται στον πρώτο τόμο του έργου, <strong data-end="1040" data-start="1022">στη σελίδα 379</strong> της πρώτης έκδοσης, και ολοκληρώνεται στον δεύτερο τόμο')])
f='batches/nu11/new-content.json';N=json.load(open(f));o=open('batches/nu11/ids.txt').read().split()
for k,R in ((14,[('από το $n=8$ ως το $n=384199200$</a>','από το n = 8 ως το n = 384199200</a>')]),(15,[('από το $n=2239277041$</a>','από το n = 2239277041</a>')])): N[o[k]]['content']=ed(o[k],R)
json.dump(N,open(f,'w'),ensure_ascii=False,indent=1)
