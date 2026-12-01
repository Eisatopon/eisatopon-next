const { chromium, devices } = require('playwright');
const new_=require('./b1/new.json');
const urls=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:1});const p=await c.newPage();
for(const [i,u] of urls.entries()){const errs=[];p.removeAllListeners('pageerror');p.on('pageerror',e=>errs.push(e.message));
 await p.goto(u+'?m=1&x='+Date.now(),{waitUntil:'networkidle',timeout:60000});const g=await p.$('text=GOT IT');if(g)await g.click().catch(()=>{});await p.waitForTimeout(2500);
 const el=await p.$('.eis-v2'); if(!el){console.log('NO BLOCK',u);continue}
 const raw=await p.evaluate(()=>{const s=document.querySelector('.eis-v2').innerText;return (s.match(/\$\$|\\\(|\$[^$\s]/g)||[]).length});
 const imgs=await p.evaluate(()=>[...document.querySelectorAll('.eis-v2 img')].map(i=>i.naturalWidth+'/'+i.clientWidth));
 let chk='';
 if(await p.$('.eis-chk')){const a=await p.$eval('.eis-chk',e=>decodeURIComponent(escape(atob(e.getAttribute('data-a')))).split('|')[0]);
  await p.fill('.eis-chk input','123456789');await p.click('.eis-chk button');const r1=await p.textContent('.eis-res');
  await p.fill('.eis-chk input',a);await p.click('.eis-chk button');chk=` wrong:${r1.slice(0,2)} right(${a}):${(await p.textContent('.eis-res')).slice(0,2)}`;}
 await el.screenshot({path:`shots/${i}.png`});
 console.log(i,u.split('/').slice(-1)[0],'rawTeX:',raw,'imgs',imgs.join(','),chk,'err',errs.length);}
await b.close()})();
