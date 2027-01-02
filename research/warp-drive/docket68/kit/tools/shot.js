const {chromium}=require('playwright');
(async()=>{const [f,out,w,th,...ids]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+w>600?1400:1500}});
await p.addInitScript(t=>{try{localStorage.setItem('warpmap-theme',t)}catch(e){}},th);await p.goto('file://'+f);
for(const id of ids){await p.evaluate(a=>{if(a=='top'){window.scrollTo(0,0);return}let e=document.getElementById(a);if(!e)return;for(let q=e;q;q=q.parentElement)if(q.tagName==='DETAILS')q.open=true;e.scrollIntoView()},id);await p.waitForTimeout(120);await p.screenshot({path:out+'/'+id+'-'+w+'-'+th+'.png'});}
console.log(w,th,'page',await p.evaluate(()=>document.documentElement.scrollWidth+'/'+document.documentElement.clientWidth+' h '+document.documentElement.scrollHeight));await b.close()})()
