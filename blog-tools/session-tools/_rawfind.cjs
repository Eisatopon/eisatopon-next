const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({userAgent:'eisatopon-image-research/1.0'});const p=await c.newPage();
await p.goto(process.argv[2],{waitUntil:"load",timeout:60000});await p.waitForTimeout(6000);
const r=await p.evaluate(()=>{const pb=document.querySelector('.post-body');const cl=pb.cloneNode(true);cl.querySelectorAll('mjx-container,script').forEach(e=>e.remove());const t=cl.innerText;const out=[];const re=/\\\(|\\\[|\$\$/g;let m;while((m=re.exec(t))){out.push(t.slice(Math.max(0,m.index-80),m.index+80))}return out});
console.log(JSON.stringify(r,null,1));await b.close()})();
