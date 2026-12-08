import json,re,sys,html
sys.path.insert(0,'.');sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from fuzzy import find,minimal
A=json.load(open('all.json'));live=json.load(open('live.json'))
ACC=set([1,2,3,4,6,7,9,10,11,13,14,15,16]+list(range(18,33))+[34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,56,57,58,59,60,61,64,65,66,67,68,70,72,73,74,75,76,77,80,88,91,92,93,94,95,96,97,98,99,101]+list(range(102,122))+[123,124,125,126,127,129]+list(range(131,158))+[159]+list(range(160,178))+[180,182,183,184,185,186,187,189,190,191,193,194]+list(range(197,212))+[213,214,215]+list(range(217,222))+list(range(223,233))+list(range(234,239))+[240,241,242,243])
ACC-= {73,33,117,122,128,130,161,178,188,192,195,196,212,239,17,36,0,5,8,12,54,55,62,63,78,79,81,82,83,84,85,86,89,90,100,158,179,181,216,222,233}
OV={228:('κατά τουλάχιστον:','ακριβώς κατά:'),
121:(None,'μπορεί να κατασκευαστεί με κανόνα και διαβήτη όταν'),190:(None,'(119, 120, 169), (4601, 4800, 6649), (45, 60, 75)')}
EXTRA={'7994963690821542731':[],}
GLOBAL={74:[('Zήν','Ζήν')],136:[('εφαπτόμενοι','εφαπτόμενες')],150:[('ακεραίες','ακέραιες')],
199:[('fromclassical','from classical'),('toprojective','to projective'),('acornerstone','a cornerstone'),('todeepen','to deepen'),('anessential','an essential'),('withintuitive','with intuitive'),('Blendingrigorous','Blending rigorous')],
231:[('Ισοπλεύρα','Ισόπλευρα')],
52:[('το πιο διάσημο <strong>Πυθαγόρειο τριάδα</strong>','η πιο διάσημη <strong>Πυθαγόρεια τριάδα</strong>')],
177:[('Αυτό ακριβώς έκανε ο Λομπατσέφσκι: έδειξε ότι η “παράξενη” του γεωμετρία','Αυτό έκαναν αργότερα οι Beltrami, Klein και Poincaré: έδειξαν ότι η “παράξενη” γεωμετρία του')],
206:[('το <strong data-end="1194" data-start="1177">σημείο Fermat</strong>, το <strong data-end="1217" data-start="1199">σημείο Lemoine</strong> ή το <strong data-end="1241" data-start="1223">σημείο Brocard</strong>','το <strong>σημείο Parry</strong> (X(111)) και το σημείο X(110)')],
144:[('Q = (t, 0)','Q = (0, t)'),('Q = (0, t)</strong> στον άξονα x','Q = (0, t)</strong> στον άξονα y')],
76:[('με<strong>R</strong>','με <strong>R</strong>')],77:[('με<strong>r</strong>','με <strong>r</strong>')],
173:[('Αιτιολolλογήστε','Αιτιολογήστε'),('σaς','σας')],
48:[('ως μια <strong>δάση','ως ένα <strong>δάσος')],
26:[('τριγώνου και του τετραγώνου όχι — <strong>μην υποθέσετε ότι έχουν την ίδια πλευρά!','τριγώνου — <strong>μην υποθέσετε ότι είναι ίση με την πλευρά του τετραγώνου!')],
139:[('A=\\frac{1}{2}\\operatorname{Im}(z_1\\overline{z_2}','A=-\\frac{1}{4}\\operatorname{Im}(z_1\\overline{z_2}')]}
def balanced(seg):
    tags=re.findall(r'<(/?)(\w+)[^>]*?(/?)>',seg);c={}
    for cl,n,sc in tags:
        if sc or n.lower() in('br','img','hr'): continue
        c[n]=c.get(n,0)+(-1 if cl else 1)
    return all(v==0 for v in c.values())
mode=sys.argv[1]
res={};newc={}
import re as _re
for x in A:
    if x['id']==199:
        p=x['pid'];c=newc.get(p,live[p]['content'])
        c2=_re.sub(r'([A-Za-z])<strong',r'\1 <strong',c);c2=_re.sub(r'</strong>([A-Za-z])',r'</strong> \1',c2)
        if c2!=c: newc[p]=c2;res[199]='ok'
        continue
    if x['id'] not in ACC: continue
    p=x['pid'];c=newc.get(p,live[p]['content'])
    q=x['quote'];f=x['fix']
    if x['id'] in OV:
        oq,of=OV[x['id']]; q=oq or q; f=of
    done=False
    if x['id'] in GLOBAL:
        for a,b in GLOBAL[x['id']]:
            if a in c: c=c.replace(a,b);done=True
        if not done and x['loc'] in('html',) and c.count(x.get('hq',q))==1: c=c.replace(x['hq'],f);done=True
    elif x['id'] in OV and OV[x['id']][0]:
        if c.count(q)==1: c=c.replace(q,f);done=True
    else:
        hq=x.get('hq')
        if hq and c.count(hq)==1:
            fe=html.escape(f,quote=False) if hq!=q and '&' in hq else f
            c=c.replace(hq,fe);done=True
        else:
            r=find(c,q)
            if r and '<' not in c[r[0]:r[1]]:
                c=c[:r[0]]+f+c[r[1]:];done=True
            else:
                m=minimal(c,q,f)
                if m: c=m;done=True
                elif r and balanced(c[r[0]:r[1]]): c=c[:r[0]]+f+c[r[1]:];done=True
    res[x['id']]='ok' if done else 'SKIP'
    if done: newc[p]=c
print({k:v for k,v in res.items() if v!='ok'}, sum(1 for v in res.values() if v=='ok'),'ok', len(newc),'posts')
json.dump(newc,open('newc.json','w'),ensure_ascii=False)
if mode=='go':
    import bl
    out={}
    for p,c in newc.items():
        r=bl.patch(p,{'content':c});out[p]=r['url']
    json.dump(out,open('patched_urls.json','w'));print('patched',len(out))
