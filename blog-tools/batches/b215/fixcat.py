import json,re,sys,shutil,os
sys.path.insert(0,'/home/user/work'); sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from v2fmt import CAT,GREY
import bl
def pick(cat,labels):
    if cat in labels: return cat
    others=[l for l in labels if l!='Γρίφοι']
    return others[0] if others else 'Γρίφοι'
def recolor(content,old,new):
    c0,t0=CAT.get(old,GREY); c1,t1=CAT.get(new,GREY)
    s=content
    s=s.replace(f'uppercase;padding:6px 12px;border-radius:999px;margin:4px 0 12px;">{old}</span>',f'uppercase;padding:6px 12px;border-radius:999px;margin:4px 0 12px;">{new}</span>')
    for a,b in [(f'--c:{c0}',f'--c:{c1}'),(f'background:{c0};color:#fff',f'background:{c1};color:#fff'),(f'background:{t0};border-left:5px solid {c0}',f'background:{t1};border-left:5px solid {c1}'),(f'border:1.5px solid {c0}',f'border:1.5px solid {c1}'),(f'font-weight:700;color:{c0};',f'font-weight:700;color:{c1};'),(f'color:{c0};margin-bottom:8px',f'color:{c1};margin-bottom:8px')]:
        s=s.replace(a,b)
    return s
mode=sys.argv[1]; Ns=sys.argv[2:]
for N in Ns:
    p=f'/home/user/work/b{N}/new.json'
    if not os.path.exists(p): continue
    d=json.load(open(p)); changed=[]
    for pid,v in d.items():
        labels=json.load(open(f'/home/user/work/b{N}/{pid}.json')).get('labels',[])
        m=re.search(r'text-transform:uppercase;[^>]*>([^<]+)</span>',v['content'])
        if not m: continue
        old=m.group(1); new=pick(old,labels)
        if old==new: continue
        nc=recolor(v['content'],old,new)
        assert f'>{new}</span>' in nc
        c0=CAT.get(old,GREY)[0]
        if c0!=CAT.get(new,GREY)[0]:
            left=nc.split('<script>')[0].count(c0)
            assert left==0,(N,pid,old,new,left)
        v['content']=nc; changed.append((pid,old,new))
    print(N,len(changed),changed)
    if mode=='apply' and changed:
        json.dump(d,open(p,'w'),ensure_ascii=False)
        arch=f'/home/user/eisatopon-next/blog-tools/batches/b{N}/new-content.json'
        if os.path.exists(arch): shutil.copy(p,arch)
        for pid,old,new in changed:
            live=bl.get(pid)
            if live.get('status')!='LIVE' or f'>{old}</span>' not in live['content']:
                print('  SKIP',pid,live.get('status')); continue
            nc=recolor(live['content'],old,new)
            r=bl.patch(pid,dict(title=live['title'],content=nc))
            print('  patched',pid,r.get('url'))
