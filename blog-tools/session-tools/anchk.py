import json,sys,re
b=sys.argv[1]; S='/tmp/claude-0/s/031302909318/scratchpad/'
log=open(S+f'chk{b}.log').read()
u=json.load(open(f'/home/user/eisatopon-next/blog-tools/batches/{b}/urls.json'))
done=set(re.findall(r'^(\S+) \{"mjx"',log,re.M))
for l in log.splitlines():
    l=l.strip()
    if l.startswith('{'):
        d=json.loads(l)
        for k in ('desk','mob'):
            if d[k] and (d[k]['gap']>20 or d[k]['narrow']): print('GAP',l)
    elif '{"mjx"' in l:
        if '"raw":0,' not in l or '"art":true' not in l: print('MJX',l)
    elif l.startswith('http') : print('IMG/OTHER',l[:300])
print('missing mjx:',' '.join(x for x in u if x not in done))
