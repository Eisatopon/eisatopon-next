import sys,os; sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
from figs import render
W,H=840,460
DEFS='''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fa4dd"/><stop offset=".7" stop-color="#bfe0f6"/><stop offset="1" stop-color="#f3f9fd"/></linearGradient>
<linearGradient id="far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb8cf"/><stop offset="1" stop-color="#c6d6e3"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b3d98a"/><stop offset="1" stop-color="#86bd62"/></linearGradient>
<linearGradient id="h2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fbf5b"/><stop offset="1" stop-color="#4f8f3a"/></linearGradient>
<linearGradient id="boiler" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a7aa3"/><stop offset=".35" stop-color="#2f4b70"/><stop offset="1" stop-color="#18263a"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c47a45"/><stop offset="1" stop-color="#8a4f27"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8d8d"/><stop offset="1" stop-color="#b0b0b0"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f2e6d2"/><stop offset="1" stop-color="#dccab0"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d6ecfa"/><stop offset="1" stop-color="#7fb2d8"/></linearGradient>
<linearGradient id="horse" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a0612f"/><stop offset="1" stop-color="#6b3b17"/></linearGradient>
<linearGradient id="car" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e05547"/><stop offset="1" stop-color="#9e2a1f"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fff6c8"/><stop offset=".5" stop-color="#ffd966"/><stop offset="1" stop-color="#ffd966" stop-opacity="0"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter><filter id="soft"><feGaussianBlur stdDeviation="2.5"/></filter>'''
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif"><defs>{DEFS}<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs><g clip-path="url(#r)">{b}</g></svg>'
def cloud(x,y,s=1,o=.95):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#fff" opacity="{o}"><ellipse cx="0" cy="0" rx="42" ry="18"/><circle cx="-18" cy="-12" r="18"/><circle cx="10" cy="-20" r="24"/><circle cx="34" cy="-6" r="16"/></g>'
def tree(x,y,s=1,c='#3f7f34'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="4" cy="2" rx="22" ry="5" fill="#000" opacity=".15"/><rect x="-4" y="-34" width="8" height="36" fill="#6d4a2b"/>'
            f'<circle cx="0" cy="-52" r="26" fill="{c}"/><circle cx="-14" cy="-40" r="16" fill="{c}"/><circle cx="14" cy="-42" r="17" fill="{c}"/><circle cx="-6" cy="-62" r="12" fill="#5c9e48" opacity=".7"/></g>')
def person(x,y,shirt,hair='#4a3020',s=1,old=False,sit=False):
    legs='' if sit else f'<rect x="-6" y="18" width="5" height="22" rx="2" fill="#34495e"/><rect x="1" y="18" width="5" height="22" rx="2" fill="#34495e"/>'
    if sit: legs='<path d="M-6 18 h22 v6 h-22Z" fill="#34495e"/><rect x="11" y="18" width="5" height="18" rx="2" fill="#34495e"/>'
    beard='<path d="M-8 -9 q8 4 16 0 q1 12 -8 14 q-9 -2 -8 -14Z" fill="#eeeeee"/>' if old else ''
    cane='<path d="M14 0 l6 40" stroke="#6d4a2b" stroke-width="3"/>' if old else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="41" rx="12" ry="3" fill="#000" opacity=".15"/>{legs}'
            f'<rect x="-9" y="-2" width="18" height="24" rx="6" fill="{shirt}"/><rect x="-13" y="0" width="5" height="18" rx="2" fill="{shirt}"/><rect x="8" y="0" width="5" height="18" rx="2" fill="{shirt}"/>'
            f'<circle cx="0" cy="-12" r="9" fill="#f1c9a5"/><path d="M-10 -11 a10 10 0 0 1 20 0 q-3 -5 -10 -5 q-7 0 -10 5Z" fill="{hair}"/>{beard}{cane}'
            f'<circle cx="-3" cy="-12" r="1.2" fill="#263238"/><circle cx="3" cy="-12" r="1.2" fill="#263238"/></g>')
SKY=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'

