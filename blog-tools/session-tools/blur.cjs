// node blur.cjs urls.json out.json : εικόνες που εμφανίζονται μεγαλύτερες από το φυσικό τους μέγεθος ή όχι s1600
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const U=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const c=await b.newContext({viewport:{width:1100,height:900}});const R=[];
for(const u of U){const p=await c.newPage();try{await p.goto(u,{waitUntil:'load',timeout:60000});await p.waitForTimeout(1500);
const r=await p.evaluate(()=>[...document.querySelectorAll('.post-body article img')].map(i=>({src:i.currentSrc.slice(-50),full:i.currentSrc,nw:i.naturalWidth,w:Math.round(i.getBoundingClientRect().width)})).filter(x=>x.w>0&&(x.nw<x.w*0.98||!/s1600|data:/.test(x.full))));
if(r.length){R.push({u,r});console.log(u,JSON.stringify(r.map(x=>[x.nw,x.w,x.src])))}}catch(e){console.log(u,'ERR')}await p.close()}
fs.writeFileSync(process.argv[3],JSON.stringify(R));await b.close()})();
