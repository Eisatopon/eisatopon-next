import json,base64,urllib.parse,html,re,unicodedata
CAT={'Γεωμετρία':('#1d8a57','#eaf6ef'),'Άλγεβρα':('#6b3fb8','#f2edfb'),'Θεωρία Αριθμών':('#c2600f','#fdf1e6'),'Συνδυαστική':('#c62f22','#fdeceb'),'Γρίφοι':('#1d5fbf','#e9f0fc')}
GREY=('#4a6178','#eef2f6')
SCRIPT='''<script>(function(){if(window.eisChk)return;window.eisChk=1;function n(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/,/g,'.').replace(/\\s+/g,' ').trim()}
function num(s){var m=n(s).match(/-?\\d+(\\.\\d+)?/);return m?parseFloat(m[0]):null}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.eis-chk button');if(!b)return;var box=b.closest('.eis-chk'),inp=box.querySelector('input'),out=box.querySelector('.eis-res'),v=inp.value;if(!v.trim()){inp.focus();return}
var A=decodeURIComponent(escape(atob(box.getAttribute('data-a')))).split('|'),ok=false,x=num(v);
A.forEach(function(a){if(/^-?\\d+(\\.\\d+)?$/.test(a)){if(x!==null&&Math.abs(x-parseFloat(a))<1e-9)ok=true}else if(n(v).indexOf(n(a))>=0)ok=true});
out.innerHTML=ok?'✅ <b>Σωστά! Μπράβο.</b>':'❌ Όχι ακόμα. Δες την υπόδειξη ή ρώτα το AI.';out.style.color=ok?'#1d8a57':'#c62f22'});
document.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.closest&&e.target.closest('.eis-chk')){e.preventDefault();e.target.closest('.eis-chk').querySelector('button').click()}})})();</script>'''
def block(cat,statement_html,statement_txt,hint,answers=None,answer_html=None,kind='γρίφο'):
    c,t=CAT.get(cat,GREY)
    out=[f'<div class="eis-v2" style="--c:{c}">',
     f'<span style="display:inline-block;background:{c};color:#fff;font:700 12.5px/1 Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:6px 12px;border-radius:999px;margin:4px 0 12px;">{cat}</span>',
     f'<section style="background:{t};border-left:5px solid {c};border-radius:10px;padding:12px 18px 6px;margin:0 0 16px;text-align:left;">{statement_html}</section>',
     f'<details class="eis-hint" style="background:#fff8e1;border:1px solid #f1d98a;border-radius:10px;padding:10px 16px;margin:0 0 14px;text-align:left;"><summary style="cursor:pointer;font-weight:700;color:#8a6100;">💡 Θέλεις μια υπόδειξη;</summary><div style="margin:8px 0 2px;">{hint}</div></details>']
    if answers:
        a=base64.b64encode('|'.join(answers).encode()).decode()
        out.append(f'<div class="eis-chk" data-a="{a}" style="border:1.5px solid {c};border-radius:10px;padding:12px 16px;margin:0 0 14px;text-align:left;"><b style="display:block;color:{c};margin-bottom:8px;">✍️ Έλεγξε την απάντησή σου</b><input type="text" inputmode="text" autocomplete="off" placeholder="Γράψε την απάντηση" style="font-size:16px;padding:8px 10px;border:1px solid #b8c4d0;border-radius:8px;width:60%;max-width:260px;box-sizing:border-box;"> <button type="button" style="font:700 15px Arial,sans-serif;background:{c};color:#fff;border:0;border-radius:8px;padding:9px 16px;cursor:pointer;">Έλεγχος</button><div class="eis-res" style="margin-top:8px;font-size:16px;"></div></div>')
    if answer_html:
        out.append(f'<details style="border:1.5px solid {c};border-radius:10px;padding:10px 16px;margin:0 0 14px;text-align:left;"><summary style="cursor:pointer;font-weight:700;color:{c};">Δες την απάντηση</summary><p style="margin:8px 0 2px;">{answer_html}</p></details>')
    pr=f'Λύνω αυτόν τον {kind} από το eisatopon.gr:\n\n{statement_txt}\n\nΔώσε μου πρώτα μια μικρή υπόδειξη, όχι ολόκληρη τη λύση. Αν μετά σου ζητήσω τη λύση, εξήγησέ την βήμα-βήμα, στα ελληνικά.'
    q=urllib.parse.quote(pr)
    btn=lambda name,url: f'<a href="{url}" target="_blank" rel="noopener nofollow" style="display:inline-block;text-decoration:none;font:700 15px Arial,sans-serif;color:#fff;background:#1f2937;border-radius:8px;padding:9px 14px;margin:4px 6px 4px 0;">{name}</a>'
    out.append(f'<div style="border:1px solid #d6dde4;border-radius:10px;padding:12px 16px;margin:0 0 8px;text-align:left;"><b style="display:block;margin-bottom:6px;">🤖 Ρώτα το AI</b>{btn("ChatGPT","https://chatgpt.com/?q="+q)}{btn("Claude","https://claude.ai/new?q="+q)}<div style="font-size:13.5px;color:#5b6b7a;margin-top:6px;">Το AI μπορεί να κάνει λάθος· έλεγξε κάθε βήμα.</div></div>')
    out.append('</div>')
    if answers: out.append(SCRIPT)
    return '\n'.join(out)

def article(kind_label,body_html,info=None,links=None,source=None):
    """Επιμελημένη μορφή για αναρτήσεις που δεν είναι γρίφοι (ανακοινώσεις, άρθρα, διαλέξεις)."""
    c,t=GREY
    out=[f'<div class="eis-v2 eis-article" style="--c:{c}">',
     f'<span style="display:inline-block;background:{c};color:#fff;font:700 12.5px/1 Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:6px 12px;border-radius:999px;margin:4px 0 12px;">{kind_label}</span>']
    if info:
        rows=''.join(f'<div style="margin:2px 0;"><b>{k}:</b> {v}</div>' for k,v in info)
        out.append(f'<div style="background:{t};border-left:5px solid {c};border-radius:10px;padding:12px 18px;margin:0 0 16px;text-align:left;">{rows}</div>')
    out.append(f'<section style="text-align:left;margin:0 0 16px;">{body_html}</section>')
    if links:
        btns=''.join(f'<a href="{u}" target="_blank" rel="noopener" style="display:inline-block;text-decoration:none;font:700 15px Arial,sans-serif;color:#fff;background:#1d5fbf;border-radius:8px;padding:10px 16px;margin:4px 6px 4px 0;">{n}</a>' for n,u in links)
        out.append(f'<div style="border:1px solid #d6dde4;border-radius:10px;padding:12px 16px;margin:0 0 14px;text-align:left;"><b style="display:block;margin-bottom:6px;">🔗 Σύνδεσμοι</b>{btns}</div>')
    if source:
        out.append(f'<p style="font-size:14px;color:#5b6b7a;text-align:left;margin:6px 0 0;"><i>{source}</i></p>')
    out.append('</div>')
    return '\n'.join(out)
