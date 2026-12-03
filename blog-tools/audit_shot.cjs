const { chromium, devices } = require('playwright');
const fs=require('fs');
const urls=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:1});const p=await c.newPage();
for(const u of urls){const errs=[];p.removeAllListeners('pageerror');p.on('pageerror',e=>errs.push(e.message));
 try{
 await p.goto(u+'?m=1&x='+Date.now(),{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(1500);
 const el=await p.$('.eis-v2'); if(!el){fs.appendFileSync(out,JSON.stringify({u,noblock:1})+'\n');continue}
 const raw=await p.evaluate(()=>{const s=document.querySelector('.eis-v2').innerText;return (s.match(/\$\$|\\\(|\$[^$\s]/g)||[]).length});
 const bad=await p.evaluate(()=>[...document.querySelectorAll('.eis-v2 img')].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src.slice(0,80)));
 let chk=null;
 if(await p.$('.eis-chk')){const a=await p.$eval('.eis-chk',e=>decodeURIComponent(escape(atob(e.getAttribute('data-a')))).split('|')[0]);
  await p.fill('.eis-chk input','123456789');await p.click('.eis-chk button');const r1=(await p.textContent('.eis-res')).slice(0,2);
  await p.fill('.eis-chk input',a);await p.click('.eis-chk button');const r2=(await p.textContent('.eis-res')).slice(0,2);chk={a,r1,r2};}
 fs.appendFileSync(out,JSON.stringify({u,raw,bad,chk,errs:errs.map(e=>e.slice(0,100))})+'\n');
 }catch(e){fs.appendFileSync(out,JSON.stringify({u,fail:String(e).slice(0,120)})+'\n');}
}
await b.close()})();
