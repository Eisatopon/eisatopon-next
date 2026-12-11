"""Λιγότερα κενά γύρω από PDF (παράπονο χρήστη 11 Δεκ): κουμπί margin 8px 0 4px, iframe display:block."""
import sys,json,os
sys.path.insert(0,'../..');import bl
A=('<div style="text-align:center !important;margin:18px 0 28px;">','<div style="text-align:center !important;margin:8px 0 4px;">')
B=('style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;"','style="border:1px solid #cfd8dc;border-radius:10px;max-width:100%;display:block;margin:0 auto;"')
L=json.load(open('log.json'));ids=[p for p,v in L.items() if v=='ok' or isinstance(v,dict)]
bk=json.load(open('tight-backup.json')) if os.path.exists('tight-backup.json') else {}
done=json.load(open('tight-log.json')) if os.path.exists('tight-log.json') else {}
for p in ids:
    if p in done: continue
    c=bl.get(p)['content'];c2=c.replace(*A).replace(*B)
    if c2==c: done[p]=0;continue
    bk.setdefault(p,c);json.dump(bk,open('tight-backup.json','w'),ensure_ascii=False)
    bl.patch(p,{'content':c2});done[p]=1;json.dump(done,open('tight-log.json','w'),indent=0)
json.dump(done,open('tight-log.json','w'),indent=0);print(sum(done.values()),'fixed')
