#!/usr/bin/env node
/* Robot de navigation et captures automatiques (ticket 136).
   Lance le jeu construit localement (ou une adresse donnée), joue des scénarios
   scriptés au clavier et au doigt, prend des captures horodatées à taille
   réelle (ordinateur et petit écran), signale erreurs console et écrans figés,
   et écrit un rapport lisible (rapport.md + rapport.json) dans le dossier de sortie.

   Usage :
     node construction/robot.js [--jeu dist/index.html] [--sortie captures-robot]
                                [--scenarios titre,intro,choix,parchemin]
                                [--reglages '{"cle":"valeur"}'] [--pas 40]

   Aucune donnée n'est envoyée : seuls Phaser, Three.js et les polices sont téléchargés,
   toute autre requête hors machine locale est bloquée.
   Les mots des parchemins sont mélangés : le robot cherche le mot, pas sa place.
   « Continuer » pendant qu'une voix parle demande un second appui : le robot
   appuie, attend, puis appuie à nouveau si l'étape n'a pas avancé. */
'use strict';
const fs = require('fs');
const path = require('path');
const http = require('http');

const norm = s => String(s || '').replace(/\s+/g, ' ').trim().toLowerCase();

/* Choisit, dans une liste de textes affichés, l'indice du mot cherché.
   Ne suppose jamais une place : les réponses et les mots sont mélangés. */
function indiceDuMot(textes, mot) {
  const cible = norm(mot);
  return textes.findIndex(t => norm(t) === cible);
}

/* Mesure la charge de texte d'un écran : textes visibles, longueur totale,
   chevauchements entre zones de texte. Entrée : [{texte,x,y,l,h}]. */
function chargeTexte(zones) {
  const visibles = zones.filter(z => norm(z.texte));
  let chevauchements = 0;
  for (let i = 0; i < visibles.length; i++)
    for (let j = i + 1; j < visibles.length; j++) {
      const a = visibles[i], b = visibles[j];
      if (a.x < b.x + b.l && b.x < a.x + a.l && a.y < b.y + b.h && b.y < a.y + a.h) chevauchements++;
    }
  return {
    textes: visibles.map(z => z.texte.replace(/\s+/g, ' ').trim()),
    caracteres: visibles.reduce((n, z) => n + norm(z.texte).length, 0),
    chevauchements,
  };
}

function chargePlaywright() {
  for (const candidat of [process.env.PLAYWRIGHT_PATH, 'playwright',
                          '/opt/node22/lib/node_modules/playwright'])
    if (candidat) { try { return require(candidat); } catch { /* suivant */ } }
  throw new Error('Playwright introuvable : installer playwright ou donner PLAYWRIGHT_PATH.');
}

/* Sert un dossier local en http://127.0.0.1, pour éviter les blocages file://. */
function serveurLocal(dossier) {
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json',
                  '.png': 'image/png', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.css': 'text/css' };
  const srv = http.createServer((req, res) => {
    const rel = decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '') || 'index.html';
    const fichier = path.join(dossier, rel);
    if (!fichier.startsWith(path.resolve(dossier)) || !fs.existsSync(fichier) ||
        fs.statSync(fichier).isDirectory()) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': types[path.extname(fichier)] || 'application/octet-stream' });
    fs.createReadStream(fichier).pipe(res);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () =>
    ok({ srv, url: `http://127.0.0.1:${srv.address().port}/index.html` })));
}

const SELECTEURS_TEXTE = ['#dit', '#lecon', '#parle', '#introt', '#pan', '#carte', '#titre', '#rappel'];

async function etat(page) {
  try {
    return await page.evaluate(() => ({
      scene: window.partie?.scene?.key || null,
      occupe: !!window.partie?.busy,
      x: window.partie?.h ? Math.round(window.partie.h.x) : null,
      titre: !document.querySelector('#titre')?.hidden,
      intro: !document.querySelector('#intro')?.hidden,
      version: document.body.innerText.match(/\b2\.\d+\.\d+\b/)?.[0] || null,
    }));
  } catch { return { scene: null, occupe: null, x: null, titre: null, intro: null, version: null }; }
}

async function zonesTexte(page, selecteurs = SELECTEURS_TEXTE) {
  return page.evaluate(sels => {
    const zones = [];
    for (const sel of sels) {
      const el = document.querySelector(sel);
      if (!el || el.hidden) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 2 || r.height < 2) continue;
      const texte = el.innerText || '';
      if (texte.trim()) zones.push({ texte, x: r.x, y: r.y, l: r.width, h: r.height, sel });
    }
    return zones;
  }, selecteurs).catch(() => []);
}

