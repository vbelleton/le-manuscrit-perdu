# Œuvres libres — musiques, bruitages et images

**Ticket #175, étape 1 — musiques (29 décembre 2026), bruitages et images (31 décembre 2026) · jeu 2.39.0**

## 1. Objet et périmètre

Ce dossier recense, pour chacun des douze niveaux du Manuscrit perdu, trois morceaux de vrais musiciens qui pourraient remplacer la musique actuelle, ainsi que dix bruitages réels et dix images de manuscrits ou de lieux. Il est purement documentaire : **aucun fichier audio ou image n'est ajouté au dépôt**, et aucun code du jeu n'est modifié.

Le premier lot (29 décembre 2026) traitait les **musiques** (sections 3 à 9). Le présent complément (31 décembre 2026) ajoute les **bruitages** (section 10) et les **images** (section 11), conformément à l'étape 1 du ticket #175.

## 2. Règles appliquées

- **Musicien réel uniquement** : toutes les pistes sont composées et jouées par des humains (Kevin MacLeod, Scott Buckley), ou sont des œuvres classiques de compositeurs réels (Bach, Beethoven, Holst). Aucune musique générée par IA.
- **Licences acceptées** : domaine public, CC0, CC BY, MIT, Apache 2.0. Toutes les pistes retenues sont sous **Creative Commons Attribution 4.0 (CC BY 4.0)**, qui autorise l'usage commercial et les modifications à condition de créditer l'auteur.
- **Licences refusées** : toute licence « NC » (non commercial), « ND » (pas de modification), ou sans licence claire. Aucune piste de ce type n'a été retenue.
- **CC BY-SA** : à signaler à part, jamais intégré directement. Voir la section 6.
- **Vérification à la source** : chaque licence, durée et instrumentation a été relevée sur la source officielle de l'auteur, pas sur un site qui recopie (détail en section 3).
- **Attribution** : le crédit est obligatoire et court ; il est prêt à copier pour chaque famille de morceaux.

## 3. Méthode de vérification

### Kevin MacLeod (Incompetech)
- Source officielle : le catalogue public de l'auteur, **https://incompetech.com/music/royalty-free/pieces.json** (catalogue interrogé le 29 décembre 2026 ; il contient 1 443 morceaux).
- Chaque fiche ci-dessous reprend les champs officiels du morceau : `title`, `length`, `license`, `isrc`, `instruments`, `bpm`, `feel` (ambiance), `description`, `url` (lien direct vers le MP3).
- Pour les 34 morceaux Incompetech retenus, le champ `license` vaut exactement `https://creativecommons.org/licenses/by/4.0/`.
- **Je n'ai pas écouté** les morceaux : les ambiances et justifications s'appuient sur les descriptions, l'instrumentation et la durée fournies par l'auteur. La vérification à l'oreille reste à faire avant toute intégration.
- **Taille des MP3 Incompetech** : elle n'est pas indiquée dans le catalogue et n'a pas été mesurée pour les 34 pistes. Deux téléchargements de contrôle montrent un débit de 320 kbit/s : « Desert City » (1 min 29) pèse 3 679 550 octets et « Clenched Teeth » (1 min 31) pèse 3 648 195 octets, soit environ 3,7 Mo pour moins d'une minute et demie. Le poids final sous 1 Mo devra donc être obtenu par réencodage ou par extraction d'une boucle, ce que la licence CC BY autorise.

### Scott Buckley
- Fiches officielles : https://www.scottbuckley.com.au/library/the-great-sea/ et https://www.scottbuckley.com.au/library/path-through-the-mountains/ (consultées le 29 décembre 2026).
- Chaque page porte la mention « This work is licensed under a Creative Commons Attribution 4.0 International License » et donne le format de crédit.
- La durée et le poids n'étant pas affichés sur la page, je les ai **mesurés** sur le MP3 officiel téléchargé à titre temporaire (ffprobe) : 4 min 42 s et 11 279 896 octets pour The Great Sea ; 5 min 21 s et 12 843 106 octets pour Path Through The Mountains (320 kbit/s). Ces fichiers ne sont pas dans le dépôt.

### Crédits à afficher
- **Incompetech** : `« Titre » Kevin MacLeod (incompetech.com), sous licence Creative Commons : Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/`. Pour les arrangements, ajouter le compositeur d'origine (Bach, Beethoven, Holst).
- **Scott Buckley** : `'Titre' by Scott Buckley – released under CC-BY 4.0. www.scottbuckley.com.au`.
- Citer un auteur ne signifie pas qu'il soutient le jeu : la page « Merci » devra le dire d'un mot.

## 4. La musique actuelle, pour mémoire

Aujourd'hui, la musique est entièrement fabriquée par le code du jeu (synthèse en direct), sans musicien. Le style change selon le niveau en mode « Une par niveau » :

| Niveau | Clé de scène | Style synthétisé actuel |
|---|---|---|
| 1. Le rêve (tout apprendre) | `tuto` | caravane |
| 2. Jérusalem | `jerusalem` | electro |
| 3. Le désert | `desert` | caravane |
| 4. La grotte | `grotte` | cristal |
| 5. La mer | `mer` | epique |
| 6. La montagne (le ciel) | `ciel` | envol |
| 7. Béthesda | `bethesda` | source |
| 8. La colline (les pains) | `pains` | festin |
| 9. Le palais bleu (Daniel) | `fosse` | nuitee |
| 10. La vallée (David) | `vallee` | pature |
| 11. Jéricho | `jericho` | marche |
| 12. Le Temple | `temple` | degres |

C'est cette piste que chaque morceau proposé viendrait remplacer ou compléter.

## 5. Les morceaux proposés, niveau par niveau

Chaque niveau reçoit trois propositions. Pour chaque morceau : auteur/compositeur, lien direct vers la source, licence exacte, durée, ambiance, puis justification.

### Niveau 1 — Le rêve (tout apprendre) (`tuto`)

Niveau d'apprentissage : la nuit, le rêve, les étoiles à attraper, les premiers gestes (courir, sauter, se baisser, ouvrir un rouleau). La musique doit accompagner sans brusquer et donner une impression de lumière douce.

