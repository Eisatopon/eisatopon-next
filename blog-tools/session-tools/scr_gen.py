import json,re,os,collections
from fractions import Fraction as F
from scr import ex,val
S=os.environ['S'];g=collections.defaultdict(list)
def steps(s):
    # αποτίμηση βήμα βήμα με αναδρομική ανάλυση
    t=re.findall(r'\d+|[()+−×:]',s);p=[0];out=[]
    sh=lambda v:str(v.numerator) if v.denominator==1 else f'{v.numerator}/{v.denominator}'
    def atom():
        if t[p[0]]=='(':
            p[0]+=1;v=add();p[0]+=1;return v
        v=F(int(t[p[0]]));p[0]+=1;return v
    def bi(sub,ops):
        v=sub()
        while p[0]<len(t) and t[p[0]] in ops:
            o=t[p[0]];p[0]+=1;w=sub()
            r={'+':lambda:v+w,'−':lambda:v-w,'×':lambda:v*w,':':lambda:v/w}[o]()
            f=lambda q:'('+sh(q)+')' if q.denominator>1 or q<0 else sh(q)
            out.append((f'{f(v)} {o} {f(w)} = {sh(r)}',o));v=r
        return v
    mul=lambda:bi(atom,'×:')
    add=lambda:bi(mul,'+−')
    return add(),out
NM={'+':'πρόσθεση','−':'αφαίρεση','×':'πολλαπλασιασμός',':':'διαίρεση'}
rows=[]
for b in('sc1','sc2','sc3'):
    ids=open(f'batches/{b}/ids.txt').read().split()
    for k,i in enumerate(ids):
        c=json.load(open(f'batches/{b}/{i}.json'))['content']
        x=re.sub(r'\s+',' ',re.sub('<[^>]+>','',c).replace('&nbsp;',' '))
        m=re.search(r'τους αριθμούς ([\d, και$]+?),? (?:από μία|καθέναν).*?τον αριθμό\s*\$?(\d+)',x)
        assert m,(b,k);n=tuple(sorted(map(int,re.findall(r'\d+',m[1]))));T=int(m[2]);rows.append((b,k,i,n,T,c));g[n,T].append((b,k,i))
rep=collections.defaultdict(lambda:['',[],[]]);dup=[];skip=collections.defaultdict(list)
for b,k,i,n,T,c in rows:
    v=g[n,T];keep=next((q for q in v if q[:2]==('sc3',49)),v[0])
    if (b,k,i)!=keep: skip[b].append(k);dup.append(f'{i}\t{keep[2]}\tίδιοι αριθμοί {n} και στόχος {T}')
    N=', '.join(map(str,n));s=ex(n)[F(T)][1];r,st=steps(s);assert r==T==val(s)
    A=f'{", ".join(map(str,n[:-1]))} και {n[-1]}'
    title=f'Με {A} και τις τέσσερις πράξεις: Πώς σχηματίζεται το {T};'
    if n==(1,3,4,6) and T==24 or n==(3,3,8,8) and T==24: pass
    rep[b][1].append(f'## TITLE {k}: {title}')
    rep[b][2].append(f'- {k}: Χρησιμοποιήστε τους αριθμούς {A} από μία φορά και τις τέσσερις πράξεις για να σχηματίσετε το {T}. Με υπόδειξη και λύση βήμα βήμα.')
    if (b,k)==('sc3',49): continue
    img=re.search(r'<img[^>]*>',c);img=re.sub(r' alt="[^"]*"',' alt="Ο Χόμερ Σίμπσον σκέφτεται με το χέρι στο κεφάλι"',img[0]) if img else ''
    ext=''
    if 'Λίγο δύσκολο' in c: ext+='\n<p><i>(Λίγο δύσκολο)</i></p>'
    q=re.search(r'<i>\s*(T|Τ)ον γρίφο.*?</i>',c,re.S)
    if q: ext+='\n<p>'+q[0]+'</p>'
    fr=' Στην πορεία εμφανίζεται κλάσμα.' if any('/' in a for a,_ in st) else ''
    body=f'''<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">
<div style="text-align:center;">{img}</div>
<div style="background:#fff8e1;border-left:5px solid #f9a825;border-radius:10px;margin:20px 0;padding:18px 22px;">
<p style="margin:0;">Χρησιμοποιώντας τους αριθμούς <span style="color:blue;font-size:large;">{A}</span> από μία φορά και τις τέσσερις πράξεις (όχι απαραίτητα όλες), να σχηματίσετε τον αριθμό <span style="color:#cc0000;font-size:large;">{T}</span>. Επιτρέπονται παρενθέσεις.</p>
</div>{ext}
<details><summary>Υπόδειξη</summary><p>Σε μία λύση, η τελευταία πράξη είναι {NM[st[-1][1]]}.{fr}</p></details>
<details><summary>Απάντηση</summary>
<p>Μία λύση είναι η εξής: <strong>{s} = {T}</strong></p>
<p>Βήμα βήμα: {"· ".join(a for a,_ in st)}.</p>
</details>
</article>'''
    o=c.strip();assert '```' not in o
    rep[b][0]+=f'## {k} — {title}\nOLD:\n```\n{o}\n```\nNEW:\n```\n{body}\n```\nEvidence: πλήρης αναζήτηση με κλάσματα, {s} = {T}\n'
for b,(e,t,d) in rep.items():
    open(f'{S}/{b}_rep_A.md','w').write(e+'\n'.join(t)+'\n## DESC\n'+'\n'.join(d)+'\n')
    open(f'{S}/_cfg_{b}.py','w').write("SKIP={k:'x' for k in %r}\nDRAFT={}\nEXTDEL={}\nIMGFIX={}\nALT={}\nNEWT={}\nOVR={}\n"%skip[b])
open(S+'/sc_dup.txt','w').write('\n'.join(dup)+'\n');print(len(rows),'διπλά',len(dup))
P=json.load(open(S+'/q/all15.json'));L={r[2] for r in rows};T0={p['t'] for p in P if p['id'] not in L}
al=[t.split(': ',1)[1] for b in rep for t in rep[b][1]];print('ίδιοι τίτλοι στο blog',[t for t in al if t in T0],max(map(len,al)),al[3])
