// niveau 11, Le Temple : le boss tient dans l'écran, et reprendre la sauvegarde le fait revenir.
// Les trois mots restent visibles, et le verset lisible sans les recouvrir, pendant la question.
// Captures en 1365×1072, 400×800 portrait et 800×400 paysage, plus 900×560, 390×844 et 844×390, sur dist/index.html.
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

function cadre() {
  const s = partie, B = s.bossU, c = s.cameras.main, canvas = s.game.canvas.getBoundingClientRect(), v = c.worldView;
  const hud = document.getElementById('hud').getBoundingClientRect();
  const scrY = y => canvas.top + (y - v.y) * canvas.height / v.height;
  const scrX = x => canvas.left + (x - v.x) * canvas.width / v.width;
  let minX = 1e9, maxX = -1e9, minY = 1e9, maxY = -1e9;
  for (const o of [...B.f, ...B.e]) {
    if (o.alpha < 0.05) continue;
    // le bord d'une volute est transparent : on mesure la partie qui se voit
    const b = o.getBounds(), dx = b.width / 8, dy = b.height / 8;
    minX = Math.min(minX, b.x + dx); maxX = Math.max(maxX, b.right - dx); minY = Math.min(minY, b.y + dy); maxY = Math.max(maxY, b.bottom - dy);
  }
  const tb = B.t.getBounds();
  let cx0 = 1e9, cx1 = -1e9, cy0 = 1e9, cy1 = -1e9;
  for (const e of B.e) { if (e.alpha < 0.2) continue; const b = e.getBounds(); cx0 = Math.min(cx0, b.x); cx1 = Math.max(cx1, b.right); cy0 = Math.min(cy0, b.y); cy1 = Math.max(cy1, b.bottom); }
  const overlap = Math.max(0, Math.min(tb.right, cx1) - Math.max(tb.x, cx0)) * Math.max(0, Math.min(tb.bottom, cy1) - Math.max(tb.y, cy0));
  const yeux = B.e.filter(e => e.visible && e.alpha > 0.04).map(e => scrY(e.getBounds().y));
  return {
    ecran: {minX: scrX(minX), maxX: scrX(maxX), minY: scrY(minY), maxY: scrY(maxY)},
    yeux, hud: hud.bottom,
    verset: {x: scrX(tb.x), r: scrX(tb.right), y: scrY(tb.y)},
    recouvre: Math.round(overlap),
    heros: {x: scrX(s.h.x), y: scrY(s.h.y)},
    toile: {w: canvas.width, h: canvas.height, g: canvas.left, d: canvas.right},
    vie: B.vie, manche: B.manche, fini: B.fini,
  };
}

// pendant la question : pixels de mot hors de l'écran ou sous le bandeau, verset posé sur un mot, taille du verset
function question() {
  const s = partie, v = s.cameras.main.worldView, c = s.game.canvas.getBoundingClientRect(), k = c.width / v.width, t = s.bossU.t.getBounds();
  const haut = document.getElementById('hud').getBoundingClientRect().bottom - c.top;
  let dehors = 0, recouvre = 0;
  for (const b of s.bossG.b) {
    const r = b.co.getBounds();
    dehors = Math.max(dehors, (v.x - r.x) * k, (r.right - v.right) * k, haut - (r.y - v.y) * k);
    recouvre = Math.max(recouvre, Math.max(0, Math.min(t.right, r.right) - Math.max(t.x, r.x)) * Math.max(0, Math.min(t.bottom, r.bottom) - Math.max(t.y, r.y)) * k * k);
  }
  return {dehors: Math.round(dehors), recouvre: Math.round(recouvre), police: Math.round(parseFloat(s.bossU.t.style.fontSize) * k * 10) / 10};
}

(async () => {
  fs.mkdirSync(OUT, {recursive: true});
  const browser = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  let echec = 0;
  for (const [w, h, mobile, tag] of [[1365, 1072, false, '1365'], [400, 800, true, '400p'], [800, 400, true, '800l'], [900, 560, false, '900'], [390, 844, true, '390p'], [844, 390, true, '844l']]) {
    const {ctx, p} = await ouvre(browser, w, h, mobile);
    await prepareBoss(p);
    const info = await p.evaluate(cadre);
    console.log('BOSS', tag, JSON.stringify(info));
    await p.screenshot({path: path.join(OUT, 'boss-' + tag + '.png')});
    const marge = 8;
    const dedans = info.ecran.minX >= info.toile.g - marge && info.ecran.maxX <= info.toile.d + marge && info.ecran.minY >= info.hud - 2 && info.ecran.maxY <= info.toile.h + 40;
    const yeux = info.yeux.length === 3 && info.yeux.every(y => y >= info.hud - 2);
    const verset = info.verset.x >= info.toile.g - 4 && info.verset.r - info.verset.x > 120 && info.recouvre < 80;
    const heros = info.heros.x > info.toile.g && info.heros.x < info.toile.d;
    if (!dedans || !yeux || !verset || !heros) { console.log('ECHEC cadre', tag, {dedans, yeux, verset, heros}); echec++; }
    await p.waitForFunction(() => partie.bossG && partie.bossG.b.length === 3, null, {timeout: 40000});
    await p.evaluate(() => partie.h.body.reset(partie.bossG.x, 630));
    await p.waitForFunction(() => partie.bossG.ouvert && partie.bossG.b.every(b => b.dep > 0.95));
    await p.waitForTimeout(500);
    const q = await p.evaluate(question);
    console.log('QUESTION', tag, JSON.stringify(q));
    await p.screenshot({path: path.join(OUT, 'boss-question-' + tag + '.png')});
    if (q.dehors > 8 || q.recouvre > 400 || q.police < 13) { console.log('ECHEC question', tag); echec++; }
    await ctx.close();
  }

  {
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
  }

  await browser.close();
  if (echec) process.exit(1);
  console.log('OK niveau 11');
})().catch(e => { console.error(e); process.exit(1); });