#### 1.1 « Enchanted Journey »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Enchanted%20Journey.mp3) · ISRC `USUAN1100799`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 4 min 30 s
- **Ambiance** : Bright, Calming, Mystical, Uplifting, 62 bpm ; Harp
- **Pourquoi ce niveau** : Solo de harpe en plusieurs sections : le timbre est celui des psaumes et des anges, et le découpage en petits épisodes suit bien les étapes du tutoriel (chaque nouvelle leçon peut tomber sur une section).

#### 1.2 « Frozen Star »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Frozen%20Star.mp3) · ISRC `USUAN1100356`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 41 s
- **Ambiance** : Calming, Mystical, Relaxed, Uplifting, 88 bpm ; Harp, Choir, Helicons, Flutes
- **Pourquoi ce niveau** : Harpe, chœur et flûtes pour une ambiance céleste et un peu irréelle, avec des enchaînements d'accords inhabituels qui évoquent le rêve. Le titre fait écho aux étoiles que le niveau apprend à ramasser.

#### 1.3 « Dream Culture »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Dream%20Culture.mp3) · ISRC `USUAN1300046`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 34 s
- **Ambiance** : Calming, Relaxed, Uplifting, 70 bpm ; Piano, Percussion
- **Pourquoi ce niveau** : Piano « aqueux », percussions discrètes et effets inversés : c'est le morceau le plus explicitement « rêve » du lot, idéal dès l'écran d'éveil et pendant les explications.

### Niveau 2 — Jérusalem (`jerusalem`)

L'arrivée à Jérusalem : les pèlerins montaient en chantant (Psaume 122), la foule, les portes, les fouilles, les lettres de l'alphabet hébreu. Il faut de l'allégresse et un dépaysement oriental, sans folklore caricatural.

#### 2.1 « Old Road »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Old%20Road.mp3) · ISRC `USUAN1100725`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 1 min 54 s
- **Ambiance** : Driving, Suspenseful, 118 bpm ; Double Reed, Percussion
- **Pourquoi ce niveau** : L'officiel le présente comme la musique d'entrée dans un village du Moyen-Orient : batterie tribale « hustle and bustle », mélodie sinueuse et insolite. C'est exactement la première vision de la ville.

#### 2.2 « Procession of the King »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Procession%20of%20the%20King.mp3) · ISRC `USUAN1100745`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 04 s
- **Ambiance** : Intense, Uplifting, 56 bpm ; Strings
- **Pourquoi ce niveau** : Cordes seules, montée fière puis intensément émouvante : parfait pour la montée des pèlerins vers les portes et pour le côté « ville du grand Roi ».

#### 2.3 « Zanzibar »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Zanzibar.mp3) · ISRC `USUAN1500006`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 39 s
- **Ambiance** : Mystical, Bouncy, Grooving, 105 bpm ; Percussion, Marimba, Choir
- **Pourquoi ce niveau** : Percussions, marimba et chœur, énergique sans agressivité : apporte la couleur de fête et de mouvement de la foule dans les ruelles et sur les fouilles.

### Niveau 3 — Le désert (`desert`)

La terre aride et altérée du Psaume 63 : soif, solitude, rocher qui sonne creux. Le niveau est court et dépouillé ; la musique doit être lente, chaude et dépaysante.

#### 3.1 « Tabuk »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Tabuk.mp3) · ISRC `USUAN1100818`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 2 min 39 s
- **Ambiance** : Calming, Epic, Mysterious, 125 bpm ; Strings, Percussion, Flute
- **Pourquoi ce niveau** : Morceau épique et « plodding » du Moyen-Orient (cordes, percussions, flûte) : il fait marcher la caravane et soutient l'errance du héros.

#### 3.2 « Desert City »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Desert%20City.mp3) · ISRC `USUAN1100564`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 1 min 29 s
- **Ambiance** : Grooving, Mysterious, Relaxed, 86 bpm ; Percussion, Dulcimer
- **Pourquoi ce niveau** : Atmosphère moyen-orientale, douce et paisible (percussions, dulcimer) ; le compositeur indique lui-même qu'elle est facile à boucler, ce qui est précieux pour un niveau court.

#### 3.3 « Mystery Bazaar »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Mystery%20Bazaar.mp3) · ISRC `USUAN1700005`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 2 min 38 s
- **Ambiance** : Calming, Dark, Mysterious, 75 bpm ; Santur, Strings, Percussion
- **Pourquoi ce niveau** : Santur, cordes et percussions : un Orient nocturne et énigmatique qui convient au rocher creux, aux murmures et à la soif qui trouble.

### Niveau 4 — La grotte (`grotte`)

La grotte sombre, les rouleaux, les paroles de confiance (Psaume 91) : le niveau joue sur le contraste entre les ténèbres, la peur et la petite lumière. Il faut du mystère, de l'écho, une touche de merveilleux.

#### 4.1 « Frost Waltz »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Frost%20Waltz.mp3) · ISRC `USUAN1100516`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 2 min 15 s
- **Ambiance** : Calming, Mysterious, Mystical, 99 bpm ; Celesta, Glockenspiel, Basses, Cellos, Violas, Violins, French Horns
- **Pourquoi ce niveau** : Célesta et glockenspiel dans un écrin de cordes et de cors : cristallin, calme et mystérieux, comme des gouttes d'eau et des reflets dans la roche.

#### 4.2 « The Snow Queen »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/The%20Snow%20Queen.mp3) · ISRC `USUAN1100872`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 40 s
- **Ambiance** : Mysterious, Mystical, 96 bpm ; Strings, Bassoon, Bass Clarinet, Flute, Celesta, Timpani
- **Pourquoi ce niveau** : Contes et mystère : le compositeur décrit une pièce « à la fois palpitante et un peu inquiétante » qui « boucle vers le début » avec une montée à partir de 1 min 50 — taillée pour une traversée de grotte avec un moment de tension.

