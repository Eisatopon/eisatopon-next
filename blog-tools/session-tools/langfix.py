# langfix.py [--go]: επισκευάζει νεκρά κουμπιά γλώσσας (q/bilBad.json από langtest.js)
import json,re,sys,os,glob;sys.path.insert(0,'.');import bl
S='/tmp/claude-0/s/436192197584/scratchpad/q/';B=json.load(open(S+'bilBad.json'));go='--go' in sys.argv;done=[];rest=[]
E='''<script>
function eisatoponSetLang(l,b){var r=document.getElementById(b);if(!r)return;r.querySelectorAll('.post-lang').forEach(function(e){e.classList.toggle('active',e.classList.contains('post-lang-'+l))});r.querySelectorAll('.lang-toggle-btn').forEach(function(e){e.classList.toggle('active',e.classList.contains('lang-btn-'+l))})}
</script>
'''
def end(c,s):
    i=c.rfind('<div class="eis-meta"');return c[:i]+s+c[i:] if i>0 else c+'\n'+s
for b in B:
    if 'νεκρά' not in str(b[1]) and 'κενό' not in str(b[1]) and 'χωρίς' not in str(b[1]):continue
    i=b[0]
    try:p=bl.get(i)
    except Exception:continue
    c=o=p['content'];scr=' '.join(re.findall(r'<script\b.*?</script>',c,re.S));ids=re.findall(r'\bid=["\']([\w-]+)["\']',c)
    if 'eisatoponSetLang(' in c and 'function eisatoponSetLang' not in scr:c=end(c,E)
    else:
        pair=next(((g,e) for g,e in(('lang-gr','lang-en'),('lang-el','lang-en'),('content-gr','content-en'),('content-el','content-en'),('gr','en'),('el','en'),('greek','english')) if g in ids and e in ids),None)
        a=set(re.findall(r"onclick=[\"']setLang\d?\((?:&quot;|&#39;|['\"])(\w+)",c))
        if pair and a:
            c=re.sub(r'onclick="setLang3\(','onclick="setLang(',c)
            c=re.sub(r'<script\b[^>]*>(?:(?!</script>).)*?function setLang\d?\s*\(\s*\w+\s*\)\s*\{(?:(?!</script>).)*?</script>\s*',lambda m:m[0] if re.search(r'function (?!setLang)\w+',m[0]) else '',c,flags=re.S)
            f=f"function setLang(l){{var g=document.getElementById('{pair[0]}'),e=document.getElementById('{pair[1]}');if(!g||!e)return;g.style.display=l==='en'?'none':'block';e.style.display=l==='en'?'block':'none'}}"
            if 'function setLang(' in c:c=re.sub(r'function setLang\(\s*\w+\s*\)\s*\{(?:[^{}]|\{[^{}]*\})*\}',lambda m:f,c,count=1)
            else:c=end(c,'<script>\n'+f+'\n</script>\n')
        else:rest.append((i,b[3],b[1],sorted(a),[x for x in ids][:14]));continue
    if c==o:rest.append((i,b[3],'ίδιο'));continue
    done.append(i)
    if go:
        if not os.path.exists(f'batches/misc/{i}.json'):json.dump(p,open(f'batches/misc/{i}.json','w'),ensure_ascii=False)
        bl.patch(i,{'content':c});q=bl.get(i)
        for f in glob.glob(f'batches/ar[3-8]/{i}.json'):json.dump(q,open(f,'w'),ensure_ascii=False)
print('επισκευές',len(done));json.dump(done,open(S+'bilDone.json','w'))
for r in rest:print(*r)
