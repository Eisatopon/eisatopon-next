import sys; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import *
L=lambda x1,y1,x2,y2,c=INK,w=4,extra='':f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {extra}/>'
R=lambda x,y,w,h,f,s=INK:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="3" rx="6"/>'
# k7: τρένο στη γραμμή, άνεμος κατά μήκος της γραμμής
k7=L(60,330,780,330,INK,6)+''.join(L(x,322,x,338,INK,3) for x in range(70,780,30))
k7+=R(420,230,170,90,BLUE)+R(560,190,60,40,BLUE)+R(240,250,160,70,GREY)+R(70,250,160,70,GREY)
k7+=''.join(f'<circle cx="{x}" cy="325" r="13" fill="{INK}"/>' for x in (100,200,270,370,450,560))
k7+=L(120,140,330,140,GREEN,5)+'<polygon points="330,128 352,140 330,152" fill="'+GREEN+'"/>'+txt(235,120,'άνεμος 20 μίλια/ώρα',24,GREEN,True)
k7+=L(640,140,760,140,RED,5)+'<polygon points="760,128 782,140 760,152" fill="'+RED+'"/>'+txt(710,120,'τρένο ;',24,RED,True)
k7+=txt(420,410,'Ποια είναι η ταχύτητα του τρένου;',26,INK,True)
# k12: κτίριο 15 ορόφων, παρατηρητής στον 2ο
k12=R(330,70,180,360,'#ffffff')+''.join(L(330,70+24*i,510,70+24*i,GREY,2) for i in range(1,15))
k12+=R(400,70+24*9,40,24,ORANGE)+txt(560,70+24*13+18,'2ος όροφος',22,RED,True,'start')+L(520,70+24*13+12,550,70+24*13+12,RED,3)
k12+=f'<circle cx="300" cy="{70+24*13-2}" r="9" fill="{RED}"/>'+L(300,70+24*13+7,300,70+24*14-2,RED,4)
k12+=txt(170,250,'Από πού',26,BLUE,True)+txt(170,285,'θα έρθει;',26,BLUE,True)
# k17: χωριό -> πόλη
k17=L(100,260,740,260,INK,6)+R(60,200,80,60,GREEN)+txt(100,300,'χωριό',24,GREEN,True)+R(700,170,90,90,BLUE)+txt(745,300,'πόλη',24,BLUE,True)
k17+=txt(420,200,'ηλικιωμένος ;    νεαρός ;',26,ORANGE,True)
k17+=txt(420,380,'Ποιος έχει το άλογο και ποιος το αυτοκίνητο;',24,INK,True)
print(render({'k7':card(k7,title='Παρατηρητικά παιδιά'),'k12':card(k12,title='Το παράδοξο του ανελκυστήρα'),'k17':card(k17,title='Ποιος καβάλησε το άλογο;')},'/home/user/eisatopon-next/blog-tools/batches/b299/figs'))
