# airegen.py [--go] id…: ξαναγράφει την εκφώνηση στους συνδέσμους «Ρώτα το AI» από το τωρινό κείμενο της ανάρτησης
import re,sys,html,difflib,json,os,bl
from urllib.parse import quote,unquote
go='--go' in sys.argv
for i in [a for a in sys.argv[1:] if a!='--go']:
    p=bl.get(i);c=p['content'];L=re.findall(r'href="(https://(?:chatgpt|chat\.openai|claude)[^"]+)"',c)
    if not L: print('ΧΩΡΙΣ AI',i);continue
    old=unquote(L[0].split('q=',1)[1]);h,t=old.index('\n\n')+2,old.rindex('\n\nΔώσε μου')
    b=re.split(r'💡',c)[0];b=b.split('Ρώτα το AI')[0]
    b=re.sub(r'<(script|style).*?</\1>|<!--.*?-->','',b,flags=re.S)
    b=re.sub(r'<div[^>]*eis-meta[^>]*>.*?</div>','',b,flags=re.S)
    b=re.sub(r'<img[^>]*?alt="([^"]*)"[^>]*>',lambda m:'\n\n[Σχήμα: '+m[1]+']\n\n',b);b=re.sub(r'\s*\n\s*(?!\n)',lambda m:'\n\n' if m[0].count('\n')>1 else ' ',b)
    b=re.sub(r'</t[dh]>\s*','  ',b);b=re.sub(r'<br\s*/?>','\n',b);b=re.sub(r'</?(p|div|ul|ol|li|table|tr|h\d|details|summary|blockquote)\b[^>]*>','\n\n',b)
    b=html.unescape(re.sub(r'<[^>]+>','',b));b=re.sub(r'[ \t\xa0]+',' ',b);b=re.sub(r' *\n *','\n',b);b=re.sub(r'\n{3,}','\n\n',b).strip()
    b=re.sub(r'^[^\n$?;.]{3,40}\n\n','',b,count=1)
    new=old[:h]+b+old[t:]
    print('\n##',i,p['title'][:60],len(old),len(new))
    for a in difflib.ndiff(old[h:t].split('\n'),b.split('\n')):
        if a[0] in '+-' and a[2:].strip(): print('  ',a[:400])
    if go and new!=old:
        for u in set(L):
            assert unquote(u.split('q=',1)[1])==old
            c=c.replace(u,u.split('q=',1)[0]+'q='+quote(new,safe=''))
        os.makedirs('batches/airegen',exist_ok=True);json.dump(p,open(f'batches/airegen/{i}.json','w'),ensure_ascii=False)
        bl.patch(i,{'content':c});print('   OK')
