// Niveau 1, Jérusalem : fermer Pause sans chercher un bouton (ticket 313).
// Reprendre est en premier. Clic hors du menu, Pause, Échap et P reprennent.
// Un réglage à l'intérieur ne ferme pas. Le même appui n'ouvre et ne ferme pas.
// Usage : node essais/niveau01/pause-fermer.js
const {chromium} = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const http = require('http');

const RACINE = process.env.RACINE || path.join(__dirname, '..', '..', 'dist');
const OUT = process.env.SORTIE || '/opt/cursor/artifacts';
const H = {'access-control-allow-origin': '*'};

function serveur() {
  const s = http.createServer((q, r) => {
    const u = decodeURI((q.url || '/').split('?')[0]);
    const f = path.join(RACINE, u === '/' ? 'index.html' : u);
    if (!f.startsWith(RACINE) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
    const ext = path.extname(f);
    r.writeHead(200, {'content-type': ext === '.html' ? 'text/html' : ext === '.js' ? 'text/javascript' : ext === '.json' ? 'application/json' : ext === '.webp' ? 'image/webp' : ext === '.mp3' ? 'audio/mpeg' : 'application/octet-stream'});
    fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok => s.listen(0, () => ok(s)));
}

async function pageJeu(browser, w, h, mobile, extra) {
  const ctx = await browser.newContext({viewport: {width: w, height: h}, hasTouch: !!mobile, isMobile: !!mobile});
  const p = await ctx.newPage();
  p.setDefaultTimeout(50000);
  const err = [];
  p.on('pageerror', e => err.push(e.message));
  await p.route('**/phaser.min.js', r => r.fulfill({path: '/tmp/npmph/package/dist/phaser.min.js', headers: H}));
  await p.route('**/three@*/**', r => r.fulfill({path: '/tmp/npm3/package/build/' + r.request().url().split('/').pop(), headers: H, contentType: 'text/javascript'}));
  await p.addInitScript(extra || (() => {
    localStorage.sansintro = 1; localStorage.sanschoix = 1; localStorage.combat = 1;
    localStorage.definition = 'basse'; localStorage.lecon = 1; localStorage.appris = 1;
  }));
  return {ctx, p, err};
}

async function pret(p, port) {
  await p.goto('http://127.0.0.1:' + port + '/index.html');
  await p.waitForSelector('#jouer:enabled');
  await p.waitForFunction('window.partie?.m');
  await p.click('#jouer');
  await p.waitForFunction("partie.h && !partie.busy && document.getElementById('titre').hidden");
  await p.waitForTimeout(500);
}

const pauseOuverte = p => p.evaluate(() => !document.getElementById('pan').hidden && document.querySelector('#carte h2')?.textContent === 'Pause');
const enJeu = p => p.evaluate(() => document.getElementById('pan').hidden && !partie.busy);

async function attendPause(p) {
  await p.waitForFunction(() => !document.getElementById('pan').hidden && document.querySelector('#carte h2')?.textContent === 'Pause');
  await p.waitForFunction(() => document.getElementById('carte').getBoundingClientRect().height > 180, null, {timeout: 8000});
  await p.waitForTimeout(400);
}

async function attendJeu(p) {
  await p.waitForFunction(() => document.getElementById('pan').hidden && window.partie && !partie.busy, null, {timeout: 8000});
}

(async () => {
  fs.mkdirSync(OUT, {recursive: true});
  const srv = await serveur();
  const port = srv.address().port;
  const browser = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  let echec = 0;
  const dit = (n, ok, x = '') => { if (!ok) echec++; console.log((ok ? 'ok    ' : 'ECHEC ') + n, x); };

  // --- ordinateur ---
  {
    const {ctx, p, err} = await pageJeu(browser, 1280, 800, false);
    await pret(p, port);
    await p.click('#pause');
    await attendPause(p);
    const etat = await p.evaluate(() => {
      const boutons = [...document.querySelectorAll('#carte button')].filter(b => b.getClientRects().length);
      const r = document.getElementById('reprendre');
      return {
        premier: boutons[0]?.textContent.trim(),
        focus: document.activeElement?.id,
        aide: document.querySelector('#carte .aide-pause')?.textContent || '',
        rappel: document.querySelector('#carte .rappel-modale')?.textContent || '',
        reprendreVisible: !!(r && r.getClientRects().length && r.offsetHeight >= 44)
      };
    });
    dit('Reprendre est le premier bouton', etat.premier === 'Reprendre', etat.premier);
    dit('Reprendre est sélectionné', etat.focus === 'reprendre', etat.focus);
    dit('Reprendre est bien visible', etat.reprendreVisible);
    dit('consigne clavier et souris', /Échap/.test(etat.rappel) && /P/.test(etat.rappel) && /Clic hors du menu/.test(etat.aide + etat.rappel), etat.aide + ' | ' + etat.rappel);
    await p.screenshot({path: path.join(OUT, 'pause-pc.png')});

    await p.click('#pause');
    await p.waitForTimeout(200);
    dit('le même Pause juste après n’ouvre pas puis ferme', await pauseOuverte(p));

    await p.evaluate(() => {
      const i = document.querySelector('#carte input[id^=volmus]');
      i.value = 40;
      i.dispatchEvent(new Event('input', {bubbles: true}));
    });
    await p.waitForTimeout(200);
    dit('un réglage de volume ne ferme pas', await pauseOuverte(p));

    await p.mouse.click(24, 760);
    await attendJeu(p);
    dit('clic hors du panneau : reprendre', await enJeu(p));

    await p.keyboard.press('Escape');
    await attendPause(p);
    await p.keyboard.press('Escape');
    await attendJeu(p);
    dit('Échap ouvre puis reprend', await enJeu(p));

    await p.keyboard.press('p');
    await attendPause(p);
    await p.keyboard.press('p');
    await attendJeu(p);
    dit('P ouvre puis reprend', await enJeu(p));

    await p.click('#pause');
    await attendPause(p);
    await p.click('#pause');
    await attendJeu(p);
    dit('rappuyer sur Pause reprend', await enJeu(p));

    await p.click('#pause');
    await attendPause(p);
    await p.click('#reprendre');
    await attendJeu(p);
    dit('le bouton Reprendre reprend', await enJeu(p));

    dit('pas d’erreur PC', !err.length, err.join(' | '));
    await ctx.close();
  }

  // --- téléphone ---
  {
    const {ctx, p, err} = await pageJeu(browser, 390, 800, true);
    await pret(p, port);
    await p.tap('#pause');
    await attendPause(p);
    const etat = await p.evaluate(() => ({
      premier: [...document.querySelectorAll('#carte button')].find(b => b.getClientRects().length)?.textContent.trim(),
      aide: document.querySelector('#carte .aide-pause')?.textContent || '',
      rappel: document.querySelector('#carte .rappel-modale')?.textContent || ''
    }));
    dit('mobile : Reprendre en premier', etat.premier === 'Reprendre', etat.premier);
    dit('consigne tactile', /Touche hors du menu/.test(etat.aide + etat.rappel) && /Pause/.test(etat.aide + etat.rappel), etat.aide + ' | ' + etat.rappel);
    await p.screenshot({path: path.join(OUT, 'pause-mobile.png')});

    await p.evaluate(() => {
      const i = document.querySelector('#carte input[id^=volmus]');
      const r = i.getBoundingClientRect();
      i.dispatchEvent(new PointerEvent('pointerdown', {bubbles: true, clientX: r.left + 8, clientY: r.top + 8}));
    });
    await p.tap('#carte input[id^=volmus]');
    await p.waitForTimeout(250);
    dit('mobile : toucher le volume ne ferme pas', await pauseOuverte(p));

    await p.touchscreen.tap(8, 400);
    await attendJeu(p);
    dit('mobile : toucher hors du panneau reprend', await enJeu(p));

    await p.tap('#pause');
    await attendPause(p);
    await p.tap('#pause');
    await attendJeu(p);
    dit('mobile : rappuyer sur Pause reprend', await enJeu(p));

    dit('pas d’erreur mobile', !err.length, err.join(' | '));
    await ctx.close();
  }

  // --- manette ---
  {
    const {ctx, p, err} = await pageJeu(browser, 1100, 700, false, () => {
      localStorage.sansintro = 1; localStorage.sanschoix = 1; localStorage.combat = 1;
      localStorage.definition = 'basse'; localStorage.lecon = 1; localStorage.appris = 1;
      window.GP = {index: 0, id: 'Xbox Wireless Controller', mapping: 'standard', axes: [0, 0, 0, 0], buttons: [...Array(17)].map(() => ({pressed: false, value: 0})), connected: true};
      navigator.getGamepads = () => [GP];
    });
    await pret(p, port);
    const bouton = async (i, down) => {
      await p.evaluate(([i, d]) => { GP.buttons[i].pressed = d; GP.buttons[i].value = d ? 1 : 0; }, [i, down]);
      await p.waitForTimeout(520);
    };
    await bouton(0, true); await bouton(0, false);
    await bouton(9, true);
    await attendPause(p);
    await bouton(9, false);
    const etat = await p.evaluate(() => ({
      premier: [...document.querySelectorAll('#carte button')].find(b => b.getClientRects().length)?.textContent.trim(),
      focus: document.activeElement?.id,
      aide: document.querySelector('#carte .aide-pause')?.textContent || '',
      rappel: document.querySelector('#carte .rappel-modale')?.textContent || ''
    }));
    dit('manette : Reprendre en premier et sélectionné', etat.premier === 'Reprendre' && etat.focus === 'reprendre', etat.premier + ' ' + etat.focus);
    dit('consigne manette', /Start/.test(etat.aide + etat.rappel), etat.aide + ' | ' + etat.rappel);
    dit('manette : Start encore tenu ne referme pas', await pauseOuverte(p));
    await p.waitForTimeout(700);
    await bouton(9, true); await bouton(9, false);
    try { await attendJeu(p); } catch {
      await bouton(9, true); await bouton(9, false);
      await attendJeu(p);
    }
    dit('manette : Start reprend', await enJeu(p));
    dit('pas d’erreur manette', !err.length, err.join(' | '));
    await ctx.close();
  }

  await browser.close();
  srv.close();
  if (echec) { console.log(echec + ' ECHEC'); process.exit(1); }
  console.log('OK pause niveau 1');
})().catch(e => { console.error(e); process.exit(1); });