#### 4.3 « Willow and the Light »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Willow%20and%20the%20Light.mp3) · ISRC `USUAN1100591`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 12 s
- **Ambiance** : Mysterious, Mystical, 90 bpm ; Percussion, Harp, Flute, Voice
- **Pourquoi ce niveau** : Harpe, flûte, voix et percussions : « forêt sombre aux accents magiques », bouclable si on coupe bien ; le titre lumineux colle à la lampe et au Psaume 91.

### Niveau 5 — La mer (`mer`)

La mer en colère, les vagues qui montent aux cieux et descendent dans l'abîme (Psaume 107), l'eau qui poursuit le héros, puis le calme revenu. Il faut du souffle, du danger, puis de la délivrance.

#### 5.1 « Stormfront »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Stormfront.mp3) · ISRC `USUAN1200043`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 5 min 34 s
- **Ambiance** : Dark, Epic, Intense, Suspenseful, Unnerving, 120 bpm ; Percussion, Synths
- **Pourquoi ce niveau** : Percussions et synthés « intenses et réservés », un martèlement sans relâche : la tempête. Le morceau dure 5 min 34 et le compositeur le dit fait pour être découpé — on peut en extraire une boucle.

#### 5.2 « Clenched Teeth »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Clenched%20Teeth.mp3) · ISRC `USUAN1100705`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 1 min 31 s
- **Ambiance** : Action, Driving, Epic, Intense, 164 bpm ; Strings, Brass, Percussion
- **Pourquoi ce niveau** : Timbales, cordes, caisse claire et cors qui montent jusqu'au chaos en 1 min 31 : une lame de fond parfaite pour la phase où l'eau gagne derrière le héros.

#### 5.3 « The Great Sea »

