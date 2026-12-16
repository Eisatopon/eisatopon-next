// χρήση: node gapcheck.cjs urls.json out.json
const {chromium,devices}=require('playwright');const fs=require('fs');
(async()=>{const U=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const ctxs={desk:await b.newContext({viewport:{width:1100,height:900}}),mob:await b.newContext({...devices['iPhone 13']})};const R=[];
for(const u of U){const row={u};for(const [k,c] of Object.entries(ctxs)){const p=await c.newPage();
 try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(2500);
 row[k]=await p.evaluate(()=>{const pb=document.querySelector('.post-body');if(!pb)return null;const top=pb.getBoundingClientRect().top;
  let first=1e9;const w=document.createTreeWalker(pb,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT);let n;
  while(n=w.nextNode()){if(n.nodeType===3){if(n.textContent.replace(/\s| /g,'').length&&n.parentElement.offsetParent!==null){const r=document.createRange();r.selectNodeContents(n);const rr=r.getBoundingClientRect();if(rr.height>0){first=Math.min(first,rr.top);break}}}
   else if(['IMG','IFRAME','SVG','MJX-CONTAINER'].includes(n.tagName)){const rr=n.getBoundingClientRect();if(rr.height>4&&getComputedStyle(n).display!=='none'){first=Math.min(first,rr.top);break}}}
  let narrow=0;pb.querySelectorAll('div,li,p,span').forEach(e=>{const r=e.getBoundingClientRect();if(r.width>0&&r.width<120&&r.height>150&&e.textContent.trim().length>40)narrow++});
  return {gap:Math.round(first-top),narrow}});}catch(e){row[k]='ERR'}await p.close();}
 R.push(row);console.log(JSON.stringify(row));}
fs.writeFileSync(process.argv[3],JSON.stringify(R,null,0));await b.close();})();
