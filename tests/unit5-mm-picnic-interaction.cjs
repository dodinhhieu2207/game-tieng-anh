/* Regression for the live sad/smiling mismatch and answer→choice→send gate.
   Native audio, real Phaser poses and DOM input; no scoring/media mocks. */
const {chromium}=require('C:/Users/Admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const assert=require('node:assert/strict'),fs=require('node:fs');
const out='docs/game-plans/unit5-mm/picnic-interaction-20261208'+(process.env.MM_PUBLIC?'-public':''),origin=process.env.MM_ORIGIN||'http://127.0.0.1:8765/';
fs.mkdirSync(out,{recursive:true});
(async()=>{
 const b=await chromium.launch({channel:'msedge',headless:true});
 const ctx=await b.newContext({viewport:{width:1366,height:1000},recordVideo:{dir:out+'/video',size:{width:1000,height:730}}}),p=await ctx.newPage();
 const report={origin,status:'RUNNING',rounds:[],widths:[],checks:[]},errors=[],missing=[];
 p.on('pageerror',e=>errors.push(e.stack));p.on('response',r=>{if(r.status()>=400)missing.push(r.url());});
 const wait=x=>p.waitForFunction(x=>Unit5Mm.current().phase===x,x,{timeout:40000});
 const click=a=>p.locator(`[data-mm="${a}"]`).click();
 let visit=0;const open=async()=>{await p.goto(origin+'index.html?dev=picnic-interaction3-'+(++visit)+'#/unit/5/lesson/3?mode=practice&activity=picnic-helpers');await p.waitForSelector('[data-mm=begin]',{timeout:45000});await click('begin');await wait('answer');};
 const shot=async n=>{await p.locator('.u5mm').scrollIntoViewIfNeeded();await p.screenshot({path:out+'/'+n+'.png',fullPage:true});};
 try{
  await open();
  for(let i=0;i<6;i++){
   await wait('answer');const t=await p.evaluate(()=>({...Unit5Mm.current().target})),yes=t.word===t.candidate;
   if(t.role!=='man')assert.equal(await p.evaluate(()=>Unit5Mm.current().person.frame.name),'f5','sad caption must use registered sad pose, not smiling f0');
   if(i===0){await click('answer-'+(yes?'no':'yes'));await wait('answer');assert.equal(await p.locator('.is-retry .mm-choice-note').textContent(),'Try again');assert.equal(await p.evaluate(()=>Unit5Mm.current().results.length),0);await shot('wrong-answer');}
   await shot('question-'+t.role);
   await click('answer-'+(yes?'yes':'no'));await wait('delivery');
   assert.equal(await p.evaluate(()=>Unit5Mm.current().results.length),i,'answer alone never completes a delivery');
   assert.equal(await p.locator('[data-mm^=deliver-]').count(),2,'both Yes and No unlock concrete object choice');
   if(i===0){const wrong=await p.locator('[data-mm^=deliver-]').evaluateAll((els,word)=>els.map(e=>e.dataset.mm).find(a=>a!=='deliver-'+word),t.word);await click(wrong);await wait('delivery');assert.equal(await p.locator('.is-retry .mm-choice-note').textContent(),'Try again');assert.equal(await p.evaluate(()=>!!Unit5Mm.current().deliveryCart),false);}
   await click('deliver-'+t.word);await wait('ready-send');
   if(i===0){await click('change-delivery');await wait('delivery');await click('deliver-'+t.word);await wait('ready-send');}
   await p.waitForTimeout(1200);assert.equal(await p.evaluate(()=>Unit5Mm.current().phase),'ready-send','the learner must send; no automatic cart departure');
   assert.equal(await p.evaluate(()=>Unit5Mm.current().results.length),i);
   await shot('ready-'+t.role);await click('send');await wait('resolved');
   const result=await p.evaluate(()=>{const g=Unit5Mm.current();return{result:g.results.at(-1),pose:g.person.texture.key,frame:g.person.frame.name,keptItem:!!g.deliveryItem?.active,itemDepth:g.deliveryItem?.depth,speech:g.speechTarget};});
   assert.equal(result.result.answer,yes?'yes':'no');
   assert.deepEqual(result.speech,{questionToy:t.word,displayedToy:t.word,questionType:'mm-yes-no'});
   assert.equal(await p.locator('.mm-collection img').count(),i+1);
   if(t.role!=='man'){assert.equal(result.pose,t.role+'-happy');assert(result.keptItem);assert.equal(result.itemDepth,3);}
   await shot('delivered-'+t.role);report.rounds.push({role:t.role,candidate:t.candidate,answer:result.result.answer,delivered:t.word,pose:result.pose});
   await click('next');console.log('Native round',i+1,t.role,yes?'yes':'no');
  }
  await wait('complete');assert.equal(report.rounds.filter(r=>r.answer==='no').length,3);assert.equal(new Set(report.rounds.map(r=>r.role)).size,3);
  report.checks.push('six native deliveries; both polarities require object selection and learner send; real word audio, sad-to-happy pose, visible collection and original speech truth');
  // Real five-width layout and keyboard Send. Reduced motion keeps the same gates.
  await p.emulateMedia({reducedMotion:'reduce'});
  for(const width of [320,390,768,1024,1366]){
   await p.setViewportSize({width,height:1000});await open();
   const yes=await p.evaluate(()=>Unit5Mm.current().actual()===Unit5Mm.current().target.word);await click('answer-'+(yes?'yes':'no'));await wait('delivery');
   const word=await p.evaluate(()=>Unit5Mm.current().target.word);await click('deliver-'+word);await wait('ready-send');
   const layout=await p.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth+1,badTargets:[...document.querySelectorAll('.u5mm button')].filter(b=>b.offsetParent&&!b.disabled&&b.getBoundingClientRect().height<48).length}));assert(!layout.overflow);assert.equal(layout.badTargets,0);
   await shot('width-'+width);await p.locator('[data-mm=send]').focus();await p.keyboard.press('Enter');await wait('resolved');report.widths.push({width,...layout,keyboardSend:true});
  }
  // A word file error must not create a cart or score. A real retry recovers.
  await open();const t=await p.evaluate(()=>({...Unit5Mm.current().target}));await click('answer-'+(t.word===t.candidate?'yes':'no'));await wait('delivery');
  const blocked='**/lesson3/audio/words/'+t.word+'.mp3';await p.route(blocked,r=>r.abort());await click('deliver-'+t.word);await wait('delivery');assert.equal(await p.locator('[data-mm=send]').count(),0);assert.equal(await p.evaluate(()=>Unit5Mm.current().results.length),0);await p.unroute(blocked);await click('deliver-'+t.word);await wait('ready-send');
  await p.evaluate(()=>Unit5Mm.current().suspend('Interruption test.'));await wait('paused');assert.equal(await p.evaluate(()=>Unit5Mm.current().results.length),0);assert.equal(await p.evaluate(()=>!!Unit5Mm.current().audio),false);await click('continue');await wait('answer');
  report.checks.push('word audio failure cannot send/score; retry recovers; interruption clears unsent cart without awarding a result');
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);report.status='PASS';
 }catch(e){report.status='FAIL';report.error=e.stack;await shot('failure');throw e;}
 finally{report.errors=errors;report.missing=missing;fs.writeFileSync(out+'/result.json',JSON.stringify(report,null,2));await ctx.close();await b.close();console.log(report.status,report.error||report.checks);}
})().catch(e=>{console.error(e);process.exitCode=1;});