- **Auteur / compositeur** : Scott Buckley
- **Source** : [page officielle](https://www.scottbuckley.com.au/library/the-great-sea/) · [MP3 direct](https://www.scottbuckley.com.au/library/wp-content/uploads/2024/01/TheGreatSea.mp3)
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 4 min 42 s (mesurés)
- **Ambiance** : orchestre entier, violoncelle solo puis tutti (page officielle : « grandiose, ample ») ; 11,3 Mo mesurés, 320 kbit/s
- **Pourquoi ce niveau** : Commence par un violoncelle solo doux et triste puis enfle jusqu'à l'orchestre complet : c'est le trajet même du niveau, de la tempête subie à la traversée sauvée. Nécessitera un réencodage pour passer sous 1 Mo.

### Niveau 6 — La montagne (le ciel) (`ciel`)

« Je lève mes yeux vers les montagnes » (Psaume 121), le coucher du soleil, les nuées, les étoiles nommées par Dieu (Psaume 147). Il faut de l'élévation, de l'air et de la lumière.

#### 6.1 « Skye Cuillin »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Skye%20Cuillin.mp3) · ISRC `USUAN1100346`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 13 s
- **Ambiance** : Calming, Epic, Mystical, Uplifting, 68 bpm ; Harp, Whistle, Fiddle, Synths, Strings, Choir
- **Pourquoi ce niveau** : Harpe, tin whistle, fiddle, cordes, chœur et nappes : « new age et celtique », calme, épique et mystique à la fois. Les sommets du titre et l'élévation de la mélodie portent le regard vers les montagnes.

#### 6.2 « Path Through The Mountains »

- **Auteur / compositeur** : Scott Buckley
- **Source** : [page officielle](https://www.scottbuckley.com.au/library/path-through-the-mountains/) · [MP3 direct](https://www.scottbuckley.com.au/library/wp-content/uploads/2022/10/PathThroughTheMountains.mp3)
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 5 min 21 s (mesurés)
- **Ambiance** : orchestre, thème lent et mystérieux évoquant un col de montagne ; 12,8 Mo mesurés, 320 kbit/s
- **Pourquoi ce niveau** : La page officielle dit littéralement « un morceau mystérieux, lent et ample pour orchestre évoquant des paysages fantastiques, comme une expédition dans un col magnifique et dangereux » : la montée vers le soleil couchant est déjà écrite. À réencoder pour la limite de 1 Mo.

#### 6.3 « Starry »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Starry.mp3) · ISRC `USUAN1100062`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 19 s
- **Ambiance** : Relaxed, Calming, 113 bpm ; Piano
- **Pourquoi ce niveau** : Piano seul, majeur avec un accord de sous-dominante mineur : simple et étoilé, idéal pour la séquence des étoiles à nommer et pour le crépuscule.

### Niveau 7 — Béthesda (`bethesda`)

La piscine aux cinq portiques, le malade de trente-huit ans qui attend, l'ange qui vient agiter l'eau (tradition citée dans le niveau), la guérison et le Psaume 30. Le climat est celui d'une attente longue et d'une espérance qui monte.

#### 7.1 « Ripples »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Ripples.mp3) · ISRC `USUAN1100691`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 25 s
- **Ambiance** : Calming, Mystical, Relaxed, 57 bpm ; Koto
- **Pourquoi ce niveau** : Koto (guzheng) seul, « fluide comme l'eau », calme et mystique : le ruissellement de la piscine et le recueillement de l'homme qui attend.

#### 7.2 « Reawakening »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Reawakening.mp3) · ISRC `USUAN1400017`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 34 s
- **Ambiance** : Calming, Relaxed, Uplifting, 56 bpm ; Piano, Cello
- **Pourquoi ce niveau** : Piano et violoncelle, thème doux, calme puis soulevé d'espérance : la guérison qui se lève après 38 ans d'immobilité.

#### 7.3 « Angel Share »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Angel%20Share.mp3) · ISRC `USUAN1700021`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 21 s
- **Ambiance** : Bright, Relaxed, Uplifting, 85 bpm ; Drums, Bass, Guitar, Choir
- **Pourquoi ce niveau** : Guitare, basse, batterie et chœur : démarre lentement et « monte jusqu'à une extase » ; parfait pour l'ange qui trouble l'eau et pour l'éclat de la guérison (« Lève-toi, prends ton lit, et marche »).

### Niveau 8 — La colline (les pains) (`pains`)

La foule affamée sur la colline, les cinq pains et deux poissons, le panier qui ne se vide jamais, les douze paniers de restes (Psaume 145 ; Psaume 78). Il faut de la chaleur humaine, de la joie et de l'abondance.

#### 8.1 « Master of the Feast »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Master%20of%20the%20Feast.mp3) · ISRC `USUAN1400019`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 48 s
- **Ambiance** : Bouncy, Bright, Humorous, Uplifting, 122 bpm ; Crumhorns, Lute, Guitar, Zither, Flute, Percussion
- **Pourquoi ce niveau** : « Musique de fête d'il y a très longtemps » : crumhorns, luth, cithare, flûte et percussions. Le titre (« maître du festin ») et l'ambiance disent le partage et le repas qui rassasie tous.

#### 8.2 « Carefree »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Carefree.mp3) · ISRC `USUAN1400037`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 25 s
- **Ambiance** : Bouncy, Bright, Calming, Uplifting, 96 bpm ; Ukulele, Guitar, Marimba, Glockenspiel, Percussion
- **Pourquoi ce niveau** : Ukulélé, guitare, marimba, glockenspiel et percussions : léger, rebondissant, insouciant. La joie des enfants et des groupes qui reçoivent leur pain.

#### 8.3 « Fiddles McGinty »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Fiddles%20McGinty.mp3) · ISRC `USUAN1400051`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 27 s
- **Ambiance** : Bouncy, Bright, Uplifting, 174 bpm ; Uilleann Pipes, Recorder, Guitar, Bass, Percussion
- **Pourquoi ce niveau** : Cornemuse irlandaise, flûte, guitare et percussions : un gigue endiablée, idéale quand la distribution des pains devient une fête et que le panier reste plein.

### Niveau 9 — Le palais bleu (Daniel) (`fosse`)

Babylone : le palais immense, l'or et l'ivoire, l'habit qui n'est pas le sien, le décret interdisant de prier, Daniel qui prie trois fois par jour, la fosse aux lions (Psaume 57 ; Daniel 6). Il faut de l'opulence orientale, du mystère et une tension qui monte.

#### 9.1 « Babylon »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Babylon.mp3) · ISRC `USUAN1100314`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 4 min 15 s
- **Ambiance** : Dark, Grooving, Mysterious, 104 bpm ; instruments non précisés
- **Pourquoi ce niveau** : Électronica sombre, groovy et mystérieuse : basse voilée et percussions en écho. Le titre nomme exactement le lieu ; l'étrangeté moderne donne le vertige du palais et du pouvoir démesuré.

#### 9.2 « Ibn Al-Noor »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Ibn%20Al-Noor.mp3) · ISRC `USUAN1100706`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 38 s
- **Ambiance** : Action, Eerie, Suspenseful, 100 bpm ; Plucked Strings, Bow strings, Percussion
- **Pourquoi ce niveau** : Cordes et percussion, évocateur du monde arabe : mélodie d'abord stoïque, cordes « hypnotiques », puis troisième minute dangereuse et sourde qui grandit jusqu'à l'explosion — la fosse aux lions.

#### 9.3 « Night Vigil »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Night%20Vigil.mp3) · ISRC `USUAN1900047`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 4 min 48 s
- **Ambiance** : Mystical, Somber, 54 bpm ; Choir, Flute, Basses, Cellos
- **Pourquoi ce niveau** : Chœur, flûte, basses et violoncelles : veille nocturne, mystique et grave. Pour les trois prières quotidiennes de Daniel malgré le décret, et pour la nuit passée avec les fauves.

### Niveau 10 — La vallée (David) (`vallee`)

Le jeune berger dit David : l'herbe, les moutons, le bâton, la fronde, cinq pierres, le géant Goliath (Psaume 23 ; 1 Samuel 17). Il faut du pastoral, puis du courage.

#### 10.1 « Sheep May Safely Graze - BWV 208 »

- **Auteur / compositeur** : Jean-Sébastien Bach (cantate BWV 208) ; arrangement et interprétation : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Sheep%20May%20Safely%20Graze%20-%20BWV%20208.mp3) · ISRC `USUAN1100079`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 58 s
- **Ambiance** : Bright, Uplifting, Humorous, 116 bpm ; Celesta, Harp, Vibraphone, Marimba
- **Pourquoi ce niveau** : Bach (« que les brebis paissent en sécurité ») arrangé pour célesta, harpe, vibraphone et marimba : le titre est le programme du niveau, entre troupeau gardé et joie.

#### 10.2 « Windswept »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Windswept.mp3) · ISRC `USUAN1100757`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 28 s
- **Ambiance** : Calming, Relaxed, 79 bpm ; Guitar, Strings
- **Pourquoi ce niveau** : Guitare et cordes, calme et large : la page du catalogue parle d'un « exposé des paysages » ; parfait pour la prairie et les collines plantées de moutons.

#### 10.3 « Heroic Age »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Heroic%20Age.mp3) · ISRC `USUAN1100848`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 1 min 37 s
- **Ambiance** : Action, Bright, Driving, Epic, 129 bpm ; Flutes, Clarinets, Oboes, Trombones, Tuba, Cellos, Basses, Percussion, Celesta
- **Pourquoi ce niveau** : Orchestre complet (flûtes, clarinettes, trombones, tuba, violoncelles, célesta, percussions) : action, clarté, héroïsme — le moment où le berger affronte le géant.

### Niveau 11 — Jéricho (`jericho`)

Les palmiers, la muraille immense, l'appel des cors à écouter puis à reproduire, le marche, l'écroulement de la muraille et le passage par-dessus les pierres (Psaume 114 ; Josué 6). Il faut une marche, des cuivres, une montée victorieuse.

#### 11.1 « Undaunted »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Undaunted.mp3) · ISRC `USUAN1400025`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 3 min 33 s
- **Ambiance** : Driving, Epic, Action, Intense, 95 bpm ; Percussion, Piano, Synths
- **Pourquoi ce niveau** : « Grosses caisses poussant un grand cinéma » : percussions, piano et nappes. Le battement de la marche autour de la ville.

#### 11.2 « Call to Adventure »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Call%20to%20Adventure.mp3) · ISRC `USUAN1300022`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 4 min 07 s
- **Ambiance** : Action, Bright, Bouncy, Humorous, Epic, 178 bpm ; Bass, Cello, Viola, Violin, Tuba, Trombone, Horn, Trumpet, Bassoon, Clarinet, Oboe, Flute, Percussion, Xylophone, Marimba, Celesta
- **Pourquoi ce niveau** : Très grand orchestre avec cuivres, bois, cordes, percussions, xylophone et célesta : une fanfare d'aventure, du souffle pour l'appel des cors et l'assaut final.

#### 11.3 « Egmont Overture Finale »

- **Auteur / compositeur** : Ludwig van Beethoven (ouverture Egmont, 1810) ; mixage : Kevin MacLeod, d'après des enregistrements Musopen du domaine public
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Egmont%20Overture%20Finale.mp3) · ISRC `USUAN1200070`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 1 min 44 s
- **Ambiance** : Driving, Epic, Intense, Uplifting, 150 bpm ; Orchestra
- **Pourquoi ce niveau** : Beethoven, finale de l'ouverture Egmont : entraînant, épique, intense et triomphal en 1 min 44. La muraille qui tombe et la victoire.

