import json,sys,re,html
ids=open('ids.txt').read().split()
for a in sys.argv[1:]:
    k=int(a);c=json.load(open(ids[k]+'.json'))['content']
    c=re.sub(r'<!--.*?-->|<script.*?</script>|<style.*?</style>','',c,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','',c));t=re.sub(r'\n\s*\n+','\n',t)
    print('=====',k);print(t)
