const {chromium}=require('playwright');const U=require('./btn_urls.json');const fs=require('fs');
(async()=>{const b=await chromium.launch();const res=[];let i=0;
async function work(){const ctx=await b.newContext({viewport:{width:1100,height:900},userAgent:'eisatopon-image-research/1.0'});
 await ctx.route(/drive\.google|youtube|googlesyndication|doubleclick|facebook/,r=>r.abort());
 while(i<U.length){const u=U[i++];const p=await ctx.newPage();
  try{await p.goto(u,{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(1500);
   const r=await p.evaluate(()=>{const pb=document.querySelector('.post-body');if(!pb)return 'NOPB';const out=[];
    const btns=[...pb.querySelectorAll('a')].filter(a=>a.textContent.includes('Άνοιγμα του αρχείου σε νέα καρτέλα'));
    for(const a of btns){const bot=a.getBoundingClientRect().bottom;
     const w=document.createTreeWalker(pb,NodeFilter.SHOW_ALL);w.currentNode=a;let n,next=null;
     // skip descendants of a
     while((n=w.nextNode())){if(a.contains(n))continue;
      if(n.nodeType===3){if(n.textContent.replace(/[\s ]/g,'').length){const rg=document.createRange();rg.selectNodeContents(n);const rc=rg.getBoundingClientRect();if(rc.height>0){next=rc.top;break}}}
      else if(n.nodeType===1&&['IMG','IFRAME','MJX-CONTAINER','svg'].includes(n.tagName)){const rc=n.getBoundingClientRect();if(rc.height>0){next=rc.top;break}}}
     out.push(next===null?null:Math.round(next-bot))}
    return out});
   res.push([u,r])}catch(e){res.push([u,'ERR '+e.message.slice(0,50)])}await p.close()}await ctx.close()}
await Promise.all([work(),work(),work(),work(),work(),work()]);fs.writeFileSync('btngap_res.json',JSON.stringify(res));await b.close();console.log('done',res.length)})();