### Niveau 12 — Le Temple (`temple`)

Le Temple d'or et de pierre blanche, les portes qui s'élèvent (Psaume 24), le zèle qui dévore (Psaume 69), la louange avec danse, cordes et flûtes (Psaume 150), les marchands et les mensonges à démasquer. Il faut de la majesté sacrée et de l'ancienneté.

#### 12.1 « Thaxted (Holst) »

- **Auteur / compositeur** : Gustav Holst (1921) ; arrangement : Kevin MacLeod (2006)
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Thaxted.mp3) · ISRC `USUAN1100051`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 2 min 33 s
- **Ambiance** : Uplifting, Epic, 57 bpm ; Full Orchestra
- **Pourquoi ce niveau** : Gustav Holst (1921), orchestre complet, arrangeur Kevin MacLeod : ample, lumineux, solennel. Pour l'arrivée dans la maison de Dieu et les portes qui s'élèvent.

#### 12.2 « Virtutes Vocis »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Virtutes%20Vocis.mp3) · ISRC `USUAN1100800`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 4 min 19 s
- **Ambiance** : Calming, Mystical, Somber, Uplifting, 56 bpm ; Voice
- **Pourquoi ce niveau** : Voix seule sans paroles, inspirée de la musique sacrée du XIe siècle : prière ancienne, recueillie et pourtant portée vers le haut. Pour la louange et le silence du sanctuaire.

#### 12.3 « Second Coming - no percussion »

- **Auteur / compositeur** : Kevin MacLeod
- **Source** : [MP3 direct officiel](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Second%20Coming%20-%20no%20percussion.mp3) · ISRC `USUAN1100674`
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Durée** : 2 min 12 s
- **Ambiance** : Epic, Uplifting, 64 bpm ; Orchestra
- **Pourquoi ce niveau** : Orchestre seul, « large et inspirant », construit en boucle sans percussion : majesté et continuité pour le parcours dans le Temple d'or.

## 6. Licences écartées ou signalées à part

- **NC, ND, licences floues** : aucune œuvre de ce type n'a été retenue dans ce dossier.
- **CC BY-SA** : aucun morceau proposé ci-dessus n'est en CC BY-SA. Les enregistrements classiques disponibles sur Wikimedia Commons sont fréquemment publiés sous CC BY-SA 3.0 ou 4.0 ; ils ont donc été écartés du tableau. Si un enregistrement précis en CC BY-SA semblait indispensable, il devrait être listé ici, hors sélection, et ne jamais être intégré sans l'accord explicite des auteurs du jeu.
- **Image en CC BY-SA signalée (non retenue)** : pour le niveau 7 (Béthesda), la photo « Pool of Bethesda, 2019 (01).jpg » de Bahnfrend (Wikimedia Commons, 6016 × 4016, travail personnel, 24 avril 2019) est publiée sous CC BY-SA 4.0 : https://creativecommons.org/licenses/by-sa/4.0/. Page source : https://commons.wikimedia.org/wiki/File:Pool_of_Bethesda,_2019_(01).jpg. Elle montre les ruines de la piscine et pourrait illustrer le niveau, mais le partage à l'identique empêche de l'intégrer sans accord explicite des auteurs du jeu.

## 7. Points à contrôler avant toute intégration (étape 2)

- **Poids < 1 Mo** : règle du ticket. Aucune piste n'est garantie sous 1 Mo en l'état. Scott Buckley : 11,3 et 12,8 Mo mesurés en 320 kbit/s. Incompetech : les deux échantillons mesurés sont à 320 kbit/s et pèsent environ 3,7 Mo pour 1 min 30 (voir section 3) ; les 34 pistes sont donc vraisemblablement toutes au-dessus de 1 Mo. Un réencodage OGG/MP3 à débit réduit ou une boucle extraite sera nécessaire pour chaque morceau retenu.
- **Boucles** : plusieurs titres sont faits pour boucler (Desert City, The Snow Queen, Willow and the Light si on coupe bien, Second Coming sans percussion). Les autres demanderont un point de boucle ou un fondu.
- **Chargement après l'ouverture** : les fichiers devront être chargés après l'écran de démarrage, pas dans le HTML initial.
- **Écoute réelle** : je n'ai pas pu écouter dans cet environnement. Les bons mots de l'auteur (« entraînant », « joyeux ») ne remplacent pas une écoute sur téléphone et casque.
- **Musique et voix** : vérifier que la musique ne gêne pas les voix des versets et le réglage « Musique » existant.

## 8. Ce qui n'a pas été testé ni fait

- Aucun fichier audio ou image ajouté au dépôt, aucun code modifié, aucun essai en jeu.
- Aucune écoute des morceaux ni des bruitages ; aucune vérification d'oreille des boucles, volumes ou fondus.
- Aucune relecture visuelle des images dans une mise en page du jeu ; les licences, formats et dimensions ont été vérifiés, pas le rendu final.
- Les licences des musiques ont été lues à la source le 29 décembre 2026, celles des bruitages et des images le 31 décembre 2026 ; elles peuvent évoluer, il faudra les revérifier au moment de l'intégration.

