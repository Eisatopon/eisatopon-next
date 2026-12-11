"""titleapply.py BATCH : εφαρμόζει batches/BATCH/titles.py σε ζωντανές αναρτήσεις, με καταγραφή."""
import sys,json,importlib.util,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'.');import bl
b=sys.argv[1];spec=importlib.util.spec_from_file_location('t',f'batches/{b}/titles.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
ids=open(f'batches/{b}/ids.txt').read().split();log=[]
for k,t in m.T.items():
    try: d=bl.get(ids[k])
    except RuntimeError: continue
    if d['status']!='LIVE' or d['title']==t: continue
    bl.patch(ids[k],{'title':t});log.append([ids[k],d['title'],t])
json.dump(log,open(f'batches/{b}/titles-log.json','w'),ensure_ascii=False,indent=1);print(b,len(log))
