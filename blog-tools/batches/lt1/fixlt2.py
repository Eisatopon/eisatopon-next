# lt1 part 2: escape raw "<" in text (not yet eaten) and unwrap pasted junk tags.
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
ids=open(D+'/ids.txt').read().split()
KN='a abbr article aside b blockquote br caption center cite code col colgroup dd del details dfn div dl dt em figcaption figure font footer h1 h2 h3 h4 h5 h6 header hr i iframe img input ins kbd label li main mark nav ol output p pre q s samp section small source span strike strong sub summary sup table tbody td tfoot th thead tr tt u ul var video audio script style canvas svg noscript object embed param map area form select option textarea button wbr nobr math mn mi mo mrow msup msub mfrac'.split()
ok=re.compile(r'<(?:/?(?:%s)(?=[\s>/])|!)'%'|'.join(KN),re.I)
def esc(c):
    parts=re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->)',c,flags=re.S|re.I)
    n=0
    for k in range(0,len(parts),2):
        s=parts[k];o=[];i=0
        for m in re.finditer('<',s):
            if not ok.match(s,m.start()): o.append(s[i:m.start()]+'&lt;');i=m.start()+1;n+=1
        o.append(s[i:]);parts[k]=''.join(o)
    return ''.join(parts),n
def unwrap(c,names):
    return re.sub(r'</?(?:%s)\b[^>]*>'%'|'.join(names),'',c)
out={}
for i in (23,24,27,28,36,38,43,56,57):
    c=json.load(open(f'{D}/{ids[i]}.json'))['content']; c2,n=esc(c); print(i,'escaped',n); out[ids[i]]=c2
for i,names in ((42,['plet']),(50,['spanstyle'])):
    c=json.load(open(f'{D}/{ids[i]}.json'))['content']; c2=unwrap(c,names); print(i,len(c)-len(c2)); out[ids[i]]=c2
json.dump(out,open(D+'/fix/new-content2.json','w'),ensure_ascii=False,indent=0)
