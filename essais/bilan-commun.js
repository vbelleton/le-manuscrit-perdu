// Outils communs des essais de bilan (ticket #285). Le jeu testé est dist/, pas index.html.
const {chromium} = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const PAGE = process.env.PAGE || 'http://127.0.0.1:8765/index.html';
const CATS = [
  ['Étoiles', 'et'],
  ['Trouvailles', 'tr'],
  ['Énigmes et versets', 'en'],
  ['Méchants chassés', 'ch'],
  ['Bonus', 'bo'],
];

function echec(msg) {
  console.log('ECHEC', msg);
  throw new Error(msg);
}

async function lance() {
  return chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
}

async function ouvre(browser, w, h, mobile, init) {
  const ctx = await browser.newContext({viewport: {width: w, height: h}, deviceScaleFactor: 1, hasTouch: !!mobile, isMobile: !!mobile});
  const p = await ctx.newPage();
  p.setDefaultTimeout(60000);
  p.on('pageerror', e => console.log('ERR', e.message));
  const H = {'access-control-allow-origin': '*'};
  await p.route('**/phaser.min.js', r => r.fulfill({path: '/tmp/npmph/package/dist/phaser.min.js', headers: H}));
  await p.route('**/three@*/**', r => r.fulfill({path: '/tmp/npm3/package/build/' + r.request().url().split('/').pop(), headers: H, contentType: 'text/javascript'}));
  await p.addInitScript(() => {
    localStorage.sansintro = 1;
    localStorage.sanschoix = 1;
    localStorage.combat = 1;
    localStorage.chaines = 9;
    localStorage.definition = 'basse';
  });
  if (init) await p.addInitScript(init);
  await p.goto(PAGE);
  await p.waitForSelector('#jouer:enabled');
  return {ctx, p};
}

async function entre(p, scene) {
  const suite = await p.$('#suite:not([hidden])');
  if (suite) await p.click('#suite');
  else await p.click('#jouer');
  await p.waitForFunction(() => window.partie && partie.h);
  if (scene) {
    await p.evaluate(sc => { jeu.registry.set('direct', 1); jeu.registry.remove('charge'); partie.scene.start(sc); }, scene);
    await p.waitForFunction(sc => partie.scene.key === sc && partie.h, scene);
  }
  await p.waitForTimeout(800);
}

function snapshot() {
  const P = window.jeuPts;
  return {
    n: P.n,
    cat: JSON.parse(JSON.stringify(P.cat)),
  };
}

async function gagne(p, gains) {
  await p.evaluate(gains => {
    const P = window.jeuPts;
    P.raz();
    for (const g of gains) {
      if (g.etoile) {
        const e = (partie.et || []).find(x => !x.pris);
        if (!e) throw new Error('pas d’étoile');
        if (g.cachee) { e.sec = 1; e.cache = 0; }
        partie.range_(e);
      } else if (g.gain) {
        partie.gain(partie.h.x, partie.h.y, g.n, g.c);
      } else {
        P.plus(g.n, g.c);
      }
    }
  }, gains);
  return p.evaluate(snapshot);
}

function attendu(snap) {
  const lignes = [];
  let t = 0;
  for (const [nom, k] of CATS) {
    const c = snap.cat[k];
    if (c.p) {
      lignes.push([nom, c.k + ' · ' + c.p + ' pts']);
      t += c.p;
    }
  }
  lignes.push(['Total', t + ' pts']);
  return {lignes, t};
}

async function litBilan(p) {
  return p.evaluate(() => {
    const rows = [...document.querySelectorAll('#pan .comptes > div')].map(d => [d.querySelector('dt').textContent, d.querySelector('dd').textContent]);
    const J = window.partie && partie.J_;
    return {rows, hidden: document.getElementById('pan').hidden, J: J ? {n: J.n, cat: JSON.parse(JSON.stringify(J.cat))} : null};
  });
}

function verifieBilan(tag, snap, vu) {
  if (vu.hidden) echec(tag + ' : panneau de fin caché');
  const {lignes, t} = attendu(snap);
  if (t !== snap.n) echec(tag + ' : somme des catégories ' + t + ' ≠ jeuPts.n ' + snap.n);
  const noms = vu.rows.map(r => r[0]);
  for (const [nom] of CATS) {
    const c = snap.cat[CATS.find(x => x[0] === nom)[1]];
    if (!c.p && noms.includes(nom)) echec(tag + ' : ligne à 0 encore visible : ' + nom);
    if (c.p && !noms.includes(nom)) echec(tag + ' : ligne manquante : ' + nom);
  }
  if (JSON.stringify(vu.rows) !== JSON.stringify(lignes)) {
    echec(tag + ' : lignes ' + JSON.stringify(vu.rows) + ' ≠ ' + JSON.stringify(lignes));
  }
  const total = vu.rows.find(r => r[0] === 'Total');
  if (!total || total[1] !== snap.n + ' pts') echec(tag + ' : total affiché ' + (total && total[1]) + ' ≠ ' + snap.n);
  if (!vu.J || vu.J.n !== snap.n) echec(tag + ' : J.n ' + (vu.J && vu.J.n) + ' ≠ ' + snap.n);
  console.log('OK bilan', tag, JSON.stringify(vu.rows));
}

