import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='2064184782367804075'
o=json.load(open(f'b58/{pid}.json'))
s=re.findall(r'<img[^>]*src="([^"]+)"',o['content'])[0]
pdf='https://users.sch.gr/mipapagr/images/grifoi_250_mathmagic_2016.pdf'
img=f'<div style="text-align:center;margin:8px 0 12px;"><a href="{pdf}" target="_blank" rel="noopener"><img src="{s}" alt="Εξώφυλλο του βιβλίου «250+ Μαθηματικοί γρίφοι, σπαζοκεφαλιές και παράδοξα για δύσκολες ώρες» του Αθανάσιου Δρούγα" style="width:361px;max-width:100%;height:auto;border-radius:8px;" border="0"/></a></div>'
title='250+ Μαθηματικοί γρίφοι, σπαζοκεφαλιές και παράδοξα για δύσκολες ώρες – Αθανάσιος Δρούγας (pdf)'
desc='Η συλλογή «250+ Μαθηματικοί γρίφοι, σπαζοκεφαλιές και παράδοξα για δύσκολες ώρες» του Αθανάσιου Δρούγα, με υποδείξεις, σε ελεύθερο αρχείο pdf.'
body=P('Μια μεγάλη συλλογή από μαθηματικούς γρίφους, σπαζοκεφαλιές και παράδοξα, με υποδείξεις, από τον Αθανάσιο Δρούγα.')+img+'<p style="text-align:center;margin:0 0 12px;font-size:15px;color:#5b6b7a;"><i>Κάντε κλικ στο εξώφυλλο για να ανοίξετε το βιβλίο (pdf).</i></p>'
info=[('Τίτλος','250+ Μαθηματικοί γρίφοι, σπαζοκεφαλιές και παράδοξα για δύσκολες ώρες – μετά υποδείξεων Ευρετικής'),('Συγγραφέας','Αθανάσιος Δρούγας'),('Έκδοση','2016–2017, από το ιστολόγιο «μαθη…μαγικά»')]
links=[('📄 Άνοιγμα του βιβλίου (pdf)',pdf)]
assert len(desc)<=180,len(desc)
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Βιβλία',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b58/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b58/new.json','w'),ensure_ascii=False); print(len(out))
