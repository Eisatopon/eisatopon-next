"""mpbox.py: κατεβάζει τα PDF του Box των mp1–mp3 (S/mpdf/<παρτίδα>_<k>_<n>.pdf) και φτιάχνει εικόνα των σελίδων 1–4."""
import json,re,html,subprocess as sp,os
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/436192197584/scratchpad/';os.makedirs(S+'mpdf',exist_ok=True);J=[]
for b in(1,2,3):
    for k,i in enumerate(open(f'batches/mp{b}/ids.txt').read().split()):
        c=json.load(open(f'batches/mp{b}/{i}.json'))['content']
        for n,u in enumerate(dict.fromkeys(re.findall(r'https?://(?:www|app)\.box\.(?:net|com)/s(?:hared)?/(?:static/)?(\w+)',c))):J.append((f'{S}mpdf/mp{b}_{k:02d}_{n}',u))
UA='eisatopon-image-research/1.0'
def g(j):
    f,u=j
    if not os.path.exists(f+'.pdf'):
        h=sp.run(['curl','-sL','-m','25','-A',UA,'https://app.box.com/s/'+u],capture_output=True).stdout.decode('utf8','replace')
        m=re.search(r'"typedID":"f_(\d+)"',h);n=re.search(r'og:title" content="([^"|]*)',h)
        if not m:return f[-7:],u,'ΔΕΝ',re.sub(r'\s+',' ',(re.search('<title>(.*?)</title>',h,re.S) or [0,''])[1])[:60]
        sp.run(['curl','-sL','-m','80','-A',UA,'-o',f+'.pdf',f'https://app.box.com/index.php?rm=box_download_shared_file&shared_name={u}&file_id=f_{m[1]}'])
        open(f+'.name','w').write(html.unescape(n[1]) if n else '')
    if not os.path.exists(f+'.jpg'):
        sp.run(['pdftoppm','-r','75','-l','4','-png',f+'.pdf',f+'_p'],stderr=sp.DEVNULL)
        p=sorted(x for x in os.listdir(S+'mpdf') if x.startswith(os.path.basename(f)+'_p'))
        if p:sp.run(['montage',*[S+'mpdf/'+x for x in p],'-tile','2x','-geometry','+4+4',f+'.jpg'])
    I=sp.run(['pdfinfo',f+'.pdf'],capture_output=True,text=True).stdout;m=re.search(r'Pages:\s+(\d+)',I)
    return f[-7:],u,open(f+'.name').read().strip() if os.path.exists(f+'.name') else '',m[1] if m else 'ΟΧΙ PDF'
with T(6) as t:
    for r in t.map(g,J):print(*r,flush=True)
print('ΤΕΛΟΣ',len(J))
