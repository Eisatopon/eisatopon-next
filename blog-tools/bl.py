import json,urllib.request,time
B='https://www.googleapis.com/blogger/v3/blogs/7136655045781905113/posts/'
H={'Authorization':'Bearer dummy','Content-Type':'application/json'}
def _req(url,method='GET',data=None):
    for i in range(4):
        try:
            r=urllib.request.Request(url,method=method,headers=H,data=json.dumps(data).encode() if data is not None else None)
            return json.load(urllib.request.urlopen(r,timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (500,502,503) and i<3: time.sleep(2*(i+1)); continue
            raise RuntimeError(f'{e.code} {e.read()[:300]}')
def get(pid): return _req(B+pid+'?view=ADMIN')
def patch(pid,d): return _req(B+pid,'PATCH',d)
def revert(pid): return _req(B+pid+'/revert','POST')
def lst(**q):
    import urllib.parse; return _req(B+'?'+urllib.parse.urlencode(q))
