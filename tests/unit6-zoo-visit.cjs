const {chromium} = require('C:/Users/Admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const evidence = 'docs/game-plans/unit6-zoo-visit/evidence';
fs.mkdirSync(evidence,{recursive:true});
const origin = 'http://127.0.0.1:8777/';
const route = origin+'index.html?dev=zoo2#/unit/6/lesson/2?mode=practice';
(async()=>{
 const browser = await chromium.launch({channel:'msedge',headless:true});
 const page = await browser.newPage({viewport:{width:1366,height:1000}});
 const errors = [];
 const missing = [];
 page.on('pageerror',error=>errors.push(error.message));
 page.on('response',r=>{if(r.status()>=400)missing.push(r.url());});
 const act = name => page.locator(`.zoo-visit [data-action=${name}]`);
 async function open(id){await page.goto(route+'&activity='+id);await page.locator('.zoo-visit').waitFor({timeout:10000});}
 try {
  await page.goto(route); await page.getByText('Picture Talk',{exact:true}).waitFor();
  await open('picture-talk');
  for (const animal of ['tiger','bear','bird','hippo','crocodile']) {
   await page.locator(`[data-area=${animal}]`).click();await act('model').click();
   assert.match(await page.locator('.zoo-model').innerText(),animal==='tiger'?/It’s a tiger/:/They’re/);
  }
  await open('toms-zoo-day');await act('next').click();await act('missing').click();
  await page.locator('[data-restore=tiger][data-count="2"]').click();assert.equal(await page.locator('.zoo-missing').count(),1);
  await page.locator('[data-restore=tiger][data-count="1"]').click();assert.equal(await page.locator('.zoo-missing').count(),0);
  for(let i=0;i<5;i++)await act('next').click();assert.match(await page.locator('.zoo-model').innerText(),/Tom is happy/);
  await open('build-a-zoo');
  await act('start-mission').click();
  await page.locator('[data-quantity="2"]').click();await page.locator('[data-area=tiger]').click();assert.match(await page.locator('.zoo-status').innerText(),/Count/);
  for (const [animal,n] of [['tiger',1],['bear',2],['bird',3],['hippo',2],['crocodile',2]]) {
   if (animal==='tiger') await act('ticket').click();
   assert.equal(await page.locator('dialog[open] .zoo-board-group img').count(),n);
   await act('start-mission').click();
   await page.locator(`[data-quantity="${n}"]`).click();await page.locator(`[data-area=${animal}]`).click();
   assert(await act('model').isVisible());await act('next').click();
  }
  assert.equal(await page.locator('.zoo-occupants img').count(),10);
  await open('one-many-buzz');
  assert.equal(await page.locator('.zoo-animal-group').count(),0);
  await act('reveal-animal').click();
  await page.locator('.zoo-gate-puff').waitFor();
  assert.equal(await page.locator('.zoo-animal-group img').count(),1);
  await act('frame-many').click();assert.match(await page.locator('.zoo-status').innerText(),/Count again/);assert.equal(await act('model').count(),0);
  await act('frame-one').click();await act('model').click();
  assert.match(await page.locator('.zoo-model').innerText(),/It’s a tiger/);
  assert(await act('next').isDisabled());
  await page.locator('.zoo-compare-voices summary').click();
  await act('compare-many').click();
  await page.locator('.zoo-pair .zoo-lit').first().waitFor();
  await page.locator('.zoo-teacher summary').click();
  await act('switch-coach').click();
  await act('next').click();await act('reveal-animal').click();await act('frame-many').click();
  const played=page.waitForResponse(r=>r.url().includes('/audio/many/tiger.mp3')&&r.ok());await act('model').click();await played;
  assert.match(await page.locator('.zoo-model').innerText(),/They’re tigers/);
  await page.locator('.zoo-lit').first().waitFor({timeout:5000});
  const buzz=page.waitForResponse(r=>r.url().includes('/audio/phonics/z.mp3')&&r.ok());await act('phoneme').click();await buzz;
  await page.locator('.zoo-bee-motion').waitFor();
  await page.screenshot({path:evidence+'/buzz-desktop.png',fullPage:true});
  const habitats = [['bear',2],['bird',3],['hippo',2],['crocodile',2]];
  for (const [animal, many] of habitats) for (const n of [1,many]) {
    await act('next').click(); await act('reveal-animal').click();
    const pick = n===1?'frame-one':'frame-many';
    await act(pick).waitFor();
    assert.equal(await page.locator('.zoo-animal-group img').count(),n);
    await act(pick).click(); await act('model').click();
    assert.match(await page.locator('.zoo-model').innerText(),new RegExp(animal));
  }
  await act('next').click(); assert(await page.getByText('All five habitats explored!').isVisible());
  for(const width of [320,390,768,1024,1366]){
   await page.setViewportSize({width,height:900});
   for (const id of ['picture-talk','toms-zoo-day','build-a-zoo','one-many-buzz']){
    await open(id);assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${id} at ${width}`);
    const broken=await page.locator('.zoo-visit img').evaluateAll(async imgs=>Promise.all(imgs.map(im=>im.decode().then(()=>null,()=>im.src))));assert.deepEqual(broken.filter(Boolean),[]);
   }
  }
  await page.emulateMedia({reducedMotion:'reduce'});await open('picture-talk');await page.locator('[data-area=bear]').focus();await page.keyboard.press('Enter');assert(await act('model').isVisible());
  assert.deepEqual(errors,[]);assert.deepEqual(missing,[]);
  console.log('PASS: four routes, five widths, 10 zoo animals, missing picture retry, one/many choice, real audio and word light, reduced motion keyboard');
 } finally {console.log({errors,missing});await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
