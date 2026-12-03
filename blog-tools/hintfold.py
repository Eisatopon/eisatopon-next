"""Μετατρέπει το ανοιχτό κουτί «💡 Υπόδειξη» σε πτυσσόμενο (κλικ για άνοιγμα)."""
import re
OLD=re.compile(r'<div style="background:#fff8e1;border:1px solid #f1d98a;border-radius:10px;padding:12px 16px;margin:0 0 14px;text-align:left;"><b style="display:block;color:#8a6100;">💡 Υπόδειξη</b>(.*?)</div>',re.S)
NEW='<details class="eis-hint" style="background:#fff8e1;border:1px solid #f1d98a;border-radius:10px;padding:10px 16px;margin:0 0 14px;text-align:left;"><summary style="cursor:pointer;font-weight:700;color:#8a6100;">💡 Θέλεις μια υπόδειξη;</summary><div style="margin:8px 0 2px;">{}</div></details>'
def fold(c):
    ms=OLD.findall(c)
    if len(ms)!=1 or '<div' in ms[0]: return c,False
    return OLD.sub(lambda m:NEW.format(m.group(1)),c),True
