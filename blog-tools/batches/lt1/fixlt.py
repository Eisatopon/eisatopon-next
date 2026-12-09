# Repair of the Blogger-editor "<" corruption (batch lt1, simple group).
import json,re,sys,os
D=os.path.dirname(os.path.abspath(__file__))
ids=open(D+'/ids.txt').read().split()
E='\\]\n</div>'
R={
0:[('x<1 p="">\n\n</1></p>','x&lt;1\\), η σειρά</p>\n\n')],
1:[('1+2=3<4 .="" div="">','1+2=3&lt;4.\n'+E),('</4></div></article>','</article>')],
2:[('\\boxed{0\\leq i<n div="">','\\boxed{0\\leq i&lt;n}\n'+E),('</n></div></article>','</article>')],
3:[('f_n=\\#\\{k:p_k<n div="">','f_n=\\#\\{k:p_k&lt;n\\}\n'+E),('</n></div></article>','</article>')],
4:[('\\Delta=b^2-4ac<0 p="">\n\n</0></p>','\\Delta=b^2-4ac&lt;0}\n\\]\n</p>\n\n')],
5:[("L'''(t)<0 p=\"\">\n\n</0></p>","L'''(t)&lt;0}\n\\]\n</p>\n\n")],
6:[('</1></div></div>\n<div class="eis-meta"','</div>\n<div class="eis-meta"')],
7:[('</x></div></div>\n<div class="eis-meta"','</div>\n<div class="eis-meta"')],
8:[('\\(0&lt;\\lambda<1 p="">\n\n</1></p>','\\(0&lt;\\lambda&lt;1\\): το διάνυσμα συρρικνώνεται.\n</p>\n\n'),
   ('\\(\\lambda<0 p="">\n\n</0></p>','\\(\\lambda&lt;0\\): το διάνυσμα αντιστρέφει τη φορά του.\n</p>\n\n')],
9:[(None,'<i_k [^>]*?(style="[^"]*")>',lambda m:'<div '+m.group(1)+'>'),
   ('</i_k></div></div>\n<div class="eis-meta"','</div></div></div>\n<div class="eis-meta"')],
10:[("f''(x_0)<0 strong=\"\" x_0=\"\">τοπικό μέγιστο</0></p></div></div>.","f''(x_0)&lt;0,\n\\]\nη καμπύλη είναι τοπικά «κοίλη προς τα κάτω» και το \\(x_0\\) είναι <strong>τοπικό μέγιστο</strong>.\n</p>"),
    ('αποφασίσουμε.\n</p>\n\n\n\n<h3','αποφασίσουμε.\n</p>\n\n</div>\n\n<h3'),(None,r'\Z',lambda m:'\n</div>')],
11:[('\\(f_{xx}<0 strong="">τοπικό μέγιστο</0></p></div></div>.','\\(f_{xx}&lt;0\\), έχουμε <strong>τοπικό μέγιστο</strong>.\n</p>'),
    ('\\(D<0 strong="">σαγματικό σημείο</0></p>.','\\(D&lt;0\\), έχουμε <strong>σαγματικό σημείο</strong>.\n</p>'),
    ('D=(2)(-2)-0^2=-4<0 .="" div="">','D=(2)(-2)-0^2=-4&lt;0.\n'+E),
    ('</strong></div></0></div>','</strong></div>'),
    ('αποφασίσουμε.\n</p>\n\n\n\n<h3','αποφασίσουμε.\n</p>\n\n</div>\n\n<h3'),(None,r'\Z',lambda m:'\n</div>')],
12:[('n<1000 div="">','n&lt;1000,\n'+E),('</1000></div></details>','</details>')],
13:[('f(k)<n f="" k="" le="" p="">\n\n</n></p>','f(k)&lt;n\\le f(k+1).\n\\]\n</p>\n\n')],
14:[('x^2+2x-8<0 .="" div="">','x^2+2x-8&lt;0.\n'+E),('</0></div></div></div>','</div></div>')],
15:[('0&lt;\\lambda<c div="">','0&lt;\\lambda&lt;c^2,\n'+E),('</c></div>\n\n<!--ALT','\n\n<!--ALT')],
16:[('0&lt;\\frac1{\\varphi}<1 div="">','0&lt;\\frac1{\\varphi}&lt;1,\n'+E),('|r|<1 div="">','|r|&lt;1,\n'+E),
    ('</1></div>\n\n<!--ALT','\n\n<!--ALT'),('--></1></div></div>','--></div>')],
17:[('\\(1324<1961 p="">\n</1961></p>','\\(1324&lt;1961\\), η συνάρτηση</p>\n'),
    ('(f(2)&nbsp;<1 f="" n="" strong="">κάθε&nbsp;</1>','\\(f(2)&lt;1\\), άρα και \\(f(n)&lt;1\\) για <strong>κάθε</strong>&nbsp;')],
18:[('\\(0<x p-1="" p="">\n</x></p>','\\(0&lt;x&lt;p-1\\). Το δημόσιο κλειδί είναι</p>\n')],
19:[('<1 frac="" n="2}^{N}\\left(\\frac{1}{n-1}-\\frac{1}{n}\\right)" p="" sum_="">\n\n  </1></p>','&lt;1+\\sum_{n=2}^{N}\\left(\\frac{1}{n-1}-\\frac{1}{n}\\right)\n    =2-\\frac{1}{N}&lt;2.\n  \\]</p>\n\n  ')],
20:[("\\(v'<v p=\"\">\n</v></p>","\\(v'&lt;v\\).</p>\n"),
    ("\\(v''<v v=\"\">v'&gt;v''&gt;\\cdots\\)","\\(v''&lt;v'\\) με τις ίδιες ιδιότητες, και συνεχίζοντας έτσι παίρνουμε μια άπειρη γνησίως φθίνουσα ακολουθία θετικών ακεραίων \\(v&gt;v'&gt;v''&gt;\\cdots\\)"),
    ('αποδεικνύεται.</v></p>\n<p></p></div>','αποδεικνύεται.</p>\n</div>')],
21:[('\\(k<n 2.="" fermat="" n-2="" n="" neq2="" p="">\n</n></p></div>','\\(k&lt;n\\)) όσο και τον \\(F_n\\). Αφού ο \\(F_k\\) είναι ένας από τους παράγοντες του γινομένου \\(F_0F_1\\cdots F_{n-1}=F_n-2\\), ο \\(p\\) διαιρεί τους \\(F_n-2\\) και \\(F_n\\), άρα και τη διαφορά τους \\(2\\). Επομένως \\(p=2\\). Όμως κάθε αριθμός Fermat είναι περιττός, οπότε \\(p\\neq2\\) — άτοπο.</p>\n</div>')],
22:[('\\(c<0 ac="b^2-q\\)" c="" le-1="" p="">\n\n</0></p>','\\(c&lt;0\\), τότε \\(c\\le-1\\) και από τη σχέση \\(ac=b^2-q\\) θα είχαμε</p>\n\n'),
    ('\\(0<c b="" h4="">','\\(0&lt;c&lt;b\\);</h4>'),
    ('\\(0<c b="" p="">\n\n</c></p>','\\(0&lt;c&lt;b\\).</p>\n\n'),
    ('\\(0<c a="" b="" le="" p="">\n\n</c></p>','\\(0&lt;c&lt;b\\le a\\), έχουμε</p>\n\n'),
    ('\\[b+c<a b="" div="">','\\[b+c&lt;a+b,\\]\n</div>'),
    ('</c><p></p><p></p></h4><p></p></div>','')],
25:[('(<0 .2="" b="">κατανομή της στο χρόνο<span></span></0></p>','(&lt;0,2%), επηρεάζει όμως την <b>κατανομή της στο χρόνο</b>.\n    </p>')],
}
# generic: drop leftover corrupted tags (non-HTML names whose attributes are all empty) — content kept
KN=set('a abbr article aside b blockquote br caption center cite code col colgroup dd del details dfn div dl dt em figcaption figure font footer h1 h2 h3 h4 h5 h6 header hr i iframe img input ins kbd label li main mark nav ol output p pre q s samp section small source span strike strong sub summary sup table tbody td tfoot th thead tr tt u ul var video audio script style canvas svg noscript object embed param map area form select option textarea button wbr'.split())
def junk(c):
    def f(m):
        n=m.group(2).lower()
        if n in KN or ':' in n or '-' in n: return m.group(0)
        if m.group(1)=='' and re.sub(r'\s*[^\s=]+=""|\s*style="[^"]*"','',m.group(3)).strip(): return m.group(0)
        return ''
    return re.sub(r'<(/?)([0-9a-zA-Z_]+)((?:\s[^<>]*)?)>',f,c)
def strip(c): return re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->','',c,flags=re.S|re.I)
def bal(c,t):
    s=strip(c); return len(re.findall(r'<%s\b'%t,s))-len(re.findall(r'</%s>'%t,s))
out={}
todo=list(R)+[39,51,55,58]
for i in todo:
    d=json.load(open(f'{D}/{ids[i]}.json')); c=d['content']; b0=(bal(c,'div'),bal(c,'p'))
    for r in R.get(i,[]):
        if r[0] is None:
            c,n=re.subn(r[1],r[2],c,count=1)
        else:
            n=c.count(r[0]); c=c.replace(r[0],r[1])
        assert n>=1,(i,r[0][:60])
    c=junk(c)
    bad=[m.group(0) for m in re.finditer(r'<(/?)([0-9][^\s>]*|[a-z_0-9]*_[a-z_0-9]*)(\s[^>]*)?>',strip(c))]
    print(i,ids[i],'div/p before',b0,'after',(bal(c,'div'),bal(c,'p')),'left',bad[:3])
    out[ids[i]]=c
json.dump(out,open(D+'/fix/new-content.json','w'),ensure_ascii=False,indent=0)
