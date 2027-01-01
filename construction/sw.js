// Jouer sans connexion : après une première visite, le jeu se relance hors ligne.
// Fichiers du jeu : le réseau d'abord (en ligne, toujours la dernière version), la copie gardée sinon.
// Moteurs et polices : la copie gardée d'abord, leurs adresses portent leur version.
const CACHE = 'manuscrit-perdu-v1';
const JEU = ['./', 'manifest.json', 'icone.png', 'psaumes.json', 'voix-debut.json', 'voix.json', 'VERSION', 'fichiers.json',
  ...'base,ami,ange,anne,asaph,daniel,david,eleve,fille,garcon,geant,heroine,heros,malade0,malade1,moise,prof,ruth,salomon'.split(',').map(n => 'persos/' + n + '.json')];
const CDN = 'https://cdn.jsdelivr.net/npm/';
const MOTEURS = [CDN + 'phaser@4.3.0/dist/phaser.min.js', CDN + 'three@0.187.0/build/three.module.js', CDN + 'three@0.187.0/build/three.core.js'];
const POLICES = 'https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Lalezar&family=Rubik:wght@400;500;700&family=GFS+Didot&family=Cinzel:wght@700&family=Noto+Sans+Syriac:wght@700&display=swap';

self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE);
  // un fichier absent ne doit pas empêcher les autres d'être gardés
  await Promise.allSettled([...JEU, ...MOTEURS].map(u => c.add(u)));
  try {
    const rep = await fetch(POLICES);
    if (rep.ok) {
      await c.put(POLICES, rep.clone());
      const css = await rep.text();
      await Promise.allSettled([...css.matchAll(/url\((https:[^)]+)\)/g)].map(m => c.add(m[1])));
    }
  } catch {}
  await self.skipWaiting();
})()));

self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const n of await caches.keys()) if (n.startsWith('manuscrit-perdu-') && n !== CACHE) await caches.delete(n);
  await self.clients.claim();
})()));

self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url);
  if (q.method !== 'GET' || !u.protocol.startsWith('http')) return;
  const ici = u.origin === location.origin, page = q.mode === 'navigate';
  if (!ici && !/^(cdn\.jsdelivr\.net|fonts\.(googleapis|gstatic)\.com)$/.test(u.hostname)) return;
  // un dessin obtenu au deuxième essai (x.webp?1) est rangé sous son vrai nom
  const cle = page ? './' : ici ? u.origin + u.pathname : q.url;
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    // un lecteur audio demande parfois un morceau du fichier : on va chercher le fichier entier
    const prend = async () => {
      const rep = await fetch(ici && !page ? new Request(q.url, { cache: 'no-cache' }) : q);
      if (rep.ok && rep.status === 200) e.waitUntil(c.put(cle, rep.clone()).catch(() => {}));
      return rep;
    };
    const garde = await c.match(cle, { ignoreVary: true });
    if (!ici && garde) return garde;
    if (!garde) return prend();
    // réseau très lent : au bout de quatre secondes, la copie gardée
    const lent = new Promise(f => setTimeout(() => f(garde), 4000));
    return Promise.race([prend().then(rep => rep.ok ? rep : garde).catch(() => garde), lent]);
  })());
});
