import re
A=re.compile(r'<a\b([^>]*)>(\s*<img\b[^>]*display:\s*block[^>]*>\s*)</a>')
def afix(c):
    def one(m):
        at=m.group(1)
        if re.search(r"display:\s*block|float",at) or re.search(r"float",m.group(2)): return m.group(0)
        if 'style="' in at: at=re.sub(r'style="([^"]*)"',lambda s:'style="display:block;'+re.sub(r'margin-(left|right):\s*1em;?\s*','',s.group(1))+'"',at,1)
        else: at+=' style="display:block;"'
        return '<a'+at+'>'+m.group(2)+'</a>'
    return A.sub(one,c)
