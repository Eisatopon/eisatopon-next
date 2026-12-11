"""Αφαίρεση κενού μετά το κουμπί «Άνοιγμα του αρχείου» (&nbsp;/<br> μετά το κουμπί, παλιό <p margin 28px>)."""
import json,re,sys
sys.path.insert(0,'../..');import bl
A=json.load(open('/tmp/claude-0/s/031302909318/scratchpad/label_now.json'))
BTN=r'📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a>'
def fix(c):
    o=c
    # παλιό <p> κουμπί → div κεντραρισμένο, μικρά περιθώρια
    c=re.sub(r'<p style="text-align:center;margin:18px 0 28px;">(<a href="[^"]+" rel="noopener" target="_blank" style="[^"]*">'+BTN+r')</p>',r'<div style="text-align:center !important;margin:8px 0 4px;">\1</div>',c)
    c=c.replace('<div style="text-align:center !important;margin:18px 0 28px;">','<div style="text-align:center !important;margin:8px 0 4px;">')
    # αμέσως μετά το κουμπί: &nbsp; / <br> / κενά (και πριν από <!--more-->) έως το επόμενο tag
    c=re.sub(r'('+BTN+r'</div>)((?:\s|&nbsp;|<br\s*/?>)+)(?=<|$)',lambda m:m.group(1)+('\n' if '\n' in m.group(2) else ''),c)
    c=re.sub(r'('+BTN+r'</div>)(<span><!--more--></span>|<!--more-->)?((?:\s|&nbsp;|<br\s*/?>)+)(?=</div>)',lambda m:m.group(1)+(m.group(2) or ''),c)
    c=re.sub(r'('+BTN+r'</div>(?:\s*</div>)*\s*<div[^>]*>)((?:&nbsp;|\s)+)',r'\1',c)
    c=re.sub(r'('+BTN+r'</div>\s*<br\s*/?>\s*(?:<!--more-->)?\s*)',lambda m:m.group(0).replace('<br />','').replace('<br/>','').replace('<br>',''),c)
    return c
ch={};bk={}
for p in A:
    c=p['content']
    if 'Άνοιγμα του αρχείου σε νέα καρτέλα' not in c: continue
    n=fix(c)
    if n!=c: ch[p['id']]=n;bk[p['id']]={'url':p['url'],'content':c}
print('to change',len(ch))
if '--go' in sys.argv:
    json.dump(bk,open('backup.json','w'),ensure_ascii=False)
    log=[]
    for pid,n in ch.items():
        cur=bl.get(pid)
        assert cur['content']==bk[pid]['content'],('changed since fetch',pid)
        bl.patch(pid,{'content':n});log.append(bk[pid]['url'])
    json.dump(log,open('log.json','w'),indent=0);print('patched',len(log))
else:
    import difflib
    for pid in list(ch)[:6]:
        print('---',bk[pid]['url'])
        for l in difflib.unified_diff(re.sub(r'data:[^"]+','D',bk[pid]['content']).split('</div>'),re.sub(r'data:[^"]+','D',ch[pid]).split('</div>'),lineterm='',n=0):
            if l[:1] in '+-' and not l.startswith(('+++','---')): print('  ',l[:180])
