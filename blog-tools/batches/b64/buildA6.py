import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='6275000215953486323'
title='Μαθη…μαγικά για διαγωνισμούς: βιβλίο με διαγωνιστικά μαθηματικά (pdf)'
desc='Το βιβλίο «Μαθη…μαγικά για διαγωνισμούς», με προβλήματα διαγωνιστικών μαθηματικών, για ανάγνωση online ή σε νέα καρτέλα.'
drive='1xl8eLREps1Yn9mPwoIi6RBP42B7fLZe6'
body=P('Το βιβλίο «Μαθη…μαγικά για διαγωνισμούς» περιέχει προβλήματα διαγωνιστικών μαθηματικών. Μπορείτε να το διαβάσετε παρακάτω· αν το αρχείο δεν εμφανίζεται σωστά, ανοίξτε το σε νέα καρτέλα από το κουμπί.')+f'<div style="text-align:center;margin:12px 0;"><iframe allow="autoplay" height="640" loading="lazy" src="https://drive.google.com/file/d/{drive}/preview" style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;" width="100%" title="Μαθη…μαγικά για διαγωνισμούς"></iframe></div>'
info=[('Τίτλος','Μαθη…μαγικά για διαγωνισμούς'),('Θέμα','Διαγωνιστικά μαθηματικά'),('Μορφή','Αρχείο pdf')]
links=[('📄 Άνοιγμα του βιβλίου σε νέα καρτέλα',f'https://drive.google.com/file/d/{drive}/view')]
assert len(desc)<=180
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Βιβλία',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b64/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b64/new.json','w'),ensure_ascii=False); print(len(out))