/* Clique le mot cherché parmi les choix affichés, en le cherchant par son texte. */
async function chercherMot(page, mot) {
  const boutons = page.locator('#pan:not([hidden]) [data-mot], #carte:not([hidden]) [data-rep], #intror button');
  const textes = await boutons.allInnerTexts().catch(() => []);
  const i = indiceDuMot(textes, mot);
  if (i < 0) return { trouve: false, textes };
  await boutons.nth(i).click();
  return { trouve: true, indice: i, textes };
}

class Rapport {
  constructor(sortie) { this.sortie = sortie; this.etapes = []; this.erreurs = []; this.n = 0; }
  async capture(page, scenario, lieu) {
    const horodatage = new Date().toISOString().replace(/[:.]/g, '-');
    const nom = `${horodatage}_${scenario}_${String(++this.n).padStart(2, '0')}.png`;
    await page.screenshot({ path: path.join(this.sortie, nom) }).catch(() => {});
    const charge = chargeTexte(await zonesTexte(page));
    const e = { scenario, lieu, capture: nom, etat: await etat(page), ...charge };
    this.etapes.push(e);
    return e;
  }
  ecrire() {
    fs.writeFileSync(path.join(this.sortie, 'rapport.json'),
      JSON.stringify({ erreurs: this.erreurs, etapes: this.etapes }, null, 1));
    const lignes = ['# Rapport du robot', '',
      `Erreurs console : ${this.erreurs.length}`, ''];
    for (const e of this.erreurs) lignes.push(`- ${e}`);
    lignes.push('');
    for (const e of this.etapes) {
      lignes.push(`## ${e.scenario} — ${e.lieu}`, '',
        `- Capture : ${e.capture}`,
        `- État : scène ${e.etat.scene}, x ${e.etat.x}, version lue ${e.etat.version || 'non lue'}`,
        `- Texte affiché : ${e.caracteres} caractères, ${e.chevauchements} chevauchement(s)`);
      for (const t of e.textes) lignes.push(`  - « ${t.slice(0, 300)} »`);
      lignes.push('');
    }
    fs.writeFileSync(path.join(this.sortie, 'rapport.md'), lignes.join('\n'));
  }
}

/* Écran figé : deux états identiques à intervalle, sans progression. */
async function sembleFige(page, delai = 2500) {
  const a = JSON.stringify(await etat(page));
  await page.waitForTimeout(delai);
  return a === JSON.stringify(await etat(page));
}

async function scenarioTitre(page, rapport, ecran) {
  await rapport.capture(page, 'titre', `page titre (${ecran})`);
  for (const nom of ['Niveaux', 'Personnages', 'Psaumes']) {
    const b = page.locator(`#titre button:has-text("${nom}")`).first();
    if (await b.count() && await b.isVisible().catch(() => false)) {
      await b.click(); await page.waitForTimeout(700);
      await rapport.capture(page, 'titre', `fenêtre ${nom} (${ecran})`);
      await page.keyboard.press('Escape'); await page.waitForTimeout(400);
    }
  }
}

/* Introduction et fenêtres de choix : flèches déplacent la sélection,
   validation seulement sur la case choisie, second appui sur Continuer
   quand une voix parle. */
async function scenarioIntro(page, rapport, ecran, pasMax) {
  const jouer = page.locator('#jouer');
  if (!(await jouer.count())) return;
  await jouer.click();
  for (let pas = 0; pas < pasMax; pas++) {
    await page.waitForTimeout(900);
    const avant = await etat(page);
    await rapport.capture(page, 'intro', `étape ${pas + 1} (${ecran})`);
    if (!avant.intro && avant.scene) break;
    // Flèche droite : doit déplacer la sélection, pas continuer.
    await page.keyboard.press('ArrowRight');
    await page.waitForTimeout(350);
    const choix = page.locator('#intror button, #carte:not([hidden]) [data-rep]');
    if (await choix.count()) {
      await page.keyboard.press('Enter');
    } else {
      const continuer = page.locator('button:has-text("Continuer")').first();
      if (await continuer.count() && await continuer.isVisible().catch(() => false)) {
        await continuer.click();
        await page.waitForTimeout(600);
        const apres = await etat(page);
        if (JSON.stringify(apres) === JSON.stringify(avant) && await continuer.isVisible().catch(() => false))
          await continuer.click(); // second appui : la voix parlait
      } else await page.keyboard.press('Enter');
    }
  }
}

async function scenarioParchemin(page, rapport, ecran) {
  // Ouvre la première fenêtre parchemin visible et y cherche un mot par son texte.
  const mot = await page.evaluate(() => {
    const el = document.querySelector('#pan:not([hidden]) [data-mot="1"]');
    return el ? el.innerText.trim() : null;
  }).catch(() => null);
  await rapport.capture(page, 'parchemin', `fenêtre parchemin (${ecran})`);
  if (mot) {
    const r = await chercherMot(page, mot);
    rapport.etapes.push({ scenario: 'parchemin', lieu: `mot cherché « ${mot} » (${ecran})`,
      capture: null, etat: await etat(page), textes: r.textes, caracteres: 0, chevauchements: 0,
      trouve: r.trouve });
  }
}