async function montreBilan(p, N) {
  await p.evaluate(N => { partie.J_ = null; partie.bilan(N); }, N);
  await p.waitForFunction(() => !document.getElementById('pan').hidden && document.querySelector('#pan .comptes'));
  // Le parchemin met 1,5 s à se dérouler : on attend que les lignes soient vraiment visibles.
  await p.waitForFunction(() => {
    const c = document.getElementById('carte'), d = document.querySelector('#pan .comptes');
    if (!c || !d || !window.partie || !partie.J_) return false;
    const r = d.getBoundingClientRect();
    return c.getBoundingClientRect().height > 200 && r.height > 20 && r.width > 40;
  });
  await p.evaluate(() => { document.getElementById('pan').scrollTop = 0; });
  await p.waitForTimeout(200);
}

async function sauveEtRelit(p) {
  const avant = await p.evaluate(() => {
    partie.sauve();
    const P = window.jeuPts;
    return {n: P.n, cat: JSON.parse(JSON.stringify(P.cat)), brut: JSON.parse(localStorage.manuscrit1)};
  });
  if (!avant.brut || !avant.brut.cat) echec('sauvegarde sans répartition');
  if (avant.brut.n !== avant.n) echec('sauvegarde n ' + avant.brut.n + ' ≠ ' + avant.n);
  return avant;
}

async function reprend(p, scene) {
  const n = await p.evaluate(() => JSON.parse(localStorage.manuscrit1).n);
  await p.goto(PAGE);
  await p.waitForSelector('#jouer:enabled');
  await p.waitForSelector('#suite:not([hidden])');
  await p.click('#suite');
  await p.waitForFunction(([sc, n]) => window.partie && partie.scene.key === sc && partie.h && window.jeuPts && window.jeuPts.n === n, [scene, n]);
  await p.waitForTimeout(400);
  return p.evaluate(snapshot);
}

function memeCat(a, b, tag) {
  if (a.n !== b.n) echec(tag + ' : n ' + b.n + ' ≠ ' + a.n);
  for (const [, k] of CATS) {
    if (a.cat[k].p !== b.cat[k].p || a.cat[k].k !== b.cat[k].k) {
      echec(tag + ' : ' + k + ' ' + JSON.stringify(b.cat[k]) + ' ≠ ' + JSON.stringify(a.cat[k]));
    }
  }
}

async function vieilleSauve(browser, scene, n) {
  const {ctx, p} = await ouvre(browser, 1365, 1072, false, () => {});
  await p.evaluate(([scene, n]) => {
    localStorage.manuscrit1 = JSON.stringify({sc: scene, r: 0, p: {}, f: [], e: [], n, et: 1, err: 0, chasse: 0, ca: 0, fa: 0, pc: 0, ep: 0, mal: 0, t: 1000});
  }, [scene, n]);
  await p.goto(PAGE);
  await p.waitForSelector('#suite:not([hidden])');
  await p.click('#suite');
  await p.waitForFunction(([sc, n]) => window.partie && partie.scene.key === sc && partie.h && window.jeuPts && window.jeuPts.n === n, [scene, n]);
  await p.waitForTimeout(400);
  const snap = await p.evaluate(snapshot);
  if (snap.n !== n) echec('ancienne sauvegarde n ' + snap.n + ' ≠ ' + n);
  if (snap.cat.bo.p !== n) echec('ancienne sauvegarde : Bonus ' + snap.cat.bo.p + ' ≠ ' + n);
  for (const k of ['et', 'tr', 'en', 'ch']) if (snap.cat[k].p) echec('ancienne sauvegarde : ' + k + ' devrait être vide');
  await ctx.close();
  console.log('OK ancienne sauvegarde', scene, n);
}

module.exports = {PAGE, CATS, echec, lance, ouvre, entre, snapshot, gagne, attendu, litBilan, verifieBilan, montreBilan, sauveEtRelit, reprend, memeCat, vieilleSauve, fs, path};
