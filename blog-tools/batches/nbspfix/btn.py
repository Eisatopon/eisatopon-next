"""Κουμπί «Άνοιγμα του αρχείου» κεντραρισμένο: <p> → <div ... !important> (το θέμα επιβάλλει text-align:left στα <p>)."""
import sys,json,re,glob,os
sys.path.insert(0,'../..');import bl
R=re.compile(r'<p style="text-align:center;margin:18px 0 28px;">(<a href="[^"]+" rel="noopener" target="_blank" style="[^"]*">📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a>)</p>')
NEW=r'<div style="text-align:center !important;margin:18px 0 28px;">\1</div>'
L=json.load(open('log.json'));ids=[p for p,v in L.items() if v=='ok' or isinstance(v,dict)]
bk=json.load(open('btn-backup.json')) if os.path.exists('btn-backup.json') else {}
done=json.load(open('btn-log.json')) if os.path.exists('btn-log.json') else {}
for p in ids:
    if p in done: continue
    c=bl.get(p)['content']
    if not R.search(c): done[p]=0;continue
    bk.setdefault(p,c);json.dump(bk,open('btn-backup.json','w'),ensure_ascii=False)
    bl.patch(p,{'content':R.sub(NEW,c)});done[p]=len(R.findall(c));json.dump(done,open('btn-log.json','w'),indent=0)
json.dump(done,open('btn-log.json','w'),indent=0)
print(sum(1 for v in done.values() if v),'fixed')
