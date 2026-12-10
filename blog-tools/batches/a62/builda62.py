"""a62: Άλγεβρα 2/2011–9/2011 (τελευταία παρτίδα). Ελάχιστη παρέμβαση: ελληνική eis-meta, alt, διορθώσεις."""
import json,re,html,sys
sys.path.insert(0,'../..');import light
ids=open('ids.txt').read().split()
SKIP={}
D={0: 'Πόσα τέλεια τετράγωνα βρίσκονται αυστηρά ανάμεσα στους αριθμούς 4⁹ και 9⁴; Μια άσκηση με δυνάμεις και τετράγωνα.', 1: 'Να απλοποιηθεί το κλάσμα (10⁴ + 324)(22⁴ + 324)…(58⁴ + 324)/((4⁴ + 324)(16⁴ + 324)…(52⁴ + 324)). Ένα κλασικό AIME.', 2: 'Να βρεθεί το άθροισμα των ριζών της εξίσωσης 5 + (3 + (2 + (1 + (1 + (1000 + x)²)²)²)²)² = 535829.', 3: 'Να απλοποιηθεί η παράσταση e^(ln(x + 1) + ln(x² + 1) + ln(x⁴ + 1) + … + ln(x¹²⁸ + 1)), χωρίς παρενθέσεις στο αποτέλεσμα.', 4: 'Για μη αρνητικούς a, b, c να αποδειχθεί ότι (a⁵ − a² + 3)(b⁵ − b² + 3)(c⁵ − c² + 3) ≥ (a + b + c)³. Από την USAMO 2004.', 5: 'Αν P(x) πολυώνυμο 4ου βαθμού με P(2) = P(−2) = P(−3) = −1 και P(1) = P(−1) = 1, να βρεθεί η τιμή P(0).', 6: 'Η 91η ανισότητα: για μη αρνητικούς a, b, c να αποδειχθεί μια κυκλική ανισότητα με τα (b + c)(b² + c²)/(a² + bc).', 7: 'Να βρεθεί το γινόμενο των πραγματικών ριζών της εξίσωσης x² + 18x + 30 = 2√(x² + 18x + 45). Ένα πρόβλημα του AIME.', 8: 'Η 89η ανισότητα: για μη αρνητικούς a, b, c, Σ (b³ + c³)/(a² + bc) ≥ 2Σ a²/(b + c). Ένα πρόβλημα του T. Q. Anh.', 9: 'Ένα ρωσικό βιβλίο Άλγεβρας με ασκήσεις σε τριγωνομετρία, πολυώνυμα, εκθετική και λογαριθμική συνάρτηση, χρήσιμο για τη Β΄ Λυκείου.', 10: 'Βιντεομάθημα για την Α΄ Λυκείου: κατακόρυφη και οριζόντια μετατόπιση γραφικής παράστασης σε διαδραστικό πίνακα, από τον Κώστα Αθανασιάδη.', 11: 'Διαφορετικοί θετικοί ακέραιοι a, b, …, z ικανοποιούν ισότητες με αθροίσματα τριών τετραγώνων που δίνουν τετράγωνο. Να βρεθεί ένα άθροισμα.', 12: 'Παρατηρήστε ότι 3² + 4² = 5², 10² + 11² + 12² = 13² + 14², 21² + … + 24² = 25² + … + 27². Ποιο είναι το μοτίβο;', 13: 'Αν a + 2b + 3c + 4d = 262, 4a + b + 2c + 3d = 123, 3a + 4b + c + 2d = 108 και 2a + 3b + 4c + d = 137, να βρεθεί το 27a + 28b + 29c + 30d.', 14: 'Αν η x⁴ + αx³ + βx² + αx + 1 = 0 έχει πραγματική λύση, να βρεθεί η ελάχιστη τιμή του α² + β². IMO 1973.', 15: 'Αν αβ + γδ = 38, αγ + βδ = 34 και αδ + βγ = 43 για θετικούς ακέραιους α, β, γ, δ, να βρεθεί το άθροισμα α + β + γ + δ.'}
TY={3: [('(Nα μην', '(Να μην')], 5: [('Aν Ρ(x) εί', 'Αν P(x) εί')], 6: [('0.&nbsp;Nα αποδειχ', '0.&nbsp;Να αποδειχ')], 8: [('0. Nα αποδειχ', '0. Να αποδειχ')], 14: [('για τις οποίες η εξίσω', 'για τους οποίους η εξίσω')], 15: [('α, ,β ,γ, δ', 'α, β, γ, δ')]}
DEAD=[]
out={}
for k,p in enumerate(ids):
    if k in SKIP: continue
    j=json.load(open(p+'.json'));c=j['content']
    for o,n in TY.get(k,[]):
        assert o in c,(k,o);c=c.replace(o,n)
    if k in D: desc=D[k]
    else:
        m=re.search(r'META DESCRIPTION:\s*(.*?)-->',c,re.S);desc=re.sub(r'\s+',' ',m.group(1)).strip()
    if len(desc)>180: desc=desc[:desc.rfind(' ',0,177)].rstrip(',;:')+'…'
    assert 60<=len(desc)<=180,(k,len(desc),desc)
    assert 'blog' not in desc.lower()
    c=re.sub(r'<a [^>]*href="https://www.google.com/search\?[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)
    for u in DEAD:
        c=re.sub(r'<a [^>]*href="'+re.escape(u)+r'[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)
    c=re.sub(r'<div class="eis-meta"[^>]*></div>','',c)
    c=re.sub(r'<a href="data:image[^"]*"[^>]*></a>','',c); c=re.sub(r'<div style="text-align: left;" data-x="[^"]*"></div>','',c)
    c=re.sub(r'(<a [^>]*>)?<img[^>]*(?:encrypted-tbn1\.google\.com|syvum\.com)[^>]*>(</a>)?','',c); c=c.replace('µ','μ')
    au=light.audit(c)
    if au['weakalt']:
        imgs=re.findall(r'<img\b[^>]*>',c)
        fx={i:((re.search(r'alt="([^"]*)"',imgs[i]) or [0,''])[1].strip(' ▪-') or 'Εικόνα')+' – '+re.sub(r'^\W+','',j['title'])[:80] for i in au['weakalt']}
        c=light.set_alts(c,fx)
    c=c.rstrip()+'\n'+f'<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
    wk=light.audit(c)['weakalt']
    if wk: c=light.set_alts(c,{i:desc[:150] for i in wk})
    assert not light.audit(c)['weakalt'],k
    out[p]={'content':c}
json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1)
json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out))
