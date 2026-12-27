# delbk.py <id>…: αντίγραφο στο removed-posts και διαγραφή, μόνο αν δεν υπάρχουν σχόλια
import sys,json,bl
for i in sys.argv[1:]:
    try: p=bl.get(i)
    except Exception as e: print(i,'λείπει',str(e)[:4]);continue
    if int(p['replies']['totalItems']): print(i,'ΕΧΕΙ ΣΧΟΛΙΑ, μένει');continue
    json.dump(p,open(f'removed-posts/{i}.json','w'),ensure_ascii=False)
    for k in range(2):
        try: bl._req(bl.B+i+'?useTrash=true','DELETE')
        except Exception: pass
        try: s=bl.get(i)['status']
        except Exception as e: s=str(e)[:4]
        if s!='LIVE': break
    print(i,s,p['title'][:60])
