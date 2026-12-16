const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({...devices['iPhone 12'],deviceScaleFactor:1});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:90000});await p.waitForTimeout(3000);
const el=await p.$('.post-body');await el.screenshot({path:process.argv[3]});await b.close();})();
