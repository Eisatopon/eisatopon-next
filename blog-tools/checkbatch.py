import json,re
def check(path):
    bad=[]
    for pid,v in json.load(open(path)).items():
        c=v['content'];t=v['title']
        desc=re.search(r'data-desc="([^"]*)"',c).group(1)
        imgs=re.findall(r'<img[^>]*>',c)
        txt=re.sub(r'src="[^"]*"|href="[^"]*"','',c+t).lower()
        checks={'desc≤180':len(desc)<=180,'desc>60':len(desc)>60,'alt':all(re.search(r'alt="[^"]{8,}"',i) for i in imgs),
                'no blog':'blog' not in txt,'v2':'class="eis-v2"' in c,'hint':'eis-hint' in c,
                'AI':'chatgpt.com/?q=' in c and 'claude.ai/new?q=' in c,'answer':('eis-chk' in c) or ('Δες την απάντηση' in c) or ('<!--proof-only-->' in c),
                'title':10<len(t)<=110,'ext':not [h for h in re.findall(r'href="(https?://[^"]+)"',c) if not h.startswith(('https://chatgpt.com','https://claude.ai'))]}
        f=[k for k,ok in checks.items() if not ok]
        if f: bad.append((pid,f))
    return bad
