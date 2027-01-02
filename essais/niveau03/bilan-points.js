// Niveau 3 (la montagne) : le bilan ventile les points en 5 lignes.
// Vérifie les gains, les lignes à 0 masquées, somme = total = jeuPts.n, sauvegarde et reprise.
// Capture en 1365×1072, sur dist/index.html.
// Usage : node essais/niveau03/bilan-points.js
const C = require('../bilan-commun');

const GAINS = [
  {etoile: 1, cachee: 1},
  {gain: 1, n: 100, c: 'tr'},
  {n: 25, c: 'en'},
  {n: 100, c: 'en'},
  {n: 100},
];

(async () => {
  const OUT = process.env.SORTIE || C.path.join(__dirname, 'captures');
  C.fs.mkdirSync(OUT, {recursive: true});
  const browser = await C.lance();
  const {ctx, p} = await C.ouvre(browser, 1365, 1072, false);
  await C.entre(p, 'ciel');
  await p.evaluate(() => { if (window.jeuPts.n) window.jeuPts.raz(); });
  const snap = await C.gagne(p, GAINS);
  const avant = await C.sauveEtRelit(p);
  const repris = await C.reprend(p, 'ciel');
  C.memeCat(avant, repris, 'reprise ciel');
  await C.montreBilan(p, 3);
  const vu = await C.litBilan(p);
  C.verifieBilan('niveau3-1365', repris, vu);
  if (vu.rows.some(r => r[0] === 'Méchants chassés')) C.echec('niveau 3 : Méchants à 0 devrait être masqué');
  await p.screenshot({path: C.path.join(OUT, 'bilan-niveau03-1365.png')});
  await ctx.close();
  await C.vieilleSauve(browser, 'ciel', 60);
  await browser.close();
  console.log('OK niveau 3 bilan', snap.n);
})().catch(e => { console.error(e); process.exit(1); });
