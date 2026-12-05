import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
S={}
# 2 τένις
def person(x,y,c,n):
    return f'<circle cx="{x}" cy="{y}" r="22" fill="{c}"/><rect x="{x-26}" y="{y+26}" width="52" height="70" rx="14" fill="{c}"/>'+txt(x,y+125,n,22,INK,True)
b=f'<rect x="200" y="120" width="440" height="230" rx="10" fill="#2e8b57"/><line x1="420" y1="120" x2="420" y2="350" stroke="#fff" stroke-width="6"/>'
b+=person(300,170,BLUE,'')+person(540,170,RED,'')+txt(300,330,'παίζει',20,'#fff')+txt(540,330,'παίζει',20,'#fff')
b+=person(110,190,GREY.replace('#cfd8e3','#9aa5b1'),'περιμένει')
b+=txt(420,410,'ο ηττημένος βγαίνει, ο νικητής μένει',22)
S['k2']=card(b,title='Δύο παίζουν, ένας περιμένει')
# 10 πέντε σημεία
b=f'<line x1="80" y1="240" x2="760" y2="240" stroke="{INK}" stroke-width="4"/>'
for x in (100,220,370,560,740):
    b+=f'<circle cx="{x}" cy="240" r="12" fill="{BLUE}"/>'
b+=txt(420,330,'2, 4, 5, 7, 8, k, 13, 15, 17, 19',30,ORANGE,True)+txt(420,380,'οι 10 αποστάσεις ανά δύο',22)
S['k10']=card(b,title='Πέντε σημεία σε μια ευθεία')
# 12 ψηφία ψηφιακής οθόνης
SEG={0:'abcdef',1:'bc',2:'abged',5:'afgcd',6:'afgedc',8:'abcdefg',9:'abcdfg'}
def digit(x,y,d,s=1,c=INK):
    w,h=40*s,70*s; L={'a':(x,y,x+w,y),'b':(x+w,y,x+w,y+h/2),'c':(x+w,y+h/2,x+w,y+h),'d':(x,y+h,x+w,y+h),'e':(x,y+h/2,x,y+h),'f':(x,y,x,y+h/2),'g':(x,y+h/2,x+w,y+h/2)}
    return ''.join(f'<line x1="{L[k][0]}" y1="{L[k][1]}" x2="{L[k][2]}" y2="{L[k][3]}" stroke="{c}" stroke-width="{7*s}" stroke-linecap="round"/>' for k in SEG[d])
b=f'<rect x="60" y="110" width="720" height="150" rx="16" fill="#cfe3c8" stroke="{INK}" stroke-width="3"/>'
for i,d in enumerate([0,1,2,5,6,8,9]):
    b+=digit(110+i*95,145,d)
b+=txt(420,320,'ποια ψηφία διαβάζονται και ανάποδα;',26,INK,True)
S['k12']=card(b,title='Η οθόνη της αριθμομηχανής ανάποδα')
print(render(S,'/home/user/eisatopon-next/blog-tools/batches/b277/figs'))
