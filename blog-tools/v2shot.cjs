const { chromium, devices } = require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13']});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
for(const [u,f,ans] of [['https://www.eisatopon.gr/2023/03/blog-post_313.html?m=1&x='+Date.now(),'v2a.png','29 εκ.'],['https://www.eisatopon.gr/2024/08/blog-post_216.html?m=1&x='+Date.now(),'v2b.png',null]]){
 await p.goto(u,{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(3000);
 const el=await p.$('.eis-v2'); if(!el){console.log('no block',u);continue}
 if(ans){await p.fill('.eis-chk input','30');await p.click('.eis-chk button');console.log('30 ->',await p.textContent('.eis-res'));await p.fill('.eis-chk input',ans);await p.click('.eis-chk button');console.log(ans,'->',await p.textContent('.eis-res'));}
 await el.screenshot({path:f});}
console.log('errors',errs.slice(0,3));await b.close()})();
