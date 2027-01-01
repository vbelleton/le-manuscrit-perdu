// Niveau 2 (la mer) : le bilan ventile les points en 5 lignes.
// Vérifie les gains, les lignes à 0 masquées, somme = total = jeuPts.n, sauvegarde et reprise.
// Capture en 1365×1072, sur dist/index.html.
// Usage : node essais/niveau02/bilan-points.js
const C = require('../bilan-commun');

const GAINS = [
  {etoile: 1},
  {gain: 1, n: 100, c: 'tr'},
  {n: 200, c: 'en'},
  {n: 100, c: 'en'},
  {gain: 1, n: 50, c: 'ch'},
];

(async () => {
  const OUT = process.env.SORTIE || C.path.join(__dirname, 'captures');
  C.fs.mkdirSync(OUT, {recursive: true});
  const browser = await C.lance();
  const {ctx, p} = await C.ouvre(browser, 1365, 1072, false);
  await C.entre(p, 'mer');
  const debut = await p.evaluate(C.snapshot);
  if (debut.n !== 0) {
    await p.evaluate(() => window.jeuPts.raz());
  }
  const snap = await C.gagne(p, GAINS);
  const avant = await C.sauveEtRelit(p);
  const repris = await C.reprend(p, 'mer');
  C.memeCat(avant, repris, 'reprise mer');
  await C.montreBilan(p, 2);
  const vu = await C.litBilan(p);
  C.verifieBilan('niveau2-1365', repris, vu);
  if (vu.rows.some(r => r[0] === 'Bonus')) C.echec('niveau 2 : Bonus à 0 devrait être masqué');
  await p.screenshot({path: C.path.join(OUT, 'bilan-niveau02-1365.png')});
  await ctx.close();
  await C.vieilleSauve(browser, 'mer', 150);
  await browser.close();
  console.log('OK niveau 2 bilan', snap.n);
})().catch(e => { console.error(e); process.exit(1); });
