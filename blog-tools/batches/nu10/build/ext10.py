import sys,json,re
sys.path.insert(0,'.');import bl
B={}
def ed(i,R,t=None):
    p=bl.get(i);B[i]=p;json.dump(B,open('batches/nu10/ext-before.json','w'),ensure_ascii=False);c=p['content']
    for a,b in R: assert c.count(a)==1,(c.count(a),a); c=c.replace(a,b)
    d={'content':c}
    if t:d['title']=t
    bl.patch(i,d);print(i,bl.get(i)['content']==c)
ed('5487372968872776842',[('θα χρειαζόταν περίπου τον διπλάσιο χρόνο','θα χρειαζόταν περίπου τον μισό χρόνο'),
 ('ενός ανθρώπου που έκανε πράξεις δισεκατομμυρίων ψηφίων με το μυαλό του','ενός ανθρώπου που πολλαπλασίασε 100ψήφιους αριθμούς με το μυαλό του')])
ed('7900941890332850674',[('$10^{4.300}$ όροι','περίπου $10^{4321}$ όροι'),('$\\dfrac{1}{2log2}+\\dfrac{1}{3log3}+\\dfrac{1}{4log4}+$','$\\dfrac{1}{2\\ln2}+\\dfrac{1}{3\\ln3}+\\dfrac{1}{4\\ln4}+$')],'Πόσοι όροι της σειράς 1/(n ln n) χρειάζονται για να ξεπεράσει το άθροισμα το 10;')
