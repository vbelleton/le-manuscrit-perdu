// Mode hors ligne du Manuscrit perdu (demande de Jonathan).
// Après une première visite en ligne, le jeu se relance sans connexion :
// la page, le moteur, les polices, les décors peints et les psaumes audio
// visités sont gardés dans le cache du navigateur, sur l'appareil.
// Stratégie prudente : réseau d'abord pour la page (les nouvelles versions
// arrivent dès qu'on est en ligne), cache d'abord pour les fichiers qui ne
// changent pas (décors, audio, moteur, polices), rafraîchis en arrière-plan.
const CACHE = 'manuscrit-perdu-v1';
const ESSENTIELS = [
  './',
  'index.html',
  'manifest.json',
  'icone.png',
  'psaumes.json',
  'VERSION',
  'https://cdn.jsdelivr.net/npm/phaser@4.3.0/dist/phaser.min.js',
  'https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Lalezar&family=Rubik:wght@400;500;700&family=GFS+Didot&family=Cinzel:wght@700&family=Noto+Sans+Syriac:wght@700&display=swap'
];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE)
      // Un fichier essentiel manquant ne doit pas empêcher l'installation.
      .then(c => Promise.allSettled(ESSENTIELS.map(u => c.add(u))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(noms => Promise.all(noms
        .filter(n => n.startsWith('manuscrit-perdu-') && n !== CACHE)
        .map(n => caches.delete(n))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const page = req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('index.html');
  if (page) {
    // Réseau d'abord : en ligne, on a toujours la dernière version du jeu.
    e.respondWith(
      fetch(req)
        .then(rep => {
          const copie = rep.clone();
          caches.open(CACHE).then(c => c.put('index.html', copie));
          return rep;
        })
        .catch(() => caches.match('index.html').then(r => r || caches.match('./')))
    );
    return;
  }
  // Le reste : cache d'abord (hors ligne immédiat), rafraîchi en arrière-plan.
  e.respondWith(
    caches.match(req).then(enCache => {
      const reseau = fetch(req).then(rep => {
        if (rep && (rep.ok || rep.type === 'opaque')) {
          const copie = rep.clone();
          caches.open(CACHE).then(c => c.put(req, copie));
        }
        return rep;
      }).catch(() => enCache);
      return enCache || reseau;
    })
  );
});
