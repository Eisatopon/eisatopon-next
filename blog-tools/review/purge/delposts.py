"""Διαγραφή αναρτήσεων που δεν αξίζουν αναθεώρηση (useTrash), με πλήρες αντίγραφο.
Χρήση: python3 review/purge/delposts.py <tag> <id>:<λόγος> ..."""
import json,sys,os
sys.path.insert(0,os.path.dirname(__file__)+'/../..');import bl
tag=sys.argv[1];items=[a.split(':',1) for a in sys.argv[2:]]
bk=f'review/purge/deleted-{tag}-backup.json';log=f'review/purge/deleted-{tag}.json'
B=json.load(open(bk)) if os.path.exists(bk) else []
L=json.load(open(log)) if os.path.exists(log) else []
for pid,reason in items:
    try: p=bl.get(pid)
    except Exception as e: print(pid,'GONE?',str(e)[:60]);continue
    B.append({'id':pid,'reason':reason,'post':p})
    json.dump(B,open(bk,'w'),ensure_ascii=False)
    try: bl._req(bl.B+pid+'?useTrash=true','DELETE')
    except Exception: pass
    try: bl.get(pid);st='STILL'
    except Exception as e: st='DELETED' if '404' in str(e) else 'ERR'
    if st=='STILL':  # η πρώτη DELETE μετά από αδράνεια μερικές φορές δεν εφαρμόζεται· ξαναδοκιμάζουμε
        try: bl._req(bl.B+pid+'?useTrash=true','DELETE')
        except Exception: pass
        try: bl.get(pid);st='STILL'
        except Exception as e: st='DELETED' if '404' in str(e) else 'ERR'
    L.append([reason,pid,p.get('title'),st]);print(pid,st,p.get('title')[:60])
json.dump(L,open(log,'w'),ensure_ascii=False,indent=0)