## 9. Exemples de crédits par niveau

À titre d'exemple, si le niveau de la mer utilisait « The Great Sea » : `'The Great Sea' by Scott Buckley – released under CC-BY 4.0. www.scottbuckley.com.au`. Si le niveau du Temple utilisait « Thaxted (Holst) » : `« Thaxted (Holst) » Gustav Holst (1921), arrangé par Kevin MacLeod (incompetech.com), sous licence Creative Commons : Attribution 4.0`. La page « Merci » reprendra ces lignes avec les liens.

---

## 10. Dix bruitages réels (ajout du 31 décembre 2026)

### Méthode

Dix prises de son réelles, aucune bibliothèque générée par IA. Chaque fiche a été vérifiée sur sa page Freesound le 31 décembre 2026 : auteur affiché, licence exacte, durée, format et poids. Neuf sont en **CC0 1.0**, une en **CC BY 3.0**. Je ne les ai pas écoutées : l'ambiance et l'usage s'appuient sur les descriptions des auteurs ; une écoute et un découpage restent à faire avant intégration. Les liens pointent vers la fiche source (le téléchargement se fait après connexion à Freesound) ; aucun fichier n'est ajouté au dépôt.

### 10.1 Shofar — « medium [2018-08-01 140749]-2.aif »

- **Auteur** : shogood_shofar (compte Freesound)
- **Source** : https://freesound.org/people/shogood_shofar/sounds/435893/
- **Licence** : CC BY 3.0 — https://creativecommons.org/licenses/by/3.0/
- **Durée / format** : 3,67 s · AIFF, 44,1 kHz, 24 bits, mono, 474 Ko
- **Ambiance** : coup de corne de bélier isolé, sans accompagnement (description de l'auteur : « Solo recording of shofar (ram's horn) blasts »)
- **Pourquoi / usage** : niveau 11 (Jéricho), au moment des cornes devant la muraille ; aussi niveau 12 (Temple), annonce ou victoire. C'est le seul bruitage retenu qui exige une attribution.

### 10.2 Pas sur pierre — « Hiking Boot Footsteps on Stone »

- **Auteur** : Fission9 (compte Freesound)
- **Source** : https://freesound.org/people/Fission9/sounds/521590/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 3,55 s · WAV, 48 kHz, 24 bits, mono, 499 Ko
- **Ambiance** : six pas sur pierre avec des chaussures de randonnée, séparés d'environ 250 ms ; enregistré au Zoom H4n Pro le 6 juin 2020, monté dans Audacity
- **Pourquoi / usage** : pas sur pierre à Jérusalem, au Temple ou dans la grotte ; découper les pas un par un. Les chaussures de randonnée peuvent être un anachronisme pour un héros en sandales : à vérifier à l'écoute.

### 10.3 Parchemin déroulé — « Parchment - Unroll »

- **Auteur** : Vrymaa (compte Freesound)
- **Source** : https://freesound.org/people/Vrymaa/sounds/753282/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 23,09 s · WAV, 48 kHz, 16 bits, mono, 2,1 Mo
- **Ambiance** : vieux parchemin raidi que l'on déroule, sans bruit de fond ; l'auteur indique l'avoir fabriqué avec une feuille de bambou séchée et enregistré dans une collection de restauration de manuscrits
- **Pourquoi / usage** : les parchemins du jeu, les questions et les rouleaux ; n'en garder qu'un geste court, car la prise dure 23 s.

### 10.4 Eau vive — « Rushing Stream River Water »

- **Auteur** : RyanKingArt (compte Freesound)
- **Source** : https://freesound.org/people/RyanKingArt/sounds/726522/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 1 min 0,77 s · M4a, 44,1 kHz, 149 kbit/s, stéréo, 1,1 Mo
- **Ambiance** : ruisseau ou rivière qui coule, selon la description et l'écoute visuelle de la forme d'onde
- **Pourquoi / usage** : eau vive pour Béthesda, les sources, les ruisseaux et la mer ; à boucler ou à couper.

### 10.5 Dalle de pierre — « Stone Slab Door Grinding - Heavy Rock Scrape (Mono) »

- **Auteur** : NahuelMartinez (compte Freesound)
- **Source** : https://freesound.org/people/NahuelMartinez/sounds/844329/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 16,85 s · WAV, 48 kHz, 24 bits, mono, 2,3 Mo
- **Ambiance** : lourde dalle de pierre qui glisse en arrachant la roche, du type porte de donjon
- **Pourquoi / usage** : ouverture d'une grotte ou d'une porte de pierre, bloc déplacé devant le tombeau ; convient aussi à la grotte et au Temple.

### 10.6 Porte en bois — « Gate door drawbridge wooden creaky opens closes hinge.wav »

- **Auteur** : WavJunction.com (compte Freesound)
- **Source** : https://freesound.org/people/WavJunction.com/sounds/456763/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 7,34 s · WAV, 48 kHz, 24 bits, stéréo, 2,0 Mo
- **Ambiance** : vieille porte de ferme en bois à deux gros gonds, qui s'ouvre et se referme ; enregistrée à Cody, dans le Wyoming ; utilisable comme porte ou pont-levis
- **Pourquoi / usage** : portes en bois des maisons, du palais ou de la ville ; ne garder qu'un seul mouvement.

### 10.7 Marché et foule — « R08-42-Market Scene.wav »

- **Auteur** : craigsmith (compte Freesound) ; archive de la bibliothèque d'effets de Hollywood, années 1930-1960, transférée par USC Cinema
- **Source** : https://freesound.org/people/craigsmith/sounds/486191/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 10,82 s · WAV, 48 kHz, 24 bits, mono, 4,2 Mo
- **Ambiance** : groupe de femmes et d'hommes qui parlent, hommes qui crient ; l'auteur propose lui-même cette prise pour une scène de marché
- **Pourquoi / usage** : foule de Jérusalem ou marché ; l'enregistrement d'époque a un fond de bruit et des voix probablement anglaises, à vérifier et à mixer très bas derrière les voix françaises. L'auteur d'origine n'est pas nommé dans l'archive.

