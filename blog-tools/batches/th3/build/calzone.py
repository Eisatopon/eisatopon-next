import numpy as np, os
from PIL import Image, ImageDraw, ImageFont
P=np.array([0.32,0.22,0.25]);A0=np.radians(12)
def par(x,y,z): return (np.floor(((np.arctan2(y-P[1],x-P[0])-A0)%(2*np.pi))/(np.pi/4)).astype(int)+(z>P[2]))%2
# έλεγχος: ίσοι όγκοι (πλέγμα μέσων σημείων)
g=(np.arange(300)+.5)/150-1;X,Y,Z=np.meshgrid(g,g,g,indexing='ij');m=X*X+Y*Y+Z*Z<=1
b=par(X,Y,Z)[m];r=b.mean();print('μερίδιο',r);assert abs(r-.5)<2e-3
W,H=2400,1440;im=Image.new('RGB',(W,H),(18,48,79));D=ImageDraw.Draw(im)
Ye=np.array([255,209,102]);Bl=np.array([74,112,150])
F=lambda s,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
# σφαίρα: ορθογραφική προβολή
el=np.radians(24);R=400;cx,cy=660,730
f=np.array([0.75,-1.0,0]);f/=np.linalg.norm(f);v=np.array([f[0]*np.cos(el),f[1]*np.cos(el),np.sin(el)])
rt=np.array([-f[1],f[0],0]);up=np.cross(v,rt)
if up[2]<0: up=-up
u,w=np.meshgrid((np.arange(2*R)+.5)/R-1,1-(np.arange(2*R)+.5)/R);q=u*u+w*w;ins=q<1
d=np.sqrt(np.where(ins,1-q,0));p=u[...,None]*rt+w[...,None]*up+d[...,None]*v
c=np.where(par(p[...,0],p[...,1],p[...,2])[...,None]==0,Ye,Bl)*(0.45+0.55*d[...,None])
# γραμμές τομών
pr=par(p[...,0],p[...,1],p[...,2])
from scipy.ndimage import binary_dilation
e=np.zeros_like(ins);e[1:]|=pr[1:]!=pr[:-1];e[:,1:]|=pr[:,1:]!=pr[:,:-1];e=binary_dilation(e,iterations=2)
c[e]=255
a=np.array(im);s=a[cy-R:cy+R,cx-R:cx+R];s[ins]=c[ins].astype('uint8');im=Image.fromarray(a);D=ImageDraw.Draw(im)
pj=lambda k:(cx+R*(k@rt),cy-R*(k@up))
h=np.sqrt(1-P[0]**2-P[1]**2);top=np.array([P[0],P[1],h]);bot=np.array([P[0],P[1],-h])
D.line([pj(top),pj(top+[0,0,.42])],fill='white',width=7)
x0,y0=pj(bot);x1,y1=pj(bot-[0,0,.55])
t=(cy+np.sqrt(max(0,R*R-(x0-cx)**2)));D.line([(x0,t),(x1,t+55)],fill='white',width=7)
# οριζόντια τομή στο ύψος του P
r=np.sqrt(1-P[2]**2);S=430;ox,oy=1740,730;n=2*S
u,w=np.meshgrid((np.arange(n)+.5)/S-1,1-(np.arange(n)+.5)/S);ins=u*u+w*w<1
k=par(u*r,w*r,np.full_like(u,1.0));c=np.where(k[...,None]==0,Ye,Bl)
e=np.zeros_like(ins);e[1:]|=k[1:]!=k[:-1];e[:,1:]|=k[:,1:]!=k[:,:-1];e=binary_dilation(e,iterations=2);c[e]=255
a=np.array(im);s=a[oy-S:oy+S,ox-S:ox+S];s[ins]=c[ins].astype('uint8');im=Image.fromarray(a);D=ImageDraw.Draw(im)
D.ellipse([ox-S,oy-S,ox+S,oy+S],outline='white',width=5)
qx,qy=ox+S*P[0]/r,oy-S*P[1]/r;D.ellipse([qx-15,qy-15,qx+15,qy+15],fill=(220,40,40),outline='white',width=4)
D.rounded_rectangle([qx+36,qy-104,qx+100,qy-30],12,fill=(18,48,79));D.text((qx+68,qy-67),'P',font=F(54,True),fill='white',anchor='mm')
D.ellipse([cx-R,cy-R,cx+R,cy+R],outline='white',width=5);D.text((W/2,90),'Το θεώρημα του καλτσόνε',font=F(68,True),fill=(255,209,102),anchor='mm')
D.text((cx,1330),'16 κομμάτια: 8 κίτρινα, 8 γαλάζια',font=F(44),fill=(207,224,240),anchor='mm')
D.text((ox,1330),'Η οριζόντια τομή στο σημείο P, από πάνω',font=F(44),fill=(207,224,240),anchor='mm')
im.resize((1200,720),Image.LANCZOS).save(os.environ['OUT'],quality=90)
