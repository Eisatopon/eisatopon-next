import json,sys,os,time
sys.path.insert(0,'../..');import bl
plan=json.load(open('plan.json'));done=set(open('done.txt').read().split()) if os.path.exists('done.txt') else set()
n=int(sys.argv[1]) if len(sys.argv)>1 else 10**9
with open('done.txt','a') as f:
    for x in plan:
        if x['id'] in done: continue
        if n<=0: break
        try: r=bl.patch(x['id'],{'title':x['new']})
        except Exception as e:
            print('ERR',x['id'],str(e)[:150],flush=True)
            if '401' in str(e): sys.exit(2)
            continue
        assert r['title']==x['new'],(x['id'],r['title'])
        f.write(x['id']+'\n');f.flush();n-=1
print('done',len(open('done.txt').read().split()),'/',len(plan))
