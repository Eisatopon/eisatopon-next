import bl,json,re,sys
D=json.load(open('/tmp/claude-0/s/031302909318/scratchpad/live18.json'))
R=re.compile(r'<div class="eis-eq-center" style="margin:0 0 4px;">\$\$(.*?)\$\$</div>',re.S)
for k in sys.argv[1:]:
    p=D[k]['id'];c=bl.get(p)['content']
    c2=R.sub(lambda m:'<div style="text-align:center;margin:4px 0;line-height:1.2;overflow-x:auto;">$\\displaystyle '+m.group(1)+'$</div>',c)
    if c2!=c: bl.patch(p,{'content':c2});print(k,'ok')
