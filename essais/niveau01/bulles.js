// niveau 1, Jérusalem : la bulle d'un camarade ne recouvre ni le panneau du verset ni un parchemin.
// Elle reste aussi sous le bandeau du haut. Captures en 1365×1072, 400×800 et 844×390 paysage, sur dist/index.html.
// Usage : node essais/niveau01/bulles.js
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

function mesure() {
  const s = partie, c = s.cameras.main, canvas = s.game.canvas.getBoundingClientRect(), v = c.worldView;
  const scr = box => ({x: canvas.left + (box.x - v.x) * canvas.width / v.width, y: canvas.top + (box.y - v.y) * canvas.height / v.height, w: box.width * canvas.width / v.width, h: box.height * canvas.height / v.height});
  const bubble = s.texte && s.texte.visible ? scr(s.texte.getBounds()) : null;
  const hits = [];
  const check = (name, box) => {
    if (!bubble || !box) return;
    const a = Math.max(0, Math.min(bubble.x + bubble.w, box.x + box.w) - Math.max(bubble.x, box.x)) * Math.max(0, Math.min(bubble.y + bubble.h, box.y + box.h) - Math.max(bubble.y, box.y));
    if (a > 8) hits.push({name, a: Math.round(a)});
  };
  for (const o of s.children.list) {
    if (o === s.texte) continue;
    if (o.type === 'Text' && o.visible && o.alpha > 0.2 && o.scaleY > 0.35 && /Dans tes portes|Psaume 122/i.test(o.text || '')) check('verset', scr(o.getBounds()));
  }
  for (const g of s.groupes_ || []) for (const b of g.b || []) if (b.co && b.dep > 0.2 && b.co.visible) check('parche:' + b.m, scr(b.co.getBounds()));
  if (bubble && bubble.y < document.getElementById('hud').getBoundingClientRect().bottom - 1) hits.push({name: 'bandeau', a: 1});
  return {text: s.texte && s.texte.visible ? s.texte.text : '', bubble, hits};
}

(async () => {
  fs.mkdirSync(OUT, {recursive: true});
  const browser = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  let echec = 0;
  for (const [w, h, mobile, tag] of [[1365, 1072, false, '1365'], [400, 800, true, '400'], [844, 390, true, '844l']]) {
    const {ctx, p} = await ouvre(browser, w, h, mobile);
    await p.evaluate(() => { jeu.registry.set('direct', 1); partie.scene.start('jerusalem'); });
    await p.waitForFunction(() => partie.scene.key === 'jerusalem' && partie.h);
    await p.waitForTimeout(1800);
    await p.evaluate(() => { partie.debut = 1; partie.h.body.reset(5300, 930); });
    let bande = '';
    for (let i = 0; i < 60; i++) {
      bande = await p.evaluate(() => partie.texte && partie.texte.visible ? partie.texte.text : '');
      if (/banderole/i.test(bande)) break;
      await p.waitForTimeout(250);
    }
    await p.waitForTimeout(250);
    const avant = await p.evaluate(mesure);
    console.log('BANDE', tag, JSON.stringify(avant));
    await p.screenshot({path: path.join(OUT, 'jerusalem-banderole-' + tag + '.png')});
    if (!/banderole/i.test(avant.text) || avant.hits.length) { console.log('ECHEC banderole', tag); echec++; }

    await p.evaluate(() => partie.h.body.reset(5550, 930));
    for (let i = 0; i < 50; i++) {
      if (await p.evaluate(() => partie.bl && partie.bl.ouvert && partie.bl.b.every(b => b.dep > 0.9))) break;
      await p.waitForTimeout(200);
    }
    await p.evaluate(() => { const b = partie.bl.b.find(x => x.m === 'portes'); partie.bl.frappe_(b); });
    for (let i = 0; i < 50; i++) {
      const t = await p.evaluate(() => partie.texte && partie.texte.visible ? partie.texte.text : '');
      if (/pèlerins/.test(t)) break;
      await p.waitForTimeout(300);
    }
    await p.waitForTimeout(300);
    const apres = await p.evaluate(mesure);
    console.log('PORTES', tag, JSON.stringify(apres));
    await p.screenshot({path: path.join(OUT, 'jerusalem-portes-' + tag + '.png')});
    if (!/pèlerins/.test(apres.text) || apres.hits.length) { console.log('ECHEC portes', tag); echec++; }
    await ctx.close();
  }
  await browser.close();
  if (echec) process.exit(1);
  console.log('OK niveau 1');
})().catch(e => { console.error(e); process.exit(1); });
