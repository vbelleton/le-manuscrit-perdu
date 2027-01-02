// Niveau 1 (Jérusalem, désert, grotte) : le bilan ventile les points en 5 lignes.
// Vérifie les gains, les lignes à 0 masquées, somme = total = jeuPts.n, sauvegarde et reprise.
// Capture en 1365×1072 et 400×800, sur dist/index.html.
// Usage : node essais/niveau01/bilan-points.js
const C = require('../bilan-commun');

const GAINS = [
  {etoile: 1},
  {etoile: 1, cachee: 1},
  {gain: 1, n: 100, c: 'tr'},
  {n: 100, c: 'en'},
  {n: 25, c: 'en'},
  {gain: 1, n: 50, c: 'ch'},
  {n: 50},
];

(async () => {
  const OUT = process.env.SORTIE || C.path.join(__dirname, 'captures');
  C.fs.mkdirSync(OUT, {recursive: true});
  const browser = await C.lance();

  for (const [w, h, mobile, tag] of [[1365, 1072, false, '1365'], [400, 800, true, '400']]) {
    const {ctx, p} = await C.ouvre(browser, w, h, mobile);
    await C.entre(p, 'jerusalem');
    const debut = await p.evaluate(C.snapshot);
    if (debut.n !== 0) C.echec(tag + ' : compteurs non remis à zéro (' + debut.n + ')');
    const snap = await C.gagne(p, GAINS);
    if (tag === '1365') {
      const avant = await C.sauveEtRelit(p);
      const repris = await C.reprend(p, 'jerusalem');
      C.memeCat(avant, repris, 'reprise jerusalem');
      await C.gagne(p, GAINS);
    }
    const avantBilan = await p.evaluate(C.snapshot);
    await C.montreBilan(p, 1);
    const vu = await C.litBilan(p);
    C.verifieBilan('niveau1-' + tag, avantBilan, vu);
    await p.screenshot({path: C.path.join(OUT, 'bilan-niveau01-' + tag + '.png')});
    await ctx.close();
  }

  await C.vieilleSauve(browser, 'jerusalem', 80);
  await browser.close();
  console.log('OK niveau 1 bilan');
})().catch(e => { console.error(e); process.exit(1); });
