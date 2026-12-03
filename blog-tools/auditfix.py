import json,sys,re,os
sys.path.insert(0,'.'); sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
import bl
from aifix import fix
BK='/home/user/eisatopon-next/blog-tools/audit-backup'; os.makedirs(BK,exist_ok=True)
a=json.load(open('/tmp/claude-0/sp/audit.json'))
LT=[pid for b,pid,u,t,iss in a['issues'] if 'LT-IN-MATH' in iss and pid not in ('3235219081795116688','6691379027292911958','4901267707091163283')]
HL_REMOVE=['3272166407875619456','5708790318129462887','5759620173755193610','4031075853345167733','8631107011980327871','7034721834216855154','3595783496546917868','7703591985996634326']
DRAFT=['37173201305798801','4178098994837926295']
mode=sys.argv[1]
def lt(c):
    def f(m):
        s=m.group(0)
        if '<' in s and not re.search(r'<\/?(b|br|div|p|span|img|details|summary|sup|sub|i|a|section|table|td|tr|pre|li|ol|ul)\b',s): return s.replace('\\le','\\le').replace('<','\\lt ')
        return s
    return re.sub(r'\$\$[^$]*\$\$|\$[^$]*\$',f,c)
def rmimg(c):
    c=re.sub(r'<div style="text-align:center;margin:8px 0 10px;">\s*<img[^>]*src="(?!https://blogger\.googleusercontent)[^"]*"[^>]*>\s*</div>','',c)
    c=re.sub(r'<img[^>]*src="(?!https://blogger\.googleusercontent)[^"]*"[^>]*>','',c)
    return c
done=[]
for pid in LT+HL_REMOVE:
    p=bl.get(pid); c=p['content']; json.dump(p,open(f'{BK}/{pid}.json','w'),ensure_ascii=False)
    n=lt(c) if pid in LT else rmimg(c)
    if pid=='4031075853345167733': n=n.replace('Το τρίγωνο και το τετράπλευρο του σχήματος έχουν $4$ σημεία τομής.','Ένα τρίγωνο και ένα τετράπλευρο που επικαλύπτονται μπορεί, για παράδειγμα, να έχουν $4$ σημεία τομής.')
    n,_=fix(n)
    assert n!=c,pid
    assert 'blog' not in re.sub(r'blogger\.googleusercontent','',n).lower()
    if pid in HL_REMOVE: assert not re.search(r'<img[^>]*src="(?!https://blogger)',n),pid
    print(pid,'LT' if pid in LT else 'HL', len(c),'->',len(n))
    if mode=='apply':
        r=bl.patch(pid,dict(content=n)); assert r['status']=='LIVE'; done.append(r['url'])
for pid in DRAFT:
    p=bl.get(pid); json.dump(p,open(f'{BK}/{pid}.json','w'),ensure_ascii=False)
    json.dump(p,open(f'/home/user/eisatopon-next/blog-tools/removed-posts/{pid}.json','w'),ensure_ascii=False)
    if mode=='apply': print(pid,'draft',bl.revert(pid).get('status'))
json.dump(done,open('/tmp/claude-0/sp/auditfix_urls.json','w'))
