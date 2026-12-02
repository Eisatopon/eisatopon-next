import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='1241988567572100953'
o=json.load(open(f'b63/{pid}.json'))
s=re.findall(r'<img[^>]*src="([^"]+)"',o['content'])[0]
pdf='https://ambitiousbaba.com/wp-content/uploads/2020/06/AB-100-Puzzle-New-Pattern-PDF_Question-File.pdf'
img=f'<div style="text-align:center;margin:8px 0 12px;"><a href="{pdf}" target="_blank" rel="noopener"><img src="{s}" alt="Εξώφυλλο: 100 Questions Puzzle PDF" style="width:369px;max-width:100%;height:auto;border-radius:8px;" border="0"/></a></div>'
title='100 Questions Puzzle: συλλογή με 100 γρίφους λογικής (pdf, στα αγγλικά)'
desc='Συλλογή με 100 ερωτήσεις λογικής και γρίφους διάταξης, σε αρχείο pdf στα αγγλικά, όπως τη διαθέτει δωρεάν ο εκδότης της.'
body=P('Μια συλλογή με $100$ ερωτήσεις λογικής (γρίφους διάταξης, συλλογισμούς και παρόμοια προβλήματα), χρήσιμη για εξάσκηση. Το αρχείο είναι στα αγγλικά και το διαθέτει δωρεάν ο εκδότης του στον δικό του ιστότοπο.')+img+'<p style="text-align:center;margin:0 0 12px;font-size:15px;color:#5b6b7a;"><i>Κάντε κλικ στο εξώφυλλο για να ανοίξετε το αρχείο (pdf).</i></p>'
info=[('Περιεχόμενο','100 ερωτήσεις λογικής και γρίφοι διάταξης'),('Γλώσσα','Αγγλικά'),('Μορφή','Αρχείο pdf, από τον ιστότοπο του εκδότη')]
links=[('📄 Άνοιγμα του αρχείου (pdf)',pdf)]
assert len(desc)<=180
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Βιβλία',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b63/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b63/new.json','w'),ensure_ascii=False); print(len(out))
