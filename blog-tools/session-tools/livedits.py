# livedits.py [--go] <αρχείο.md>…: εφαρμόζει OLD/NEW, TITLE, DESC σε ζωντανές αναρτήσεις εκτός παρτίδας («## LIVE <id>»), με αντίγραφο στο batches/misc
import re,sys,json,os,html;sys.path.insert(0,'.');import bl
go='--go' in sys.argv
for f in [a for a in sys.argv[1:] if a.endswith('.md')]:
    s=open(f).read()
    for blk in re.split(r'(?=^## LIVE )',s,flags=re.M):
        m=re.match(r'## LIVE (?:TITLE )?(\d{15,})',blk)
        if not m:continue
        i=m[1];p=bl.get(i);c=p['content'];bad=[];n=0
        for a,b in re.findall(r'^OLD:\n```\n(.*?)\n```\nNEW:\n```\n(.*?)\n?```',blk,re.S|re.M):
            if c.count(a)==1:c=c.replace(a,b);n+=1
            else:bad.append((c.count(a),a[:60]))
        t=re.search(r'^(?:## )?TITLE(?: \d+)?: (.+)$',blk,re.M);d=re.search(r'^(?:- |## )?DESC(?: \d+)?: (.+)$',blk,re.M)
        q={'content':c}
        if t:q['title']=t[1].strip()
        if d:
            z=html.escape(d[1].strip(),quote=True);e=f'<div class="eis-meta" data-desc="{z}" style="display:none"></div>'
            q['content']=re.sub(r'<div class="eis-meta"[^>]*></div>',lambda _:e,c) if 'eis-meta' in c else c+'\n'+e
        print(os.path.basename(f),i,p['status'],p['title'][:50],'edits',n,'ΔΕΝ',bad,'T:',t and t[1][:70],'D:',bool(d))
        if go and not bad:
            if not os.path.exists(f'batches/misc/{i}.json'):json.dump(p,open(f'batches/misc/{i}.json','w'),ensure_ascii=False)
            bl.patch(i,q)
