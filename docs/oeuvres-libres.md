# Œuvres libres — volet musiques

**Ticket #175, étape 1 (volet musiques) · relevé du 29 décembre 2026 · jeu 2.28.7**

## 1. Objet et périmètre

Ce dossier recense, pour chacun des douze niveaux du Manuscrit perdu, trois morceaux de vrais musiciens qui pourraient remplacer la musique actuelle. Il est purement documentaire : **aucun fichier audio (.mp3, .ogg, .wav) n'est ajouté au dépôt**, et aucun code du jeu n'est modifié.

Le ticket #175 demande aussi dix bruitages et dix images de manuscrits ou de lieux. Ce lot ne traite que le volet **musiques** ; bruitages et images sont laissés à un lot suivant.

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

## 7. Points à contrôler avant toute intégration (étape 2)

- **Poids < 1 Mo** : règle du ticket. Aucune piste n'est garantie sous 1 Mo en l'état. Scott Buckley : 11,3 et 12,8 Mo mesurés en 320 kbit/s. Incompetech : les deux échantillons mesurés sont à 320 kbit/s et pèsent environ 3,7 Mo pour 1 min 30 (voir section 3) ; les 34 pistes sont donc vraisemblablement toutes au-dessus de 1 Mo. Un réencodage OGG/MP3 à débit réduit ou une boucle extraite sera nécessaire pour chaque morceau retenu.
- **Boucles** : plusieurs titres sont faits pour boucler (Desert City, The Snow Queen, Willow and the Light si on coupe bien, Second Coming sans percussion). Les autres demanderont un point de boucle ou un fondu.
- **Chargement après l'ouverture** : les fichiers devront être chargés après l'écran de démarrage, pas dans le HTML initial.
- **Écoute réelle** : je n'ai pas pu écouter dans cet environnement. Les bons mots de l'auteur (« entraînant », « joyeux ») ne remplacent pas une écoute sur téléphone et casque.
- **Musique et voix** : vérifier que la musique ne gêne pas les voix des versets et le réglage « Musique » existant.

## 8. Ce qui n'a pas été testé ni fait

- Aucun fichier audio ajouté au dépôt, aucun code modifié, aucun essai en jeu.
- Aucune écoute des morceaux ; aucune vérification d'oreille de la boucle.
- Le volet bruitages (10) et le volet images (10) du ticket #175 ne sont pas traités.
- Les licences ont été lues à la source le 29 décembre 2026 ; elles peuvent évoluer, il faudra les revérifier au moment de l'intégration.

## 9. Exemples de crédits par niveau

À titre d'exemple, si le niveau de la mer utilisait « The Great Sea » : `'The Great Sea' by Scott Buckley – released under CC-BY 4.0. www.scottbuckley.com.au`. Si le niveau du Temple utilisait « Thaxted (Holst) » : `« Thaxted (Holst) » Gustav Holst (1921), arrangé par Kevin MacLeod (incompetech.com), sous licence Creative Commons : Attribution 4.0`. La page « Merci » reprendra ces lignes avec les liens.
