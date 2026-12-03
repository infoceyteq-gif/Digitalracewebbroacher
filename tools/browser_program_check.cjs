/* Run with Playwright and Chromium installed, and a local server on :8000. */
const { chromium: pw } = require('playwright-core');
const chromium = require('@sparticuz/chromium').default;
const fs = require('fs');
const assert = require('assert');
const BASE = process.env.TEST_BASE || 'http://127.0.0.1:8000';
const ROOT = new URL('../', `file://${__filename}`).pathname;
const urls = fs.readdirSync(ROOT+'program/stages').sort().map(s=>`/program/stages/${s}/`)
 .concat(fs.readdirSync(ROOT+'program/benefits').sort().map(s=>`/program/benefits/${s}/`));
(async()=>{
 const browser=await pw.launch({executablePath:await chromium.executablePath(),args:chromium.args,headless:true});
 const errors=[]; let visited=0;
 try {
  for (const width of [320,390,768,1440]) {
   const ctx=await browser.newContext({viewport:{width,height:900},isMobile:width<768,hasTouch:width<768});
   const page=await ctx.newPage();
   page.on('pageerror',e=>errors.push(`${width} JS ${e.message}`));
   page.on('console',m=>{if(m.type()==='error')errors.push(`${width} console ${m.text()}`)});
   page.on('response',r=>{if(r.url().startsWith(BASE)&&r.status()>=400)errors.push(`${width} HTTP ${r.status()} ${r.url()}`)});
   await page.goto(BASE+'/',{waitUntil:'networkidle'});
   assert.equal(await page.locator('.program-read-more').count(),20);
   assert(await page.locator('#regForm').count());
   assert((await page.locator('#pricing').innerText()).includes('USD 50'));
   for(const [i,path] of urls.entries()){
    let links=page.locator('.program-read-more');
    if(width===390){
      await links.nth(i).click(); assert.equal(new URL(page.url()).pathname,path,`homepage link ${i}`);
    } else await page.goto(BASE+path);
    await page.reload({waitUntil:'load'}); visited++;
    assert.equal(new URL(page.url()).pathname,path);
    for(const language of ['en','si']){
     await page.locator(`[data-lang-btn="${language}"]`).first().click();
     assert.equal(await page.locator('html').getAttribute('lang'),language);
     assert((await page.locator('h1').innerText()).length>0);
    }
    const info=await page.evaluate(()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,broken:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src), canonical:document.querySelector('link[rel="canonical"]').href, og:document.querySelector('meta[property="og:image"]').content, fb:document.querySelector('#shareFacebook').href, wa:document.querySelector('[data-wa="consult"]').href, pagers:[...document.querySelectorAll('.pager a')].map(x=>x.href)}));
    assert(info.scroll<=info.width+1,`${path} overflow ${info.scroll}/${info.width}`);
    assert.deepEqual(info.broken,[],`${path} broken image`);
    assert.equal(info.canonical,'https://digitalracebrochure.ceyteq.online'+path);
    assert(info.og.startsWith('https://digitalracebrochure.ceyteq.online/assets/img/program/og/'));
    assert(info.fb.includes(encodeURIComponent(info.canonical)));
    assert(info.wa.startsWith('https://wa.me/94788607143?'));
    const og=await page.request.get(BASE+new URL(info.og).pathname); assert.equal(og.status(),200);
    for(const href of info.pagers){let r=await page.request.get(BASE+new URL(href).pathname); assert.equal(r.status(),200)}
    if(width===390){
      await page.reload();assert.equal(await page.locator('html').getAttribute('lang'),'si');
      await page.goto(BASE+'/');
    }
   }
   if(width===390){
    await page.goto(BASE+'/');
    await page.locator('[data-lang-btn="en"]').first().click();
    await page.locator('#submitBtn').click();
    assert((await page.locator('#formAlert').getAttribute('class')).includes('is-on'),'empty form validation');
    await page.fill('#fullName','Preview Test'); await page.fill('#phone','0771234567');
    await page.fill('#whatsapp','0771234567'); await page.fill('#email','preview@example.com');
    await page.fill('#businessName','Preview Business');
    await page.selectOption('#category',{index:1}); await page.fill('#location','Colombo');
    await page.locator('input[name="interest"][value="info"]').check(); await page.locator('#consent').check();
    await page.evaluate(()=>{window.open=(url)=>{window.__opened=url;return {}}});
    await page.locator('#submitBtn').click();
    const target=await page.evaluate(()=>window.__opened); assert(target && target.startsWith('https://wa.me/94788607143?'));
    assert((await page.locator('#waPreview').getAttribute('class')).includes('is-on'));
    console.log('Registration validation and WhatsApp handoff: PASS');
    await page.goto(BASE+urls[0]); await page.locator('#burger').click();
    assert.equal(await page.locator('#burger').getAttribute('aria-expanded'),'true');
    await page.keyboard.press('Escape'); assert.equal(await page.locator('#burger').getAttribute('aria-expanded'),'false');
    await page.screenshot({path:ROOT+'.cache/test/final-mobile.png'});
   }
   await ctx.close(); console.log(`Viewport ${width}: 20 routes, refresh, EN/SI, imagery, sharing, navigation PASS`);
  }
  assert.deepEqual(errors,[]); console.log(`PASS: ${visited} page visits, ${urls.length} homepage cards, no console or local HTTP errors.`);
 } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
