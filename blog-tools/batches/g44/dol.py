import re
def dol(c):
    parts=re.split(r'(<script.*?</script>)',c,flags=re.S)
    for i in range(0,len(parts),2):
        h=parts[i]
        h=re.sub(r'\$\$(.{1,400}?)\$\$',lambda m:'\\['+m.group(1).replace('\u200b','').replace('&nbsp;',' ').strip()+'\\]',h,flags=re.S)
        h=re.sub(r'\$([^$<]{1,300}?)\$',lambda m:'\\('+m.group(1).replace('\u200b','').replace('&nbsp;',' ').strip()+'\\)',h)
        parts[i]=h
    return ''.join(parts)
