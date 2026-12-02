import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='4880985569687794643'
o=json.load(open(f'b66/{pid}.json'))
s=re.findall(r'<img[^>]*src="([^"]+)"',o['content'])[0]
url='https://archive.org/details/straszewicz-mathematical-problems-and-puzzles/mode/2up'
img=f'<div style="text-align:center;margin:8px 0 12px;"><a href="{url}" target="_blank" rel="noopener"><img src="{s}" alt="Εξώφυλλο του βιβλίου Mathematical Problems and Puzzles from the Polish Mathematical Olympiads" style="width:581px;max-width:100%;height:auto;border-radius:8px;" border="0"/></a></div>'
title='Mathematical Problems and Puzzles from the Polish Mathematical Olympiads (Internet Archive)'
desc='Το κλασικό βιβλίο του S. Straszewicz με προβλήματα από τις Πολωνικές Μαθηματικές Ολυμπιάδες, διαθέσιμο για ανάγνωση στο Internet Archive.'
body=P('Μια κλασική συλλογή προβλημάτων από τις Πολωνικές Μαθηματικές Ολυμπιάδες, με λύσεις, από τον Stefan Straszewicz. Το βιβλίο είναι στα αγγλικά και διατίθεται για ανάγνωση στη ψηφιακή βιβλιοθήκη Internet Archive.')+img+'<p style="text-align:center;margin:0 0 12px;font-size:15px;color:#5b6b7a;"><i>Κάντε κλικ στο εξώφυλλο για να ανοίξετε το βιβλίο στο Internet Archive.</i></p>'
info=[('Συγγραφέας','Stefan Straszewicz'),('Περιεχόμενο','Προβλήματα και λύσεις από τις Πολωνικές Μαθηματικές Ολυμπιάδες'),('Γλώσσα','Αγγλικά'),('Πού','Internet Archive (archive.org)')]
links=[('📖 Ανάγνωση στο Internet Archive',url)]
assert len(desc)<=180
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Βιβλία',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b66/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b66/new.json','w'),ensure_ascii=False); print(len(out))
