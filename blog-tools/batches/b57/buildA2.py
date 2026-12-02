import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='1753786908942212884'
o=json.load(open(f'b57/{pid}.json'))
s=re.findall(r'<img[^>]*src="([^"]+)"',o['content'])[0]
pdf='https://dept.math.lsa.umich.edu/mathclub/winter2023/021623.pdf'
img=f'<div style="text-align:center;margin:8px 0 12px;"><a href="{pdf}" target="_blank" rel="noopener"><img src="{s}" alt="Αφίσα της ομιλίας «The word problem and the isoperimetric problem» του Teddy Weisman στο Math Club του Πανεπιστημίου του Μίσιγκαν" style="width:600px;max-width:100%;height:auto;border-radius:8px;" border="0"/></a></div>'
title='Math Club του Πανεπιστημίου του Μίσιγκαν: «The word problem and the isoperimetric problem»'
desc='Αφίσα της ομιλίας του Teddy Weisman «The word problem and the isoperimetric problem» στο Math Club του Πανεπιστημίου του Μίσιγκαν, 16 Φεβρουαρίου 2023.'
body=P('Μια όμορφη αφίσα από το Math Club του Πανεπιστημίου του Μίσιγκαν, για την ομιλία του Teddy Weisman με θέμα «The word problem and the isoperimetric problem» (Το πρόβλημα των λέξεων και το ισοπεριμετρικό πρόβλημα).')+img+'<p style="text-align:center;margin:0 0 12px;font-size:15px;color:#5b6b7a;"><i>Κάντε κλικ στην αφίσα για να την ανοίξετε σε μεγάλο μέγεθος (pdf).</i></p>'
info=[('Ομιλητής','Teddy Weisman'),('Πότε','Πέμπτη 16 Φεβρουαρίου 2023, 4 μ.μ.'),('Πού','Αίθουσα EH1360, Πανεπιστήμιο του Μίσιγκαν'),('Διοργάνωση','Math Club, Τμήμα Μαθηματικών του Πανεπιστημίου του Μίσιγκαν')]
links=[('📄 Η αφίσα (pdf)',pdf)]
assert len(desc)<=180
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Γρίφοι',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b57/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b57/new.json','w'),ensure_ascii=False); print(len(out))
