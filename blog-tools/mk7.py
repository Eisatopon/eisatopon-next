import json,urllib.request,urllib.parse,time,sys
B='https://www.googleapis.com/blogger/v3/blogs/7136655045781905113/posts'
H={'Authorization':'Bearer dummy'}
def fetch(y):
  items=[];tok=None
  while True:
    p={'maxResults':'500','fetchBodies':'true','status':'live','labels':'Γρίφοι','startDate':f'{y}-01-01T00:00:00+02:00','endDate':f'{y+1}-01-01T00:00:00+02:00','fields':'nextPageToken,items(id,title,published,content)'}
    if tok:p['pageToken']=tok
    for a in range(5):
      try: d=json.load(urllib.request.urlopen(urllib.request.Request(B+'?'+urllib.parse.urlencode(p),headers=H),timeout=180));break
      except Exception as e: print('retry',y,str(e)[:80],flush=True);time.sleep(5*(a+1))
    else: sys.exit('fail')
    items+=d.get('items',[]);tok=d.get('nextPageToken')
    if not tok: return items
out=[];stats={}
for y in [2022]+list(range(2021,2010,-1)):
  its=fetch(y)
  todo=[i for i in its if 'eis-v2' not in i.get('content','') and i['id']!='9200796748218445566']
  todo.sort(key=lambda i:i['published'])
  stats[y]=(len(its),len(todo))
  for i in todo: out.append(f"{i['id']} | {i['title'].replace('|','/')} | {i['published'][:10]}")
  print(y,len(its),len(todo),flush=True)
open('/home/user/eisatopon-next/blog-tools/next7.txt','w').write('\n'.join(out)+'\n')
print('total',len(out))
