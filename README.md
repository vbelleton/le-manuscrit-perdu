# Le manuscrit perdu

Jeu d'aventure web en 3D autour des Psaumes, pour les adolescents.

- **Jouer :** ouvrir `index.html` dans un navigateur, avec une connexion internet (les moteurs et les polices sont chargés en ligne).
- **Versions :** le numéro est dans `VERSION`, les changements dans `HISTORIQUE.md`.
- `construction/` : les scripts et sources qui fabriquent `index.html`, dont les voix.
- `essais/` : les robots qui rejouent les niveaux (Playwright).

## Crédits
- Moteurs : [Phaser](https://phaser.io) et [Three.js](https://threejs.org), licence MIT.
- Texte biblique : Louis Segond 1910, domaine public.
- Voix de synthèse : Qwen3-TTS, licence Apache 2.0.
- Dessins : FLUX.2 klein 4B, licence Apache 2.0.
- Musiques et bruitages : fabriqués par le code du jeu.
- Table des manettes : version condensée de [SDL_GameControllerDB](https://github.com/mdqinc/SDL_GameControllerDB), licence zlib, © Sam Lantinga.
