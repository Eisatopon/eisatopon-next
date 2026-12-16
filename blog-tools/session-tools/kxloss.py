import json,re,sys
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__();s.stack=[];s.items=[];s.cur=None
    def handle_starttag(s,t,a):
        cls=dict(a).get('class','') or ''
        s.stack.append((t,cls))
        if t=='span' and cls=='katex' and s.cur is None: s.cur={'depth':len(s.stack),'html':'','ann':None,'inann':False,'inhtml':0}
        if s.cur is not None:
            if t=='annotation': s.cur['inann']=True;s.cur['ann']=''
            if 'katex-html' in cls: s.cur['inhtml']=len(s.stack)
    def handle_endtag(s,t):
        if s.cur is not None:
            if t=='annotation': s.cur['inann']=False
            if s.cur['inhtml'] and len(s.stack)==s.cur['inhtml']: s.cur['inhtml']=0
            if len(s.stack)==s.cur['depth']: s.items.append(s.cur);s.cur=None
        if s.stack: s.stack.pop()
    def handle_data(s,d):
        if s.cur is not None:
            if s.cur['inann']: s.cur['ann']+=d
            elif s.cur['inhtml']: s.cur['html']+=d
for b in sys.argv[1:]:
    ids=open(f'{b}/ids.txt').read().split();N=json.load(open(f'{b}/new-content.json'))
    for k,p in enumerate(ids):
        if p not in N: continue
        o=json.load(open(f'{b}/{p}.json'))['content'];pp=P();pp.feed(o)
        miss=[it['html'] for it in pp.items if not it['ann']]
        if miss: print(b,k,len(miss),[m[:40] for m in miss][:6])
