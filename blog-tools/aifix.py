"""Ξαναφτιάχνει το κείμενο του «Ρώτα το AI» από την εκφώνηση (<section>) μιας ανάρτησης v2."""
import re,html,urllib.parse
def stmt_txt(sec):
    s=re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>',lambda m:f'\n[Σχήμα: {m.group(1)}]\n',sec)
    s=re.sub(r'<td[^>]*>(.*?)</td>',lambda m:(re.sub(r'<[^>]+>','',m.group(1)).replace('&nbsp;','').strip() or '_')+' ',s,flags=re.S)
    s=re.sub(r'</tr>','\n',s)
    s=re.sub(r'<br\s*/?>|</p>|</div>|</pre>|<pre[^>]*>|</li>|</h\d>','\n',s)
    s=re.sub(r'<[^>]+>','',s); s=html.unescape(s).replace('\xa0',' ')
    s=re.sub(r'[ \t]+\n','\n',s); s=re.sub(r'\n{3,}','\n\n',s)
    return re.sub(r'^\s*\n|\s+$','',s)
def fix(content):
    m=re.search(r'<section[^>]*>(.*?)</section>',content,re.S)
    if not m or 'chatgpt.com/?q=' not in content: return content,False
    t=stmt_txt(m.group(1))
    def rep(mm):
        url=mm.group(1); base,q=url.split('?q=',1)
        pr=urllib.parse.unquote(q)
        head,rest=pr.split(':\n\n',1); tail=rest[rest.index('\n\nΔώσε μου'):]
        return 'href="'+base+'?q='+urllib.parse.quote(head+':\n\n'+t+tail)+'"'
    new=re.sub(r'href="((?:https://chatgpt\.com/|https://claude\.ai/new)\?q=[^"]+)"',rep,content)
    return new,new!=content
