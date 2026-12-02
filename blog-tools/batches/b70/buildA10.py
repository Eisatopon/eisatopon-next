import json,re,sys
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import article
P=lambda t:f'<p style="margin:0 0 12px;">{t}</p>'
pid='1828999347687538558'
title='2ο Πανελλήνιο Διαδικτυακό Μαθητικό Μαθηματικό Φεστιβάλ (6–7 Απριλίου 2022)'
desc='Το βίντεο του 2ου Πανελλήνιου Διαδικτυακού Μαθητικού Μαθηματικού Φεστιβάλ, που έγινε στις 6 και 7 Απριλίου 2022.'
body=P('Στις $6$ και $7$ Απριλίου $2022$ έγινε το 2ο Πανελλήνιο Διαδικτυακό Μαθητικό Μαθηματικό Φεστιβάλ, για μαθητές, μαθήτριες και εκπαιδευτικούς. Μπορείτε να το παρακολουθήσετε στο παρακάτω βίντεο.')+'<div style="margin:18px auto;max-width:760px;"><iframe allowfullscreen="" loading="lazy" src="https://www.youtube.com/embed/abhb9FYq7Tc" style="aspect-ratio:16/9;border:0;border-radius:10px;height:auto;width:100%;" title="2ο Πανελλήνιο Διαδικτυακό Μαθητικό Μαθηματικό Φεστιβάλ"></iframe></div>'
info=[('Πότε','6 και 7 Απριλίου 2022'),('Πού','Διαδικτυακά'),('Για ποιους','Μαθητές, μαθήτριες και εκπαιδευτικούς')]
links=[('▶️ Το βίντεο στο YouTube','https://www.youtube.com/watch?v=abhb9FYq7Tc')]
content='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+article('Μαθηματικά',body,info,links,None)+'\n</article>\n'+f'<div class="eis-meta" data-desc="{desc}" style="display:none"></div>'
assert 'blog' not in re.sub(r'blogger\.googleusercontent','',content+title).lower()
out=json.load(open('b70/new.json')); out[pid]=dict(title=title,content=content)
json.dump(out,open('b70/new.json','w'),ensure_ascii=False); print(len(out))
