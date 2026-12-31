# mkcfg.py <b> <dup file> [επιπλέον k…] : SKIP από διπλότυπα + DEADLINK/OFFTOPIC, DRAFT από την αναφορά
import sys,os,re
S=os.environ['S'];b,f=sys.argv[1:3];o=open(f'batches/{b}/ids.txt').read().split();r=open(f'{S}/{b}_rep_A.md').read()
D=[l.split('\t')[0] for l in open(f'{S}/{f}') if l.strip()]
k={o.index(i) for i in D if i in o}|{int(x) for x in re.findall(r'^## (?:DEADLINK|OFFTOPIC) (\d+)\b',r,re.M)}|{int(x) for x in sys.argv[3:]}
d={int(x):y for x,y in re.findall(r'^## DRAFT (\d+)\b[ —–-]*(.*)$',r,re.M)}
open(f'{S}/_cfg_{b}.py','w').write(f"SKIP={{k:'x' for k in {sorted(k)}}}\nDRAFT={d!r}\nEXTDEL={{}}\nIMGFIX={{}}\nALT={{}}\nNEWT={{}}\nOVR={{}}\n");print(b,'skip',sorted(k),'draft',d)
