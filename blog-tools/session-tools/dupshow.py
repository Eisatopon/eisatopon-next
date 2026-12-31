# dupshow.py <p>_dup.txt <N> : δείχνει τα ζεύγη διπλοτύπων (σβήνεται → μένει) από το allN
import json,os,sys
S=os.environ['S'];P={p['id']:p for p in json.load(open(f'{S}/q/all{sys.argv[2]}.json'))}
D=[l.rstrip().split('\t') for l in open(f'{S}/{sys.argv[1]}') if l.strip()];dd={a[0] for a in D}
z={'t':'ΟΧΙ ΣΤΟ FEED','c':'','p':''}
for a in D:
    x,y=P.get(a[0],z),P.get(a[1],z);r=lambda q:'rev' if 'eis-meta' in q['c'] else '-'
    print(r(x),x['t'][:55],len(x['c']),'→','ΑΛΥΣΙΔΑ' if a[1] in dd else '',r(y),y['t'][:55],len(y['c']),'|',(a+[''])[2][:170])