### 10.8 Poterie brisée — « Breaking pot short »

- **Auteur** : anna_bliss (compte Freesound)
- **Source** : https://freesound.org/people/anna_bliss/sounds/810043/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 2,67 s · WAV, 48 kHz, 16 bits, mono, 250 Ko
- **Ambiance** : un seul choc, une poterie qui se brise
- **Pourquoi / usage** : jarres et poteries des maisons, niveau 8 (pains) ou niveau 9 (fosse) ; à utiliser avec parcimonie.

### 10.9 Orage et pluie — « THUNDERSTORM & RAIN »

- **Auteur** : SamuelGremaud (compte Freesound)
- **Source** : https://freesound.org/people/SamuelGremaud/sounds/429189/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 2 min 30,71 s · WAV, 48 kHz, 32 bits, stéréo, 55,2 Mo
- **Ambiance** : gros orage avec pluie, enregistré à Monieux, dans le Vaucluse, au Zoom H4n Pro
- **Pourquoi / usage** : mer démontée ou montagne ; c'est de loin le fichier le plus lourd et le plus long : il faudra extraire un coup de tonnerre, boucler la pluie et compresser.

### 10.10 Feu de camp — « fire crackling loop.wav »

- **Auteur** : soundofsong (compte Freesound)
- **Source** : https://freesound.org/people/soundofsong/sounds/650574/
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Durée / format** : 5,03 s · WAV, 44,1 kHz, 16 bits, stéréo, 867 Ko
- **Ambiance** : feu de camp extérieur la nuit, bouclé par l'auteur dans REAPER, avec un léger égaliseur
- **Pourquoi / usage** : halte nocturne, torche ou feu de camp ; boucle courte à tester pour vérifier l'absence de clic.

### Crédit à afficher pour les bruitages

- **CC0** : aucune attribution exigée ; par respect et pour la page « Merci », créditer « Auteur (Freesound), CC0 ».
- **Shofar (CC BY 3.0)** : « medium [2018-08-01 140749]-2.aif » par shogood_shofar, Freesound, sous licence CC BY 3.0 — https://creativecommons.org/licenses/by/3.0/ (modifié : extrait, si le jeu le coupe).

## 11. Dix images de manuscrits ou de lieux (ajout du 31 décembre 2026)

### Méthode

Quatre manuscrits du Metropolitan Museum of Art (Open Access, CC0 1.0), deux photos Wikimedia Commons en CC0, trois en domaine public et une en CC BY 4.0. Toutes les licences et les métadonnées ont été relevées le 31 décembre 2026 sur la page officielle du Met ou la page du fichier Commons. Aucune image générée par IA, aucune image en CC BY-SA dans la sélection ; la photo de Béthesda en CC BY-SA 4.0 est signalée au point 6. Les images ne sont pas dans le dépôt.

### 11.1 Bible — Metropolitan Museum of Art, 31.134.9

- **Titre / origine** : « Bible », France, vers 1235 ; tempera, encre et feuille de métal sur parchemin ; reliure de cuir ; 16,5 × 24,1 cm ouverte
- **Auteur** : atelier français anonyme ; don « Bequest of Gwynne M. Andrews, 1930 »
- **Source** : https://www.metmuseum.org/art/collection/search/467422 · image directe : https://images.metmuseum.org/CRDImages/md/original/sf31-134-9s8.JPG
- **Licence** : Open Access, CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Pourquoi / usage** : petit manuscrit portable richement enluminé ; pour le lexique et la récompense du niveau 12 (Temple) ou du niveau 2 (Jérusalem).

### 11.2 Bible hébraïque — Metropolitan Museum of Art, 2018.59

- **Titre / origine** : « Hebrew Bible », Espagne, 1300-1350 (avant 1366) ; encre, tempera et or sur parchemin ; reliure de cuir ; 476 folios, 23,7 × 20,1 cm
- **Auteur** : atelier espagnol anonyme ; The Cloisters Collection, 2018
- **Source** : https://www.metmuseum.org/art/collection/search/773026 · image directe : https://images.metmuseum.org/CRDImages/cl/original/DP-15507-001.jpg
- **Licence** : Open Access, CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Pourquoi / usage** : texte hébreu enluminé ; pour le niveau 1 (le rêve et les lettres hébraïques) et le lexique.

### 11.3 Feuille de Bible — Metropolitan Museum of Art, 1994.539

- **Titre / origine** : « Manuscript Leaf from a Bible », France du Nord, vers 1280-1300 ; tempera et or sur parchemin ; 43,3 × 27 cm
- **Auteur** : atelier français anonyme ; don de Mr. et Mrs. William D. Wixom, 1994
- **Source** : https://www.metmuseum.org/art/collection/search/466281 · image directe : https://images.metmuseum.org/CRDImages/md/original/sf1994-539s1.jpg
- **Licence** : Open Access, CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Pourquoi / usage** : grande feuille enluminée lisible en vignette ; pour la récompense de fin de niveau ou le lexique.

### 11.4 Épître aux Éphésiens — Metropolitan Museum of Art, 1998.538.2

- **Titre / origine** : « Manuscript Leaf with the Opening of the Epistle of Saint Paul to the Ephesians, from a Bible », France, vers 1300 ; tempera et or sur parchemin ; 40,3 × 26,7 cm
- **Auteur** : atelier français anonyme ; don de Mr. et Mrs. William D. Wixom, 1998
- **Source** : https://www.metmuseum.org/art/collection/search/470122 · image directe : https://images.metmuseum.org/CRDImages/md/original/sf1998-538-2s1.jpg
- **Licence** : Open Access, CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Pourquoi / usage** : ouverture de l'épître avec une grande lettrine ; pour la récompense de Jérusalem ou du Temple et pour le lexique.

### 11.5 Qumrân — Bukvoed, CC BY 4.0

