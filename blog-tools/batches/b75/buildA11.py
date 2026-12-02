import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='1872512496578117548'
o=json.load(open(f'b75/{pid}.json'))
src=re.findall(r'<img[^>]*src="([^"]+)"',o['content'])[0]
title='Φεστιβάλ Γρίφων 2022: Από το Καστελλόριζο στην Αθήνα (16–18 Δεκεμβρίου 2022)'
desc='Το Φεστιβάλ Γρίφων 2022, «Από το Καστελλόριζο στην Αθήνα», με παιχνίδια, εκθέσεις και διαγωνισμούς γρίφων στη Βιβλιοθήκη της Βουλής, 16–18 Δεκεμβρίου 2022.'
body=P('Το Φεστιβάλ Γρίφων 2022, με τίτλο «Από το Καστελλόριζο στην Αθήνα», έγινε από τις $16$ ως τις $18$ Δεκεμβρίου $2022$ στη Βιβλιοθήκη της Βουλής (πρώην Δημόσιο Καπνεργοστάσιο), στην Αθήνα, με παιχνίδια, εκθέσεις και διαγωνισμούς γρίφων. Η είσοδος ήταν ελεύθερη.')+f'<div style="text-align:center;margin:8px 0 10px;"><img src="{src}" alt="Αφίσα του Φεστιβάλ Γρίφων 2022: Από το Καστελλόριζο στην Αθήνα, Βιβλιοθήκη της Βουλής, 16–18/12" style="width:600px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
info=[('Πότε','16–18 Δεκεμβρίου 2022'),('Πού','Βιβλιοθήκη της Βουλής (πρώην Δημόσιο Καπνεργοστάσιο), Λένορμαν 218, Αθήνα'),('Τι','Παιχνίδια, εκθέσεις και διαγωνισμοί γρίφων'),('Είσοδος','Ελεύθερη')]
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Γρίφοι',body,info,None,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert len(desc)<=180 and 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b75/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b75/new.json','w'),ensure_ascii=False); print(len(out))
