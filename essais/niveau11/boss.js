// niveau 11, Le Temple : reprendre la sauvegarde sans recharger la page remet le boss et ses trois questions.
// Capture en 1365×1072, sur dist/index.html.
// Usage : node essais/niveau11/boss.js
const {chromium} = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const OUT = process.env.SORTIE || path.join(__dirname, 'captures');
const PAGE = process.env.PAGE || 'http://127.0.0.1:8765/index.html';

async function ouvre(browser, w, h, mobile) {
  const ctx = await browser.newContext({viewport: {width: w, height: h}, deviceScaleFactor: 1, hasTouch: !!mobile, isMobile: !!mobile});
  const p = await ctx.newPage();
  p.setDefaultTimeout(60000);
  p.on('pageerror', e => console.log('ERR', e.message));
  const H = {'access-control-allow-origin': '*'};
  await p.route('**/phaser.min.js', r => r.fulfill({path: '/tmp/npmph/package/dist/phaser.min.js', headers: H}));
  await p.route('**/three@*/**', r => r.fulfill({path: '/tmp/npm3/package/build/' + r.request().url().split('/').pop(), headers: H, contentType: 'text/javascript'}));
  await p.addInitScript(() => { localStorage.sansintro = 1; localStorage.sanschoix = 1; localStorage.combat = 1; localStorage.chaines = 9; localStorage.definition = 'basse'; });
  await p.goto(PAGE);
  await p.waitForSelector('#jouer:enabled');
  await p.click('#jouer');
  await p.waitForTimeout(1400);
  return {ctx, p};
}

async function prepareBoss(p) {
  await p.evaluate(() => { jeu.registry.set('direct', 1); partie.scene.start('temple'); });
  await p.waitForFunction(() => partie.scene.key === 'temple' && partie.h && !partie.busy);
  await p.waitForFunction(() => partie.tnb && partie.tnb.length);
  await p.evaluate(() => {
    const s = partie;
    for (const o of s.tnb || []) { o.v = 0; o.m = 0; if (o.f) o.f.forEach(f => f.setVisible(false)); if (o.e) o.e.forEach(e => e.setVisible(false)); }
    s.fini_ = 1; s.ouvre && s.ouvre(s.d3); s.h.body.reset(7100, 600);
  });
  await p.waitForFunction(() => partie.bossU && partie.bossU.k > 0.98 && partie.bossU.t && partie.bossU.t.text.length > 8, null, {timeout: 20000});
  await p.waitForTimeout(400);
}

(async () => {
  fs.mkdirSync(OUT, {recursive: true});
  const browser = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  let echec = 0;
  const {ctx, p} = await ouvre(browser, 1365, 1072, false);
  await prepareBoss(p);
  await p.evaluate(() => {
    partie.bossU.fini = 1; partie.bossU.vie = 0; partie.bossU.manche = 3;
    localStorage.manuscrit1 = JSON.stringify({sc: 'temple', r: 5, p: {}, f: [], e: [], n: 100, et: 0});
  });
  await p.click('#pause');
  await p.waitForTimeout(400);
  await p.click('#menup');
  await p.waitForTimeout(800);
  const bouton = await p.evaluate(() => document.getElementById('suite').hidden ? '' : document.getElementById('suite').textContent);
  console.log('BOUTON', bouton);
  if (!/niveau 11/.test(bouton)) { console.log('ECHEC bouton reprise'); echec++; }
  if (await p.isVisible('#suite')) await p.click('#suite');
  else {
    await p.click('#jouer');
    await p.waitForTimeout(400);
    await p.evaluate(() => [...document.querySelectorAll('#carte button')].find(b => /Reprendre/.test(b.textContent))?.click());
  }
  await p.waitForFunction(() => partie.scene.key === 'temple' && partie.h);
  await p.waitForTimeout(500);
  const juste = await p.evaluate(() => ({bossU: !!partie.bossU, fini: partie.bossU && partie.bossU.fini}));
  await p.evaluate(() => {
    const s = partie;
    for (const o of s.tnb || []) { o.v = 0; o.m = 0; if (o.f) o.f.forEach(f => f.setVisible(false)); if (o.e) o.e.forEach(e => e.setVisible(false)); }
    s.fini_ = 1; s.ouvre && s.ouvre(s.d3); s.h.body.reset(7100, 600);
  });
  await p.waitForFunction(() => partie.bossU && partie.bossU.la && !partie.bossU.fini && partie.bossU.vie === 3, null, {timeout: 20000});
  await p.waitForTimeout(2800);
  const apres = await p.evaluate(() => ({
    bossU: !!partie.bossU, fini: partie.bossU && partie.bossU.fini, vie: partie.bossU && partie.bossU.vie,
    manche: partie.bossU && partie.bossU.manche, texte: partie.bossU && partie.bossU.t && partie.bossU.t.text,
  }));
  console.log('REPRISE', JSON.stringify({juste, apres}));
  await p.screenshot({path: path.join(OUT, 'boss-reprise-1365.png')});
  if (juste.bossU && juste.fini) { console.log('ECHEC ancien boss encore là'); echec++; }
  if (!apres.bossU || apres.fini || apres.vie !== 3 || apres.manche !== 0) { console.log('ECHEC reprise'); echec++; }
  await ctx.close();
  await browser.close();
  if (echec) process.exit(1);
  console.log('OK niveau 11');
})().catch(e => { console.error(e); process.exit(1); });
