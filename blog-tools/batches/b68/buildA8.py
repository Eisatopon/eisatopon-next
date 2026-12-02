import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='3169027763989103711'
o=json.load(open(f'b68/{pid}.json'))
S=re.findall(r'<img[^>]*src="([^"]+)"',o['content'])
def img(s,w,alt,link=None):
  i=f'<img src="{s}" alt="{alt}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/>'
  if link: i=f'<a href="{link}" target="_blank" rel="noopener">{i}</a>'
  return f'<div style="text-align:center;margin:8px 0 12px;">{i}</div>'
gg='https://www.geogebra.org/m/vand7erk';dr='https://drive.google.com/file/d/1gHh1_NOt1DJXQZglv-HnnQ63i1ev5-gu/view'
title='Χωρίς επικαλύψεις: Μπορεί μια λωρίδα χαρτιού να τυλίξει έναν κύβο; – με τον Κώστα Δόρτσιο'
desc='Μπορεί μια λωρίδα από δώδεκα τετράγωνα να τυλίξει έναν κύβο χωρίς επικαλύψεις; Ένα πρόβλημα του περιοδικού Quantum, με την ανάλυση του Κώστα Δόρτσιου.'
body=P('<b>Το πρόβλημα</b> (περιοδικό Quantum): είναι δυνατόν να τυλίξουμε έναν κύβο με το κομμάτι χαρτιού του σχήματος, έτσι ώστε να καλυφθεί ολόκληρη η επιφάνειά του χωρίς επικαλύψεις;')+img(S[0],197,'Λωρίδα χαρτιού από δώδεκα τετράγωνα σε σκάλα και δύο άνθρωποι μπροστά σε έναν κύβο')+P('Ο Κώστας Δόρτσιος γράφει σχετικά: «Απ’ ό,τι βλέπει κανείς, το χαρτί που θα σκεπάσει τις έξι έδρες ενός κύβου, δηλαδή έξι τετράγωνα, αποτελείται από δώδεκα τετράγωνα. Άρα για κάθε έδρα του κύβου θα χρειαστούν δύο τετράγωνα! Όμως πώς είναι δυνατόν δύο τετράγωνα από τα δώδεκα να καλύψουν μια έδρα; Ή ακόμα, πώς είναι δυνατόν τα δώδεκα ίσα τετράγωνα να μετασχηματιστούν έτσι ώστε να καλύψουν τις έξι έδρες, χωρίς να κοπεί η λωρίδα;»')+img(S[2],400,'Μοντέλο GeoGebra: η λωρίδα διπλώνεται γύρω από τον κύβο',gg)+'<p style="text-align:center;margin:0 0 12px;font-size:15px;color:#5b6b7a;"><i>Κάντε κλικ στην εικόνα για να δείτε το αρχείο GeoGebra.</i></p>'
info=[('Πρόβλημα','Περιοδικό Quantum'),('Ανάλυση','Κώστας Δόρτσιος'),('Υλικό','Άρθρο (pdf) και διαδραστικό αρχείο GeoGebra')]
links=[('📄 Η ανάλυση του Κ. Δόρτσιου (pdf)',dr),('🧊 Το αρχείο GeoGebra',gg)]
assert len(desc)<=180
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Κώστας Δόρτσιος',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b68/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b68/new.json','w'),ensure_ascii=False); print(len(out))
