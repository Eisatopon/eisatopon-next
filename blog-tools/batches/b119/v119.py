import sympy as sp, math, datetime, heapq
def pyr(n,given):
    b=sp.symbols(f'b0:{n}');rows=[list(b)]
    while len(rows[-1])>1: r=rows[-1]; rows.append([r[i]+r[i+1] for i in range(len(r)-1)])
    rows=rows[::-1]
    s=sp.solve([rows[r][i]-v for (r,i),v in given.items()],b,dict=True)
    if not s: return None
    return [[sp.simplify(x.subs(s[0])) for x in row] for row in rows]
print('A',pyr(4,{(0,0):50,(1,0):26,(2,2):9,(3,1):8}))
print('B',pyr(4,{(1,1):59,(2,1):27,(3,0):10,(3,1):4}))
print('C',pyr(4,{(0,0):1,(2,1):1,(3,0):6,(3,2):2}))
print('D',pyr(5,{(2,0):4,(2,2):-2,(3,0):6,(3,3):2,(4,0):8,(4,4):6}))
print('9',299999/7, 10*42857+1, 3*142857)
# 11 chain
r1=50-19;x=434/r1;r3=13*26;c=r3-50;r5=747/83;e=13-r5;r7=38*13;g=747-r7;r9=25+34;i=r9-38;r11=875/5;k=r11/25
print('11',x,r1,c,r3,e,r5,g,r7,i,r9,k,r11)
# 14 rolling: center path length / 2pi r
print('14 rotations',(720*math.pi/180*2)/(2*math.pi))
# 17 check trick for 1900-1999 with leap adjustment
code=[0,3,3,6,1,4,6,2,5,0,3,5]
bad=[]
for y in range(1900,2000):
    for m in range(1,13):
        for dd in (1,15,28):
            dt=datetime.date(y,m,dd);yy=y%100
            v=(dd+code[m-1]+yy//4+yy)
            if m<=2 and yy%4==0 and y!=1900: v-=1
            w=v%7  # 0 Sunday
            true=(dt.isoweekday())%7
            if w!=true: bad.append(dt)
print('17 bad (with leap adj)',len(bad),bad[:3],'19/6/1980',datetime.date(1980,6,19).strftime('%A'))
# 5 cable: grid Dijkstra on box surface (approx)
L,W,H=30,12,12
