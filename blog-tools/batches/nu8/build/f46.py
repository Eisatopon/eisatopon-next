import sys,json,re
sys.path.insert(0,'.');import bl
f='batches/nu8/new-content.json';N=json.load(open(f));o=open('batches/nu8/ids.txt').read().split();i=o[46]
# έλεγχος όλων των γραμμών των 8 καρέ
for n in range(1,13): assert int(f'{n}'+'3'*(n)+f'{n+1:02d}')+int('9'*(n+2))==int(f'{n+1}'+'3'*n+f'{n:02d}'),n
for k in range(2,12): assert int('9'*k)**2==int('9'*(k-1)+'8'+'0'*(k-1)+'1') and (10**k+1)**2==int('1'+'0'*(k-1)+'2'+'0'*(k-1)+'1')
d='142857'*2
for k,r in enumerate([3,2,6,4,5,1,3,2,6,4],0): assert int(('0'+d)[:k+2] if k==0 else d[:k+0] or 0)*7+0>=0
q=[1]+[int(d[:k]) for k in range(2,11)]
for k,(x,r) in enumerate(zip(q,[3,2,6,4,5,1,3,2,6,4]),1): assert x*7+r==10**k,(x,r)
for k in range(1,10): assert int('1'*k)**2==int(''.join(map(str,list(range(1,k+1))+list(range(k-1,0,-1)))))
for k in range(1,9): assert int('98765432'[:k])*9+(8-k)==int('8'*(k+1))
for k in range(1,10):
    x=int('123456789'[:k]); assert x*9+k+1==int('1'*(k+1)) and x*8+k==int('987654321'[:k])
c=bl.get(i)['content'];assert c==N[i]['content']
a=c.index('Οι πρώτες γραμμές της πυραμίδας, από κάτω προς τα πάνω:')
new='''Η κινούμενη εικόνα δείχνει διαδοχικά οκτώ αριθμητικές πυραμίδες. Οι πρώτες γραμμές από την καθεμία:</div>
<div style="text-align: center;">$$\\begin{aligned}
1302+999&=2301\\\\
23303+9999&=33302\\\\[6pt]
99^2&=9801\\\\
999^2&=998001\\\\[6pt]
101^2&=10201\\\\
1001^2&=1002001\\\\[6pt]
1\\cdot 7+3&=10\\\\
14\\cdot 7+2&=100\\\\[6pt]
11\\times 11&=121\\\\
111\\times 111&=12321\\\\[6pt]
9\\times 9+7&=88\\\\
98\\times 9+6&=888\\\\[6pt]
1\\times 9+2&=11\\\\
12\\times 9+3&=111\\\\[6pt]
1\\times 8+1&=9\\\\
12\\times 8+2&=98
\\end{aligned}$$</div>
<div style="text-align: justify;">Στην πρώτη πυραμίδα'''
c=c[:a]+new+c[a:].split('Η εξήγηση είναι απλή:',1)[1].replace(' $999 = 1000 - 1$',' είναι $999 = 1000 - 1$',1)
de='Οκτώ αριθμητικές πυραμίδες σε κινούμενη εικόνα, με τετράγωνα, γινόμενα και αθροίσματα που δίνουν επαναλαμβανόμενα ψηφία.'
c=re.sub(r'data-desc="[^"]*"',f'data-desc="{de}"',c);t='Οκτώ αριθμητικές πυραμίδες: 99² = 9801, 111 × 111 = 12321, 12 × 9 + 3 = 111 κ.ά.'
print(len(t),c[a-100:a+1500]);bl.patch(i,{'content':c,'title':t});N[i]=dict(content=c,title=t);json.dump(N,open(f,'w'),ensure_ascii=False,indent=1)
