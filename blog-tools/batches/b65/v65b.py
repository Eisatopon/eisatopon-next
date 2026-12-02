ones='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
tens='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def u1000(n):
  s=''
  if n>=100: s+=ones[n//100]+'hundred';n%=100
  if n>=20: s+=tens[n//10]+(ones[n%10] if n%10 else '')
  elif n>0: s+=ones[n]
  return s
def name(n):
  if n==10**12: return 'onetrillion'
  parts=[];
  for val,w in [(10**9,'billion'),(10**6,'million'),(1000,'thousand')]:
    if n>=val: parts.append(u1000(n//val)+w);n%=val
  if n: parts.append(u1000(n))
  return ''.join(parts)
assert name(362)=='threehundredsixtytwo' and name(1000)=='onethousand'
W=sorted((name(i),i) for i in range(1,1001))
# check examples
d=[w for w,i in W];print(d[d.index('fiftyfour')+1], d[d.index('threehundredsixtytwo')+1], d[d.index('twohundred')-1])
print('first odd ≤1000:',min((name(i),i) for i in range(1,1001,2)))
# bonus via DP over groups
G=[u1000(i) for i in range(1000)]
U=min(G[i] for i in range(1,1000,2))
def best(prev,word):
  opts=[prev]+[G[t]+word+prev for t in range(1,1000)]
  return min(opts)
s1=best(U,'thousand');s2=best(s1,'million');s3=best(s2,'billion')
print('bonus',s3)
