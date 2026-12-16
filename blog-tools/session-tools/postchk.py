import json,re,sys
from html.parser import HTMLParser
ids=open('ids.txt').read().split();N=json.load(open('new-content.json'))
VOID={'img','br','hr','meta','input','source','wbr','link','col','area','embed','param','track'}
class P(HTMLParser):
    def __init__(s):super().__init__();s.st=[];s.err=[]
    def handle_starttag(s,t,a):
        if t not in VOID:s.st.append(t)
    def handle_endtag(s,t):
        if t in VOID:return
        if s.st and s.st[-1]==t:s.st.pop()
        elif t in s.st:
            while s.st[-1]!=t:s.err.append('unclosed '+s.st.pop())
            s.st.pop()
        else:s.err.append('stray </'+t+'>')
BAD=['ChatGPT','chatgpt','oaicite','contentReference','<script','<style','<!--SEO','window.MathJax','katex','eisatopon.blogspot','Gemini_Generated']
for p,v in N.items():
    k=ids.index(p);c=v['content'];c2=re.sub(r'src="data:[^"]*"','src=""',c)
    pr=P();pr.feed(c2);e=pr.err+['open '+t for t in pr.st]
    b=[x for x in BAD if x in re.sub(r'(?:src|href)="[^"]*"','',c2)]
    m=[s[:50] for s in re.findall(r'\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$',c2,flags=re.S) if re.search(r'<(?![a-z/!])',s)]
    t=re.sub(r'\\\$','',re.sub(r'<[^>]+>','',c2));odd=t.count('$')%2
    art=c.lstrip().startswith('<article')
    if e or b or m or odd or not art: print(k,'ERR',e[:4],'BAD',b,'MATHLT',m,'ODD',odd,'ART',art)
print('checked',len(N))
