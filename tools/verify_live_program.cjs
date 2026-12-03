/* Verify the production deployment from a network with access to the custom domain.
 * Requires playwright and an installed Chromium. TEST_BASE supports local dry runs.
 * Does not submit the registration form or send messages. */
'use strict';
const { chromium } = require('playwright-core');
const { execFileSync } = require('child_process');
const assert = require('assert');
const BASE = (process.env.TEST_BASE || 'https://digitalracebrochure.ceyteq.online').replace(/\/$/, '');
const SITE = 'https://digitalracebrochure.ceyteq.online';
const py = `import json,sys
sys.path.insert(0,'tools')
import program_content as c
print(json.dumps([{'category':cat,'number':x['number'],'slug':x['slug'],'title':x['title_en'],'hero':x['hero']} for cat,items in [('stages',c.STAGES),('benefits',c.BENEFITS)] for x in items]))`;
const items = JSON.parse(execFileSync('python3', ['-c', py], {encoding:'utf8'}));
const failures = [];
function check(value, message) { if (!value) throw new Error(message); }
(async () => {
  const options = {headless:true};
  if (process.env.CHROMIUM_PATH) { options.executablePath = process.env.CHROMIUM_PATH; options.args = ['--no-sandbox', '--disable-dev-shm-usage']; }
  const browser = await chromium.launch(options);
  const context = await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
  const page = await context.newPage();
  page.setDefaultTimeout(15000);
  page.on('pageerror', e => failures.push('Browser error: ' + e.message));
  let home;
  try {
    home = await page.goto(BASE+'/', {waitUntil:'load',timeout:30000});
    check(home && home.status() === 200, 'Homepage did not return 200');
    check(await page.locator('.program-read-more').count() === 20, 'Homepage does not contain all 20 detail links (deployment may be stale)');
    const links = await page.locator('.program-read-more').evaluateAll(as => as.map(a => a.pathname));
    check(items.every(i => links.includes(`/program/${i.category}/${i.slug}/`)), 'Homepage card links do not match inventory');
    check(await page.locator('#regForm').count() === 1, 'Registration form missing');
    check((await page.locator('#pricing').innerText()).includes('USD 50'), 'USD 50 price missing');
  } catch(e) { failures.push('Homepage: '+e.message); }
  for (const item of items) {
    const path = `/program/${item.category}/${item.slug}/`;
    const canonical = SITE + path;
    try {
      const res = await page.goto(BASE+path, {waitUntil:'load',timeout:30000});
      check(res && res.status()===200, 'Article HTTP status not 200');
      check(new URL(page.url()).pathname===path, 'Unexpected redirect');
      check((await page.locator('h1').innerText()).trim()===item.title, 'Title does not match this release');
      check(await page.locator('link[rel="canonical"]').getAttribute('href')===canonical, 'Canonical URL mismatch');
      check(await page.locator('meta[property="og:url"]').getAttribute('content')===canonical, 'OG URL mismatch');
      const image = `/assets/img/program/og/${item.hero}`;
      check(await page.locator('meta[property="og:image"]').getAttribute('content')===SITE+image, 'OG image URL mismatch');
      for (const [kind, expected] of [['hero',[1376,768]],['og',[1200,630]],['social',[1200,630]]]) {
        const asset=`/assets/img/program/${kind}/${item.hero}`;
        const r=await context.request.get(BASE+asset,{timeout:30000});
        check(r.status()===200 && (r.headers()['content-type']||'').startsWith('image/jpeg'), `${kind} image response invalid`);
        const dims=await page.evaluate(async asset => {
          const response=await fetch(asset); const img=await createImageBitmap(await response.blob());
          const size=[img.width,img.height]; img.close(); return size;
        },asset);
        check(dims[0]===expected[0] && dims[1]===expected[1], `${kind} image dimensions invalid`);
      }
      const layout=await page.evaluate(()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,broken:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length}));
      check(layout.scroll<=layout.width+1 && layout.broken===0, 'Mobile overflow or broken displayed image');
      check(await page.locator('body').innerText().then(t=>t.includes('Results are not guaranteed.')), 'Illustrative disclaimer missing');
      const pager=await page.locator('.pager a').evaluateAll(as=>as.map(a=>a.pathname));
      for (const href of pager) check(items.some(i=>`/program/${i.category}/${i.slug}/`===href), 'Pager points outside inventory');
      check((await page.locator('#shareFacebook').getAttribute('href')).includes(encodeURIComponent(canonical)), 'Facebook sharing link mismatch');
      const reload=await page.reload({waitUntil:'load',timeout:30000});
      check(reload && reload.status()===200 && new URL(page.url()).pathname===path, 'Refresh failed');
      console.log(`PASS | ${item.category} ${item.number} | ${canonical} | featured + OG + social | mobile 390px + navigation`);
    } catch(e) { failures.push(`${item.category} ${item.number} ${canonical}: ${e.message}`); console.log(`FAIL | ${item.category} ${item.number} | ${canonical} | ${e.message}`); }
  }
  await browser.close();
  console.log(`\n${items.length-failures.filter(x=>/^(stages|benefits) /.test(x)).length}/${items.length} article checks passed; ${failures.length} total errors.`);
  if(failures.length) { console.log(failures.join('\n')); process.exitCode=1; }
})().catch(e=>{console.error(e);process.exitCode=1});
