"""Επαναφορά PDF από το πρόχειρο (μόνο επιβεβαιωμένοι ζωντανοί σύνδεσμοι). Ίδιο πρότυπο με books1."""
import json,re,sys,os,html
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'../..');sys.path.insert(0,'../books1')
import light
cur=json.load(open('cur.json'))
def btn(u,t):
    return (f'<div style="text-align:center;margin:20px 0;"><a href="{u}" target="_blank" rel="nofollow noopener" '
            'style="display:inline-block;background:#1565c0;color:#ffffff;padding:12px 28px;border-radius:8px;font-weight:bold;text-decoration:none;font-size:17px;">'
            f'{t}</a></div>')
S={}
p='5378017568439412531';PDF='https://drive.google.com/file/d/0B9uh0VymSVrpTmo0MHBtU3QxT1U/view'
c=cur[p]['content'];s=re.search(r'<img[^>]*src="([^"]+)"',c).group(1)
body=('<p>Το βιβλίο <b>«Ασκήσεις Γεωμετρίας για Ερασιτέχνες»</b> (2005) του <b>Κώστα Βήττα</b>, αρχιτέκτονα και λάτρη της κλασικής Γεωμετρίας, γνωστού για τις πρωτότυπες ασκήσεις και τα λήμματά του.</p>'
 '<p>Περιέχει απαιτητικές ασκήσεις Ευκλείδειας Γεωμετρίας για όσους αγαπούν τα όμορφα γεωμετρικά προβλήματα.</p>'
 f'<div style="text-align:center;margin:16px 0;"><a href="{PDF}" target="_blank" rel="nofollow noopener"><img alt="Εξώφυλλο του βιβλίου του Κώστα Βήττα, Ασκήσεις Γεωμετρίας για Ερασιτέχνες" src="{s}" style="display:block;margin-left:auto;margin-right:auto;height:auto;width:360px;max-width:100%;" border="0"/></a></div>'
 +btn(PDF,'📥 Άνοιγμα του PDF')+
 '<p style="font-size:14px;color:#607d8b;">Πηγή: <a href="https://parmenides52.blogspot.com/p/ark.html" target="_blank" rel="nofollow noopener">Κιβωτός της Γεωμετρίας</a></p>')
S[p]={'title':'📚 Κώστας Βήττας: Ασκήσεις Γεωμετρίας για Ερασιτέχνες (PDF)',
 'content':light.build(light.WRAP+'\n'+body+'\n</article>','📚 Κώστας Βήττας: Ασκήσεις Γεωμετρίας για Ερασιτέχνες (PDF)',
 'Το βιβλίο του Κώστα Βήττα «Ασκήσεις Γεωμετρίας για Ερασιτέχνες» (2005) με απαιτητικές ασκήσεις Ευκλείδειας Γεωμετρίας. Δωρεάν σε PDF.')}
for v in S.values():
    a=light.audit(v['content']);assert not a['weakalt'] and not a['ext'] and not a['blog'],a
json.dump(S,open('new-content.json','w'),ensure_ascii=False,indent=1);open('ids.txt','w').write('\n'.join(S)+'\n');print(len(S))
