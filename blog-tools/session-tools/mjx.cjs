const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({userAgent:'eisatopon-image-research/1.0'});
for(const u of process.argv.slice(2)){const p=await c.newPage();try{await p.goto(u,{waitUntil:"load",timeout:60000});}catch(e){console.log(u,"NAVERR");await p.close();continue}await p.waitForTimeout(5000);
const r=await p.evaluate(()=>{const pb=document.querySelector('.post-body');const cl=pb.cloneNode(true);cl.querySelectorAll('mjx-container,script').forEach(e=>e.remove());const raw=(cl.innerText.match(/\\\(|\\\[|\$\$/g)||[]).length;return {mjx:pb.querySelectorAll('mjx-container').length,raw,art:!!pb.querySelector('article')}});
console.log(u,JSON.stringify(r));await p.close()}await b.close()})();
