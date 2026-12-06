"""lprep.py LABEL BATCHDIR N : κατεβάζει τις επόμενες N αναθεωρήσιμες αναρτήσεις της ετικέτας και τυπώνει σύνοψη."""
import json,sys,re,html,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import bl,light
lab,bd,N=sys.argv[1],sys.argv[2],int(sys.argv[3])
P=json.load(open('/tmp/claude-0/s/897822146710/scratchpad/posts.json'))
done=set()
for f in glob.glob(os.path.join(os.path.dirname(bd) or '.','g*/ids.txt')): done|=set(open(f).read().split())
os.makedirs(bd,exist_ok=True)
ids=[];k=0
for p in P:
    if lab not in p['lab'] or p['v2'] or p['id'] in done: continue
    try: d=bl.get(p['id'])
    except Exception as e:
        if '401' in str(e) or '403' in str(e): sys.exit('AUTH ERROR: '+str(e)[:80])
        continue
    if d['status']!='LIVE' or 'eis-meta' in d['content'] or 'eis-v2' in d['content']: continue
    json.dump(d,open(f"{bd}/{p['id']}.json",'w'),ensure_ascii=False);ids.append(p['id'])
    c=d['content'];au=light.audit(c)
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',c,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t).strip()
    imgs=re.findall(r'<img[^>]*>',c)
    ext_img=[re.search(r'src="https?://([^/"]+)',i).group(1) for i in imgs if re.search(r'src="https?://',i) and not re.search(r'src="https?://[^"]*(blogger.googleusercontent|bp.blogspot)',i)]
    print(f"#{k} {p['id']} {p['y']} | {d['title']} | {d.get('labels')} | img{len(imgs)} weak{au['weakalt']} extimg{ext_img[:3]} badlinks{len(au['ext'])}{' SCRIPT' if '<script' in c else ''}{' IFR' if '<iframe' in c else ''}")
    for i in au['weakalt'][:3]: print('   alt:',re.search(r'alt="([^"]*)"',imgs[i]).group(1)[:60] if 'alt="' in imgs[i] else '-')
    print('  ',t[:int(os.environ.get('TL','380'))]);k+=1
    if k>=N: break
open(f'{bd}/ids.txt','w').write('\n'.join(ids)+'\n')
