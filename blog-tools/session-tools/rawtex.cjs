const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const U=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const c=await b.newContext({viewport:{width:1100,height:900}});
for(const u of U){const p=await c.newPage();try{await p.goto(u,{waitUntil:'load',timeout:60000});await p.waitForTimeout(3500);
const r=await p.evaluate(()=>{const a=document.querySelector('.post-body article');if(!a)return 'NOART';const cl=a.cloneNode(true);cl.querySelectorAll('mjx-container,script,.katex').forEach(e=>e.remove());const t=cl.innerText;const m=t.match(/\$[^$]{1,40}\$?|\\(frac|int|lim|sqrt|left|dfrac)/g);return m?m.slice(0,3).join(' | '):'';});
if(r)console.log(u,'=>',r)}catch(e){console.log(u,'ERR')}await p.close()}await b.close();console.log('END')})();
