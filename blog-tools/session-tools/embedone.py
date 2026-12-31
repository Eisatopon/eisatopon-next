# embedone.py <id> <κομμάτι src> <αρχείο εικόνας> : ενσωμάτωση τοπικής εικόνας σε ζωντανή ανάρτηση
import bl,json,re,sys,io,base64
from PIL import Image
i,name,f=sys.argv[1:4];p=bl.get(i);c=p['content'];g=[x for x in re.findall(r'<img[^>]*>',c) if name in x];assert g,'δεν βρέθηκε'
m=Image.open(f)
if m.mode!='RGB':m=m.convert('RGBA');w=Image.new('RGBA',m.size,'white');w.alpha_composite(m);m=w.convert('RGB')
m.thumbnail((900,900));o=io.BytesIO();m.save(o,'JPEG',quality=86);json.dump(p,open(f'batches/misc/{i}_pre_wm.json','w'),ensure_ascii=False)
for x in g:c=c.replace(x,re.sub(r'src="[^"]*"','src="data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()+'"',x))
bl.patch(i,{'content':c});print('ok',i,m.size)
