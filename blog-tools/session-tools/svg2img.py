# svg2img.py <b> <k> : το πρώτο <svg> των edits της ανάρτησης k γίνεται εικόνα (κάρτες), S/<b>_k.jpg + placeholder στην αναφορά
import re,sys,os,subprocess
from PIL import Image
S=os.environ['S'];b,k=sys.argv[1:3];f=f'{S}/{b}_rep_A.md';r=open(f).read()
m=re.search(rf'^## {k} .*?(?=^## \d|\Z)',r,re.S|re.M);s=re.search(r'<svg.*?</svg>',m[0],re.S)[0]
al=re.search(r'aria-label="([^"]*)"',s);al=al[1] if al else 'Σχήμα'
open(f'{S}/_s.html','w').write('<body style="margin:0;background:#fff"><div id=a style="width:600px;padding:20px;background:#fff">'+re.sub(r'max-width:\s*\d+px','max-width:600px',s)+'</div>')
js=f"const {{chromium}}=require('playwright');(async()=>{{const w=await chromium.launch();const p=await w.newPage({{viewport:{{width:660,height:900}},deviceScaleFactor:2}});await p.goto('file://{S}/_s.html');await (await p.$('#a')).screenshot({{path:'{S}/_s.png'}});await w.close()}})()"
subprocess.run(['node','-e',js],check=True,timeout=50)
Image.open(f'{S}/_s.png').convert('RGB').save(f'{S}/{b}_{k}.jpg',quality=88)
r=r.replace(s,f'<img alt="{al}" src="https://example.org/x.jpg" style="display:block;height:auto;margin:0 auto;max-width:min(100%,600px);"/>',1);open(f,'w').write(r);print(Image.open(f'{S}/{b}_{k}.jpg').size,al[:80])
