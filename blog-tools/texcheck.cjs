// usage: node texcheck.cjs urls.json outdir
const { chromium, devices } = require('playwright');
const fs=require('fs');const urls=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13']});const p=await c.newPage();
let i=0;for(const u of urls){i++;
 try{await p.goto(u+'?m=1&x='+Date.now(),{waitUntil:'networkidle',timeout:60000});}catch(e){}
 await p.waitForTimeout(3500);
 const el=await p.$(process.env.SEL||'.eis-v2'); if(!el){console.log(i,'NO BLOCK',u);continue}
 const txt=await el.evaluate(e=>{const c=e.cloneNode(true);c.querySelectorAll('script,style,mjx-container,.MathJax,mjx-assistive-mml').forEach(x=>x.remove());return c.textContent});
 const raw=(txt.match(/\$[^$\n]{0,40}|\\(frac|cdot|lt|gt|le|ge|sqrt|times|dots)\b/g)||[]);
 const broken=await el.evaluate(e=>[...e.querySelectorAll('img')].filter(im=>!im.complete||im.naturalWidth===0).length);
 try{await el.screenshot({path:`${out}/${String(i).padStart(2,'0')}.png`,timeout:10000});}catch(e){}
 console.log(i,raw.length?'RAW TEX: '+raw.slice(0,3).join(' | '):'ok','imgs-broken',broken,u);}
await b.close()})();
