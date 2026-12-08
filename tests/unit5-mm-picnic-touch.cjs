const {chromium}=require('C:/Users/Admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const assert=require('node:assert/strict'),fs=require('node:fs');
(async()=>{
 const b=await chromium.launch({channel:'msedge',headless:true}),ctx=await b.newContext({viewport:{width:390,height:1000},isMobile:true,hasTouch:true}),p=await ctx.newPage(),errors=[];
 const origin=process.env.MM_ORIGIN||'http://127.0.0.1:8765/';p.on('pageerror',e=>errors.push(e.stack));
 const wait=phase=>p.waitForFunction(phase=>Unit5Mm.current().phase===phase,phase,{timeout:40000});
 try{
  await p.goto(origin+'index.html?dev=picnic-touch-final#/unit/5/lesson/3?mode=practice&activity=picnic-helpers');await p.waitForSelector('[data-mm=begin]',{timeout:45000});await p.tap('[data-mm=begin]');await wait('answer');
  const t=await p.evaluate(()=>({...Unit5Mm.current().target}));await p.tap('[data-mm=answer-'+(t.word===t.candidate?'yes':'no')+']');await wait('delivery');await p.tap('[data-mm=deliver-'+t.word+']');await wait('ready-send');
  // Tap the actual Phaser cart, rather than its alternative HTML button.
  await p.locator('.mm-world').scrollIntoViewIfNeeded();const box=await p.locator('.mm-canvas canvas').boundingBox(),cart=await p.evaluate(()=>{const s=Unit5Mm.current().scene,g=Unit5Mm.current();return{x:g.deliveryCart.x/s.w,y:g.deliveryCart.y/s.h};});
  await p.touchscreen.tap(box.x+box.width*cart.x,box.y+box.height*cart.y);await wait('resolved');assert.equal(await p.evaluate(()=>Unit5Mm.current().results.length),1);assert.deepEqual(errors,[]);
  fs.writeFileSync('docs/game-plans/unit5-mm/picnic-touch-public.json',JSON.stringify({status:'PASS',origin,width:390,input:'real touchscreen tap on registered Phaser cart',originalAnswer:t.word===t.candidate?'yes':'no',delivered:t.word,errors},null,2));console.log('PASS mobile touch: actual canvas cart sends one delivery');
 }finally{await ctx.close();await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
