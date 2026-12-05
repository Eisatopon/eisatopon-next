"""Εικόνες για αναρτήσεις χωρίς εικόνα: SVG -> PNG (Playwright) -> data URI μέσα στην ανάρτηση.
Κανόνες: χωρίς AI, χωρίς αγγλικά, χωρίς να φανερώνουν τη λύση."""
import base64, subprocess, os, html
HERE=os.path.dirname(os.path.abspath(__file__))
BG='#e8f1fb'; INK='#263238'; BLUE='#2f6fb5'; RED='#c0392b'; ORANGE='#e8833a'; GREEN='#2e8b57'; GREY='#cfd8e3'
FONT='DejaVu Sans, Arial, sans-serif'
def card(body,W=840,H=460,title=None):
    t=f'<text x="{W/2}" y="58" text-anchor="middle" font-size="30" font-weight="bold" fill="{INK}">{html.escape(title)}</text>' if title else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}"><rect width="{W}" height="{H}" rx="18" fill="{BG}"/>{t}{body}</svg>'
def txt(x,y,s,size=24,fill=INK,bold=False,anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"{" font-weight=\"bold\"" if bold else ""}>{html.escape(str(s))}</text>'
def render(svgs,outdir):
    """svgs: dict όνομα->svg. Επιστρέφει dict όνομα->διαδρομή png."""
    os.makedirs(outdir,exist_ok=True); paths=[]
    for k,s in svgs.items():
        p=os.path.join(outdir,f'{k}.svg'); open(p,'w').write(s); paths.append(p)
    subprocess.run(['node',os.path.join(HERE,'svg2png.cjs'),*paths],check=True,cwd=HERE)
    return {k:os.path.join(outdir,f'{k}.png') for k in svgs}
def imgd(png,w,alt):
    b=base64.b64encode(open(png,'rb').read()).decode()
    return f'<div style="text-align:center;margin:8px 0 10px;"><img src="data:image/png;base64,{b}" alt="{html.escape(alt)}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>'