- **Titre / origine** : « Qumran-2-37.jpg », parc national de Qumrân, Israël, 1er octobre 2010 ; 2355 × 1577 px, 525 Ko
- **Auteur** : Bukvoed (Wikimedia Commons, travail personnel)
- **Source** : https://commons.wikimedia.org/wiki/File:Kumran-2-37.jpg · image directe : https://upload.wikimedia.org/wikipedia/commons/d/dc/Kumran-2-37.jpg
- **Licence** : CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/
- **Pourquoi / usage** : falaises et grottes du désert de Qumrân ; pour situer le niveau 3 (désert) et le niveau 4 (grotte des manuscrits). Attribution obligatoire : « Bukvoed, CC BY 4.0 ».

### 11.6 Mont Sinaï — Mabdalla, domaine public

- **Titre / origine** : « MtSinaiJune2006.JPG », lever de soleil sur le mont Sinaï, Égypte, juin 2006 ; 2048 × 1536 px, 770 Ko
- **Auteur** : Mabdalla (Wikimedia Commons, travail personnel)
- **Source** : https://commons.wikimedia.org/wiki/File:MtSinaiJune2006.JPG · image directe : https://upload.wikimedia.org/wikipedia/commons/8/8a/MtSinaiJune2006.JPG
- **Licence** : domaine public (œuvre déposée par son auteur sur Wikimedia Commons) — https://creativecommons.org/publicdomain/mark/1.0/
- **Pourquoi / usage** : montée vers Dieu et lumière du sommet ; pour le niveau 6 (montagne).

### 11.7 Vallée d'Éla — Wilson44691, CC0

- **Titre / origine** : « Valley of Elah from Tel Azeka.jpg », vallée d'Éla vue du sommet de Tel Azéqa, 13 avril 2014 ; 3872 × 2208 px, 6,6 Mo
- **Auteur** : Wilson44691 (Wikimedia Commons, travail personnel)
- **Source** : https://commons.wikimedia.org/wiki/File:Valley_of_Elah_from_Tel_Azeka.jpg · image directe : https://upload.wikimedia.org/wikipedia/commons/9/9e/Valley_of_Elah_from_Tel_Azeka.jpg
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Pourquoi / usage** : paysage du combat de David et Goliath ; pour le niveau 10 (vallée).

### 11.8 Tell es-Sultan (Jéricho) — Fullo88, domaine public

- **Titre / origine** : « Tell es-sultan.jpg », vue aérienne du site archéologique de Jéricho, 5 mars 2008 ; 2995 × 1891 px, 1,8 Mo
- **Auteur** : Fullo88 (Wikipédia italien, travail personnel, transféré sur Wikimedia Commons)
- **Source** : https://commons.wikimedia.org/wiki/File:Tell_es-sultan.jpg · image directe : https://upload.wikimedia.org/wikipedia/commons/f/f4/Tell_es-sultan.jpg
- **Licence** : domaine public (œuvre déposée par son auteur) — https://creativecommons.org/publicdomain/mark/1.0/
- **Pourquoi / usage** : la colline de Jéricho et ses remparts ; pour le niveau 11 (Jéricho).

### 11.9 Mur occidental — Berthold Werner, domaine public

- **Titre / origine** : « Jerusalem Western Wall BW 1.JPG », mur occidental, Jérusalem, 11 novembre 2008 ; 3752 × 2476 px, 4,3 Mo
- **Auteur** : Berthold Werner (Wikimedia Commons, travail personnel)
- **Source** : https://commons.wikimedia.org/wiki/File:Jerusalem_Western_Wall_BW_1.JPG · image directe : https://upload.wikimedia.org/wikipedia/commons/c/cd/Jerusalem_Western_Wall_BW_1.JPG
- **Licence** : domaine public (œuvre déposée par son auteur) — https://creativecommons.org/publicdomain/mark/1.0/
- **Pourquoi / usage** : le mur de Jérusalem ; pour le niveau 2 (Jérusalem) et le niveau 12 (Temple).

### 11.10 Mont du Temple — Rudko, CC0

- **Titre / origine** : « Jerusalem 08.08.2011 14-04-17.JPG », esplanade du Temple, Jérusalem, 8 août 2011 ; 4288 × 2848 px, 6,1 Mo
- **Auteur** : Rudko (Wikimedia Commons, travail personnel)
- **Source** : https://commons.wikimedia.org/wiki/File:Jerusalem_08.08.2011_14-04-17.JPG · image directe : https://upload.wikimedia.org/wikipedia/commons/d/d3/Jerusalem_08.08.2011_14-04-17.JPG
- **Licence** : CC0 1.0 — https://creativecommons.org/publicdomain/zero/1.0/
- **Pourquoi / usage** : l'esplanade du Temple et ses bassins de purification ; pour le niveau 12 (Temple).

### Crédit à afficher pour les images

- **Met Open Access** : « Nom du manuscrit, Metropolitan Museum of Art, domaine public (CC0) — lien ».
- **Photos domaine public / CC0** : « Auteur, titre, Wikimedia Commons, domaine public (ou CC0) — lien ».
- **Qumrân (CC BY 4.0)** : « Qumran-2-37.jpg, Bukvoed, Wikimedia Commons, CC BY 4.0 — lien » (obligatoire, modification signalée si recadrage).

## 12. Points à contrôler avant toute intégration (étape 2) — bruitages et images

- **Écoute** : aucun bruitage n'a été écouté ; vérifier le fond, les voix anglaises du marché, l'anachronisme des chaussures de randonnée et la boucle du feu.
- **Poids** : l'orage pèse 55,2 Mo et dure 2 min 30 ; le parchemin 23 s et 2,1 Mo ; un découpage et un réencodage seront nécessaires.
- **Recadrage et lisibilité** : les photos de lieux font 2048 à 4288 px de large ; les manuscrits du Met sont des fichiers d'exposition lourds, à produire en vignettes légères. Aucun rendu dans le jeu n'a été contrôlé.
- **Attributions** : le shofar (CC BY 3.0) et Qumrân (CC BY 4.0) exigent un crédit visible et un lien ; toutes les autres images et sons peuvent être crédités par courtoisie.
- **Licences à revérifier** : le 31 décembre 2026, sur les pages sources, juste avant l'étape 2.
