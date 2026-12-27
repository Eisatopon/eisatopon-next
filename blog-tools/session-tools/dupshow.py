# dupshow.py n1,n2 …: δείχνει ομάδες αναρτήσεων (νούμερα πακέτων Γρίφων ή id) πλάι πλάι
import sys,json,re,bl
d=json.load(open('/tmp/claude-0/s/436192197584/scratchpad/audit/gri/index.json'))
for g in sys.argv[1:]:
    print('—')
    for x in g.split(','):
        i=x if len(x)>9 else d[int(x)]
        try:p=bl.get(i)
        except Exception:print('  ',i,'ΛΕΙΠΕΙ');continue
        if 'TRASH' in p['status']:print('  ',i,'σβησμένη');continue
        t=' '.join(re.sub('<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',p['content'],flags=re.S)).split()).split('🤖')[0];print('  ',i,'σχ',p['replies']['totalItems'],'μήκ',len(t),p['title'][:75],'|',t[:330])
