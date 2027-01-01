// Niveau 2, le désert : Pause se ferme aussi hors du panneau, comme à Jérusalem.
// Usage : node essais/niveau02/pause-fermer.js
const {chromium} = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const http = require('http');

const RACINE = process.env.RACINE || path.join(__dirname, '..', '..', 'dist');
const H = {'access-control-allow-origin': '*'};

function serveur() {
  const s = http.createServer((q, r) => {
    const u = decodeURI((q.url || '/').split('?')[0]);
    const f = path.join(RACINE, u === '/' ? 'index.html' : u);
    if (!f.startsWith(RACINE) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, {'content-type': path.extname(f) === '.html' ? 'text/html' : 'application/octet-stream'});
    fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok => s.listen(0, () => ok(s)));
}

(async () => {
  const srv = await serveur();
  const browser = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  const p = await browser.newPage({viewport: {width: 1100, height: 700}});
  p.setDefaultTimeout(50000);
  let echec = 0;
  const dit = (n, ok, x = '') => { if (!ok) echec++; console.log((ok ? 'ok    ' : 'ECHEC ') + n, x); };
  p.on('pageerror', e => dit('erreur ' + e.message, 0));
  await p.route('**/phaser.min.js', r => r.fulfill({path: '/tmp/npmph/package/dist/phaser.min.js', headers: H}));
  await p.route('**/three@*/**', r => r.fulfill({path: '/tmp/npm3/package/build/' + r.request().url().split('/').pop(), headers: H, contentType: 'text/javascript'}));
  await p.addInitScript(() => { localStorage.sansintro = 1; localStorage.sanschoix = 1; localStorage.combat = 1; localStorage.definition = 'basse'; localStorage.lecon = 1; });
  await p.goto('http://127.0.0.1:' + srv.address().port + '/index.html');
  await p.waitForSelector('#jouer:enabled');
  await p.click('#jouer');
  await p.waitForFunction("partie.h && !partie.busy && document.getElementById('titre').hidden");
  await p.evaluate(() => { jeu.registry.set('direct', 1); partie.scene.start('desert'); });
  await p.waitForFunction(() => partie.scene.key === 'desert' && partie.h && !partie.busy);
  await p.waitForTimeout(400);
  await p.click('#pause');
  await p.waitForFunction(() => document.querySelector('#carte h2')?.textContent === 'Pause');
  await p.waitForFunction(() => document.getElementById('carte').getBoundingClientRect().height > 180, null, {timeout: 8000});
  await p.waitForTimeout(400);
  const premier = await p.evaluate(() => [...document.querySelectorAll('#carte button')].find(b => b.getClientRects().length)?.textContent.trim());
  dit('désert : Reprendre en premier', premier === 'Reprendre', premier);
  await p.mouse.click(18, 660);
  await p.waitForFunction(() => document.getElementById('pan').hidden && !partie.busy);
  dit('désert : clic hors du panneau reprend', await p.evaluate(() => document.getElementById('pan').hidden && !partie.busy));
  await browser.close();
  srv.close();
  if (echec) process.exit(1);
  console.log('OK pause niveau 2');
})().catch(e => { console.error(e); process.exit(1); });
