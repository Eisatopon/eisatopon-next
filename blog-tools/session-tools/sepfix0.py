"""sepfix: κείμενο μέσα σε <div class="separator"> σπάει σε στήλες (το θέμα το κάνει flex)· αφαιρεί την κλάση όπου υπάρχει κείμενο ανάμεικτο."""
from html.parser import HTMLParser
import re
class H(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True);s.st=[];s.out=[];s.off=[0]
    def feed_(s,c):
        for l in c.split('\n'): s.off.append(s.off[-1]+len(l)+1)
        s.feed(c);return s.out
    def pos(s): a,b=s.getpos();return s.off[a-1]+b
    def handle_starttag(s,t,a):
        if s.st and s.st[-1][0]: s.st[-1][2]+=1
        if t in('img','br','hr','input','source','col','wbr','embed'): return
        sep='separator' in (dict(a).get('class') or '').split()
        s.st.append([sep,s.pos(),0,0,t,s.get_starttag_text()])
    def handle_data(s,d):
        if s.st and s.st[-1][0] and d.replace('\xa0',' ').strip(): s.st[-1][2]+=1
        n=len(re.sub(r'\s+','',d.replace('\xa0','')))
        for x in s.st: x[3]+=n
    def handle_endtag(s,t):
        if t not in [x[4] for x in s.st]: return
        while True:
            x=s.st.pop()
            if x[0] and x[3]>0: s.out.append((x[1],x[5],x[2],x[3]))
            if x[4]==t: break
def bad(c):
    h=H()
    return [x for x in h.feed_(re.sub(r'data:image[^"]+',lambda m:'D'*len(m.group(0)),c)) if x[2]>=2 or (x[3]>40)]
def fix(c):
    for p,tag,_,_ in sorted(bad(c),reverse=True):
        new=re.sub(r'''\s*class=(["'])separator\1''','',tag);assert c[p:p+len(tag)]==tag or 'data:' in tag
        c=c[:p]+new+c[p+len(tag):]
    return c