async function main() {
  const args = process.argv.slice(2);
  const opt = (nom, defaut) => { const i = args.indexOf('--' + nom); return i >= 0 ? args[i + 1] : defaut; };
  if (args.includes('--autotest')) {
    const assert = require('assert');
    assert.strictEqual(indiceDuMot(['pierre', 'lampe', 'pain'], 'lampe'), 1);
    assert.strictEqual(indiceDuMot(['pierre', 'pain'], 'lampe'), -1);
    const c = chargeTexte([{ texte: 'abc', x: 0, y: 0, l: 100, h: 20 },
                           { texte: 'de', x: 50, y: 10, l: 100, h: 20 },
                           { texte: '  ', x: 0, y: 90, l: 10, h: 10 }]);
    assert.strictEqual(c.caracteres, 5); assert.strictEqual(c.chevauchements, 1);
    console.log('autotest robot : OK'); return;
  }
  const jeu = opt('jeu', 'dist/index.html');
  const sortie = path.resolve(opt('sortie', 'captures-robot'));
  const scenarios = opt('scenarios', 'titre,intro,parchemin').split(',');
  const pasMax = +(opt('pas', '40'));
  const reglages = JSON.parse(opt('reglages', '{}'));
  fs.mkdirSync(sortie, { recursive: true });
  const rapport = new Rapport(sortie);

  let serveur = null, url = jeu;
  if (!/^https?:\/\//.test(jeu)) {
    const fichier = path.resolve(jeu);
    if (!fs.existsSync(fichier)) throw new Error(`Jeu introuvable : ${fichier} (construire d'abord, ou donner --jeu <adresse>)`);
    serveur = await serveurLocal(path.dirname(fichier));
    url = serveur.url;
  }
  const { chromium } = chargePlaywright();
  const navigateur = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--autoplay-policy=no-user-gesture-required'] });
  try {
    for (const ecran of [{ nom: 'ordinateur', viewport: { width: 1280, height: 720 } },
                         { nom: 'petit écran', viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }]) {
      const contexte = await navigateur.newContext({ viewport: ecran.viewport,
        hasTouch: !!ecran.hasTouch, isMobile: !!ecran.isMobile });
      const page = await contexte.newPage();
      page.setDefaultTimeout(20000);
      page.on('pageerror', e => rapport.erreurs.push(`${ecran.nom} : ${e.message}`));
      page.on('console', m => { if (m.type() === 'error') rapport.erreurs.push(`${ecran.nom} : ${m.text()}`); });
      // Aucune donnée envoyée : tout ce qui n'est pas local est bloqué.
      await page.route('**/*', route => {
        const u = route.request().url();
        // seules exceptions : les bibliothèques et les polices que la page charge elle-même
        if (/^(https?:\/\/(127\.0\.0\.1|localhost)[:/]|data:|blob:)/.test(u)) route.continue();
        else if (route.request().method() === 'GET' && /^https:\/\/(cdn\.jsdelivr\.net\/npm\/(phaser|three)@|fonts\.(googleapis|gstatic)\.com\/)/.test(u)) route.continue();
        else route.abort();
      });
      await page.addInitScript(r => { for (const [k, v] of Object.entries(r)) localStorage[k] = v; }, reglages);
      await page.goto(url);
      await page.waitForFunction('window.partie', null, { timeout: 30000 }).catch(() =>
        rapport.erreurs.push(`${ecran.nom} : le jeu ne démarre pas (window.partie absent)`));
      await page.waitForTimeout(1200);
      if (scenarios.includes('titre')) await scenarioTitre(page, rapport, ecran.nom);
      if (scenarios.includes('intro')) await scenarioIntro(page, rapport, ecran.nom, pasMax);
      if (scenarios.includes('parchemin')) await scenarioParchemin(page, rapport, ecran.nom);
      if (await sembleFige(page))
        rapport.etapes.push({ scenario: 'figé', lieu: `écran sans progression (${ecran.nom})`,
          capture: null, etat: await etat(page), textes: [], caracteres: 0, chevauchements: 0 });
      await contexte.close();
    }
  } finally {
    await navigateur.close();
    if (serveur) serveur.srv.close();
  }
  rapport.ecrire();
  console.log(`Robot : ${rapport.etapes.length} étapes, ${rapport.erreurs.length} erreurs, rapport dans ${sortie}`);
  if (rapport.erreurs.length) process.exitCode = 1;
}

if (require.main === module) main().catch(e => { console.error('ECHEC robot :', e.message); process.exit(1); });
module.exports = { indiceDuMot, chargeTexte, chercherMot, etat, zonesTexte };
