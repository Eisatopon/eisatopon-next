import json,sys,re,os,glob,base64,urllib.parse,html
sys.path.insert(0,'.'); sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
import bl
from aifix import stmt_txt
from aifix_all import listall
BT='/home/user/eisatopon-next/blog-tools/batches'
rev={}
for f in glob.glob(BT+'/b*/new-content.json'):
    b=f.split('/')[-2]
    for pid in json.load(open(f)): rev[pid]=b
posts=listall(); json.dump(posts,open('/tmp/claude-0/sp/live_all2.json','w'),ensure_ascii=False)
live={p['id']:p for p in posts}
issues=[];urls=[];imgs=set();recon=[]
for pid,b in rev.items():
    p=live.get(pid)
    if not p: continue   # drafted later or deleted
    c=p['content']; t=p['title']; iss=[]
    if 'Πνευματικοί Λόγοι' in (p.get('labels') or []): continue
    if 'blog' in re.sub(r'blogger\.googleusercontent','',c+t).lower(): iss.append('BLOG-WORD')
    if re.search(r'href="[^"]*(blogspot|blog-post)',c): iss.append('BLOGSPOT-LINK')
    for s in re.findall(r'<img[^>]*src="([^"]+)"',c):
        if 'googleusercontent' not in s and 'bp.blogspot' not in s: iss.append('HOTLINK:'+s[:60])
        imgs.add(s)
    if 'img_proxy' in c: iss.append('IMG_PROXY')
    m=re.search(r'href="https://chatgpt\.com/\?q=([^"]+)"',c)
    sec=re.search(r'<section[^>]*>(.*?)</section>',c,re.S)
    if m and sec:
        pr=urllib.parse.unquote(m.group(1)).split(':\n\n',1)[1].split('\n\nΔώσε μου')[0]
        if pr!=stmt_txt(sec.group(1)): iss.append('AI-PROMPT-MISMATCH')
    elif 'eis-v2' in c and not m and 'eis-article' not in c: iss.append('NO-AI')
    for mm in re.findall(r'data-a="([^"]+)"',c):
        a=base64.b64decode(mm).decode()
        if not a.strip(): iss.append('EMPTY-ANSWERS')
    d=re.search(r'data-desc="([^"]*)"',c)
    if d and len(html.unescape(d.group(1)))>180: iss.append('DESC>180')
    for mth in re.findall(r'\$[^$]*\$',c):
        if '<' in mth and '<b>' not in mth and '<br>' not in mth and '</b>' not in mth: iss.append('LT-IN-MATH'); break
    if '\\\\times' in c: iss.append('DOUBLE-BACKSLASH')
    if iss: issues.append((b,pid,p['url'],t,iss))
    urls.append(p['url'])
    # reconstruction candidates: original had external img, new has none
    o=f'{BT}/{b}/{pid}.json'
    if os.path.exists(o):
        oc=json.load(open(o)).get('content','')
        ext=[s for s in re.findall(r'<img[^>]*src="([^"]+)"',oc) if 'googleusercontent' not in s and 'bp.blogspot' not in s]
        if ext and '<img' not in c: recon.append((b,pid,p['url'],t,len(ext)))
json.dump(dict(issues=issues,urls=urls,imgs=sorted(imgs),recon=recon,nrev=len(rev),nlive=len(urls)),open('/tmp/claude-0/sp/audit.json','w'),ensure_ascii=False)
print('revised ids',len(rev),'live checked',len(urls),'issues',len(issues),'imgs',len(imgs),'recon',len(recon))
from collections import Counter
print(Counter(i.split(':')[0] for *_,iss in issues for i in iss))
