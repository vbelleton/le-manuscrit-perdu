# Relecture des dialogues, des textes et des pauses

Proposition de relecture. Aucun texte du jeu, aucun fichier audio et aucun code n’ont été modifiés.

- Jeu relu : `main`, version **2.28.2** (commit `7e7e062`), fichier joué `index.html`.
- Texte biblique de référence : Louis Segond 1910, comme dans le jeu.
- Tickets liés : [#118](https://github.com/vbelleton/le-manuscrit-perdu/issues/118), [#132](https://github.com/vbelleton/le-manuscrit-perdu/issues/132), [#87](https://github.com/vbelleton/le-manuscrit-perdu/issues/87), [#47](https://github.com/vbelleton/le-manuscrit-perdu/issues/47), [#52](https://github.com/vbelleton/le-manuscrit-perdu/issues/52), [#116](https://github.com/vbelleton/le-manuscrit-perdu/issues/116), [#1](https://github.com/vbelleton/le-manuscrit-perdu/issues/1), [#123](https://github.com/vbelleton/le-manuscrit-perdu/issues/123), [#53](https://github.com/vbelleton/le-manuscrit-perdu/issues/53).
- Les sources sous `construction/` ne sont pas toutes alignées sur `index.html`. L’inventaire suit le jeu publié.

Les voix sont générées hors du dépôt avec Qwen3-TTS. Une modification de texte demande une nouvelle prise pour le personnage qui parle. Les voix de Jésus et du narrateur restent en place, sauf défaut net ou texte changé : dans ce cas, la colonne « Voix » le dit.

Les pauses ci-dessous sont des **planchers calculés dans le code**. La scène attend aussi la fin de la voix, puis un silence. L’écoute réelle n’a pas été faite.

## Comment les pauses sont définies

### Cinématiques (`cinema`)

Chaque réplique a une durée minimale :

`(grec ? 2600 : 0) + max(ms indiqué, 1500 + longueur × 64) + (nouveau décor ? 1100 : 0)`

Ensuite le jeu attend la fin de la voix, puis un silence de `900 + REGL.silence × 800`. Avec `REGL.silence = 1`, ce silence vaut **1700 ms** après chaque réplique.

Si la réplique a un texte grec (`g`) :

- le grec s’affiche tout de suite ;
- la voix française part après **1700 ms** ;
- le passage du grec au français dure **1500 ms**, à partir de 1500 ms.

Un `ms` plus petit que `1500 + longueur × 64` est ignoré. Exemples : le défi du bus (`ms: 700` ou `500`) et la réponse du rêve (`ms: 1800`) sont relevés par cette formule.

La chambre sans texte a `ms: 4200`, plus 1100 ms de nouveau décor, soit un plancher de **5300 ms**, puis 1700 ms de silence.

### Phrases en jeu (`dit`)

- Durée : `max(ms demandé, 1700 + longueur × 68)`.
- Dans le désert, cette durée est multipliée par **0,78**.
- Une consigne sans voix de plus de 95 caractères est coupée en morceaux (`morceaux_`).
- Après une phrase parlée : silence de `REGL.silence × 1000` = **1000 ms**.
- Après un texte sans voix : **500 ms**.
- Si la voix dure plus longtemps que le plancher, la file attend encore, jusqu’à 12 s de plus, par pas de 250 ms.

### Autres délais utiles

- Paroles de camarades à Jérusalem (`parole`) : le `dure` demandé est relevé par la même formule que `dit`. « Coucou ! » demandé à 1500 ms dure au moins **2244 ms**, plus 1000 ms.
- Béthesda : Jésus parle 1500 ms après le début de la guérison ; le narrateur arrive 4300 ms après ce même début, donc **2800 ms** après le lancement de la voix de Jésus.
- Temple : la citation de Jean 2.16 part **4200 ms** après le renversement des tables, sans locuteur.
- Boss : `dit('Non, je m’en souviens !', 1700)` est relevé à **3264 ms**, puis le verset attend la fin de cette phrase.
- Ponctuation envoyée à la voix (`dire`) : `…` devient `, ` ; les guillemets et parenthèses sont retirés ; `Jean 5.5` devient `Jean 5, verset 5`. Les points de suspension du texte affiché deviennent donc des virgules pour la synthèse.

### Ce qui a déjà bougé depuis les tickets

- [#123](https://github.com/vbelleton/le-manuscrit-perdu/issues/123) : le héros dit déjà « Non, je m’en souviens ! » avant le verset, au duel et au boss. Le changement de voix reste audible, mais la phrase de transition est en place.
- [#52](https://github.com/vbelleton/le-manuscrit-perdu/issues/52) : « Continuer » pendant une voix demande un second appui (« Encore un appui pour passer »). « Passer » demande une confirmation de 3,5 s. Un appui trop tôt (moins de 900 ms) est ignoré.
- [#1](https://github.com/vbelleton/le-manuscrit-perdu/issues/1) : « Coucou ! » est la première phrase du camarade `eleve`, avec une voix.
- [#47](https://github.com/vbelleton/le-manuscrit-perdu/issues/47) : le duel affiche encore « Que lui réponds-tu ? « Il est écrit… » ».

## Priorités

| Priorité | Sujet | Pourquoi |
| --- | --- | --- |
| P1 | Rêve de Jéricho | Le héros parle des langues ; Jésus répond par la question de Bartimée (Marc 10.51). L’échange ne tient pas. |
| P1 | Rêve du Temple | Jésus récite Luc 24.44 en entier (118 caractères). Le plancher dépasse 12 s avant même la voix. |
| P1 | Citation du Temple sans locuteur | Jean 2.16 est dite sans `qui: 'jesus'`. |
| P1 | « Suis-moi. » | `ms: 5200` pour neuf caractères, puis 1700 ms de silence. |
| P1 | Réponse à la tempête | « Pourquoi cette tempête ? » reçoit Jean 13.7, dit à Pierre pendant le lavement des pieds. |
| P2 | Silence fixe de 1700 ms | Même silence après une question, une réponse courte ou un changement de décor. |
| P2 | Chambre muette | Plancher 5300 ms, puis 1700 ms, sans parole. |
| P2 | Textes trop longs (#132) | Jarres, Jéricho, Béthesda, prière, Luc 24.44, Matthieu 25.40. |
| P2 | « Que lui réponds-tu ? » (#47) | La question de Jésus n’a pas pris cette place. |
| P3 | Pains | Le héros dit la phrase des disciples, puis l’enfant donne encore les pains. |
| P3 | Ruth | « Parce que je t’aime » n’est pas dans Ruth 1. |
| P3 | Anges | La brebis perdue arrive sans être nommée, juste après le Psaume 8. |
| P3 | Béthesda, minutage | 2800 ms entre Jésus et le narrateur, à vérifier à l’oreille. |
| P4 | Prononciation | « est » (#116), noms propres, chiffres. Non écouté. |
| P4 | Camarades (#1) | « Coucou ! » est en place ; quelques phrases restent hors du voyage. |

## Règle de pause proposée

À appliquer seulement après relecture, sans toucher aux voix tant que le texte ne change pas.

| Cas | Aujourd’hui | Proposition |
| --- | --- | --- |
| Silence après une réplique de cinématique | 1700 ms, toujours | 900 ms après une réplique courte ; 1200 ms après une question ; 1600 ms seulement au changement de décor |
| Silence après une phrase parlée en jeu | 1000 ms | 700 ms |
| Silence après une consigne sans voix | 500 ms | 500 ms, inchangé |
| Plancher d’une réplique de cinématique | `1500 + longueur × 64` | `1100 + longueur × 55`, pour que les phrases courtes ne restent pas à l’écran après la voix |
| Plancher d’une phrase en jeu | `1700 + longueur × 68` | `1300 + longueur × 58` |
| Réplique grecque | +2600 ms de plancher, voix à 1700 ms | garder le grec 1200 ms, lancer la voix à 1200 ms, plancher +1800 ms |

Les valeurs de la colonne « Pause proposée » suivent cette règle, sauf indication contraire.

## Inventaire et propositions, niveau par niveau

Légende de la colonne Voix : **non** = texte inchangé, ou seul le minutage change ; **oui** = le texte change, il faut une nouvelle prise ; **oui, Jésus** ou **oui, narrateur** = la règle de ne pas régénérer ces deux voix cède parce que le texte change, ou parce qu’un défaut net est suspect sans avoir été écouté.

### Introduction

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Classe | professeur | Demain matin, six heures, devant le collège. Direction Jérusalem ! | Rien de bloquant. « six heures » peut être lu chiffre par chiffre. | Garder. À l’atelier, écrire « six heures » en toutes lettres si la prise dit « 6 ». | plancher ≈ 5,3 s + voix + 1,7 s | 900 ms après la voix | non, sauf prise fautive |
| Classe | ami | Six heures ? Mais c’est encore la nuit ! | Échange naturel. | Garder. | plancher ≈ 4,0 s + 1,7 s | 900 ms | non |
| Maison | mère | Passeport, gourde, chapeau… Tu n’oublies rien ? | Les points de suspension deviennent une virgule pour la voix. | Garder le texte. | plancher ≈ 4,6 s + 1,7 s | 900 ms | non |
| Maison | héros | Maman, j’ai déjà vérifié trois fois. | Naturel. | Garder. | plancher ≈ 3,8 s + 1,7 s | 900 ms | non |
| Maison | père | On lit un psaume, comme tous les soirs. « Je me couche et je m’endors en paix. » | Citation juste, Psaume 4.8. Phrase un peu longue, encore acceptable. | Garder. | plancher ≈ 6,6 s + 1,7 s | 1200 ms | non |
| Maison | héros | C’est joli. Mais je ne comprends jamais vraiment ce que ça veut dire. | Naturel, et utile pour la suite. | Garder. | plancher ≈ 5,9 s + 1,7 s | 1200 ms | non |
| Maison | mère | Ça viendra. Allez, au lit. Bonne nuit ! | Naturel. | Garder. | plancher ≈ 4,0 s + 1,7 s | 900 ms | non |
| Chambre | — | (silence) | Plancher 5300 ms puis 1700 ms, sans parole. La pause peut sembler vide. | Garder le silence, sans parole. | 5300 ms + 1700 ms | 2800 ms, puis 1000 ms | non |
| Rêve | Jésus | Ne crains point. | Parole biblique (Ésaïe 41.10 ; Luc 1.13). Le grec tient 1700 ms avant la voix. Plancher 6224 ms pour trois mots. | Garder le texte. | 6224 ms + 1700 ms, voix à 1700 ms | grec 1200 ms, voix à 1200 ms, silence 1200 ms | non |
| Rêve | héros | Attends ! Qui es-tu ? | Naturel. | Garder. | plancher ≈ 2,8 s + 1,7 s | 1200 ms | non |
| Matin | mère | Réveille-toi, c’est l’heure ! Le car part bientôt. | Naturel. Contient « c’est » (#116). | Garder le texte. Écouter « c’est ». | plancher ≈ 4,8 s + 1,7 s | 900 ms | non, sauf défaut « est » |
| Car | héros | J’ai rêvé de quelqu’un. Qu’est-ce qu’il m’a dit, déjà ? | Naturel. | Garder. | plancher ≈ 5,0 s + 1,7 s | 1200 ms | non |
| Bus | camarade | On arrive bientôt. Un petit défi, avant de descendre ? | `ms: 700` est ignoré : le plancher réel est d’environ 5,0 s. | Garder le texte. | `ms: 700` relevé à ≈ 5,0 s + 1,7 s | 900 ms | non |
| Bus | camarade / ami | Facile, le premier. Avant d’être roi, David était… | Question claire. « était » (#116). | Garder. | choix, pas de minutage de réplique | — | non |
| Bus | camarade / ami | À moi ! À Jérusalem, le roi Salomon a construit… | Question claire. | Garder. | choix | — | non |
| Bus | camarade | Dernière question : un psaume, qu’est-ce que c’est ? | Claire. | Garder. | choix | — | non |
| Bus | camarade | Bien joué ! Le reste, on va le voir en vrai. | `ms: 900` relevé par la formule. | Garder. | ≈ 4,3 s + 1,7 s | 900 ms | non |
| Jérusalem, arrivée | professeur | Voilà Jérusalem. | `ms: 3200` un peu long pour trois mots, mais le plancher de longueur est plus bas. | Garder le texte. | 3200 ms + 1,7 s | 2000 ms + 900 ms | non |
| Jérusalem, arrivée | héros | C’est encore plus beau que sur les photos ! | Naturel. | Garder. | 3000 ms + 1,7 s | 2200 ms + 900 ms | non |

### Le rêve où l’on apprend à jouer

Consignes affichées, sans voix. Elles sont déjà courtes. Aucune réécriture de fond.

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Départ | consigne | Cours vers la droite. | Claire. | Garder. | tant que la zone dure | inchangée | non |
| Marche | consigne | Saute par-dessus la marche. | Claire. | Garder. | idem | inchangée | non |
| Saut | consigne | Plus haut : reste appuyé en sautant. | Claire. | Garder. | idem | inchangée | non |
| Étoiles | consigne | Attrape les étoiles en passant dessus. Certaines sont cachées dans les niveaux. | Un peu longue pour une consigne, encore lisible. | Attrape les étoiles. Certaines sont cachées. | idem | inchangée | non |
| Rocher | consigne | Baisse-toi et avance sous le rocher. | Claire. | Garder. | idem | inchangée | non |
| Lampe | consigne | Va jusqu’à la lampe. / Lampe allumée ! Si tu tombes, tu repars d’ici. | Claires. | Garder. | idem | inchangée | non |
| Trou | consigne | Saute par-dessus le trou. | Claire. | Garder. | idem | inchangée | non |
| Serpent | consigne | Un serpent ! Saute dessus, ou par-dessus. | Claire. | Garder. | idem | inchangée | non |
| Sphère | consigne | Ta sphère est pleine. Près d’un danger, libère sa lumière. | Claire. | Garder. | idem | inchangée | non |
| Rouleaux | consigne | Reste au milieu, sans bouger : le sceau va céder. | Claire. | Garder. | idem | inchangée | non |
| Fin | héros | Tu sais courir, sauter, te baisser et ouvrir un rouleau. Les commandes restent dans le menu Pause. | Texte de panneau, correct. | Garder. | panneau | inchangée | non |

### Jérusalem

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Départ | professeur | On reste groupés ! Direction les fouilles. | Naturel. Départ à 600 ms. | Garder. | demandé 3800 ms, relevé ≈ 4,4 s + 1 s | 700 ms après la voix | non |
| Rue | camarade | Il fait trop chaud… On mange quand ? | Naturel. Demandé 3000 ms, relevé par la longueur. | Garder. | ≈ 4,1 s + 1 s | 700 ms | non |
| Rue | consigne | Appuie plus longtemps sur Saut pour sauter plus haut. | Claire. | Garder. | 4500 ms demandé | 700 ms après lecture | non |
| Lampe | professeur | Cette lampe est allumée. Si tu tombes, tu repars d’ici. | Utile. « est » (#116). | Garder. | 4200 ms demandé | 700 ms | non, sauf défaut « est » |
| Banderole | camarade | Ma banderole a perdu un mot… Il est dans un de ces parchemins. Cogne-le par-dessous ! | Demandé 7000 ms, plancher réel ≈ 7480 ms. Trop long pour une consigne (#132). | Ma banderole a perdu un mot. Cogne un parchemin par-dessous ! | ≈ 7480 ms + 1 s | ≈ 4,2 s + 700 ms | oui |
| Porte | narrateur | Cette porte, au bout de la rue… elle n’est pas fermée. | Arrive seulement après 90 s. Peut surprendre. | Garder le texte. Avancer le déclenchement si la porte reste un mystère trop longtemps. | 5000 ms | 700 ms après lecture | non |
| Verset | camarade | Les pèlerins chantaient ce psaume en arrivant ici. Vas-y, entre ! | Demandé 6000 ms. | Garder. | 6000 ms | ≈ 4,5 s + 700 ms | non |
| Verset faux | camarade | Presque ! Par où entre-t-on dans une ville ? | Naturel. | Garder. | 3500 ms | 700 ms | non |
| Mur | narrateur | Dans quelle langue était-ce écrit ? | Clair. | Garder. | 4500 ms | 700 ms | non |
| Mur | narrateur | Le psaume 119 a 22 strophes, comme les 22 lettres de l’alphabet hébreu. | Juste, un peu scolaire, encore utile. | Garder. | 4500 ms | 700 ms | non |
| Parler | camarade | Coucou ! | En place (#1). Plancher 2244 ms pour un mot. | Garder. | 2244 ms + 1 s | 900 ms après la voix | non |
| Parler | camarade | Tu as vu ces pierres ? Elles sont plus vieilles que tous nos livres d’histoire. | Phrase longue pour un salut. | Tu as vu ces pierres ? Elles sont très vieilles. | plancher selon la longueur | 700 ms | oui |
| Parler | camarade | J’ai déjà pris plein de photos ! | Naturel. | Garder. | idem | 700 ms | non |
| Parler | ami | Salut ! Moi, j’ai déjà faim. | Naturel. | Garder. | idem | 700 ms | non |
| Parler | ami | J’ai mangé tout mon goûter dans le car. Il ne me reste rien ! | Un peu long, encore oral. | Garder. | idem | 700 ms | non |
| Parler | ami | Tu crois qu’il y a des passages secrets, ici ? | Hors du récit des psaumes, sans gêner. | Garder. | idem | 700 ms | non |
| Parler | professeur | Regarde bien autour de toi. / Ici, chaque pierre a une histoire. / Ne t’éloigne pas trop du groupe. | Naturels. | Garder. | idem | 700 ms | non |
| Parler | camarade | Bienvenue ! On monte ensemble vers la fête. / On chante en marchant. C’est une très vieille habitude. | Accordés au Psaume 122. | Garder. | idem | 700 ms | non |

### Le désert

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Euh… où est passée Jérusalem ? | Naturel. Durée désert ≈ 3120 ms. | Garder. | 4000 ms demandé, désert ≈ 3,1 s | 700 ms | non |
| Chemin | narrateur | « Mon âme a soif de toi… dans une terre aride, desséchée, sans eau. » (Psaume 63.2) | Citation juste. | Garder. | 5200 ms, désert ≈ 4,1 s | 700 ms | non |
| Rocher | narrateur | Le rocher sonne creux… Que manque-t-il au verset ? | Utile. Se répète après 12 s d’attente. | Garder. | 4500 ms | 700 ms | non |
| Écriture | narrateur | De l’araméen ! Jésus a crié ces mots dans cette langue sur la croix (Marc 15.34). | Juste : le désert montre Psaume 22.2, repris en Marc 15.34. Phrase longue. | De l’araméen ! Jésus a dit ces mots sur la croix (Marc 15.34). | panneau | panneau | oui, narrateur, texte changé |

### La grotte

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Aspic | narrateur | « Tu marcheras sur le lion et sur l’aspic » (Psaume 91.13) | Citation juste. | Garder. | 5500 ms | 700 ms | non |
| Double saut | narrateur | Tes pieds sont si légers… Saute, puis saute encore une fois en l’air. | Claire. | Garder. | 5500 ms | 700 ms | non |
| Chute | narrateur | Tu reprends courage près de la lampe. | Courte. | Garder. | défaut 4200 ms, relevé ≈ 4,3 s | 500 ms | non |
| Combat | narrateur | La Crainte te ment. Réponds-lui avec le bon verset (touches 1 à 4) et esquive ses tirs ! | Longue pour un combat (#132). | La Crainte te ment. Réponds avec le bon verset. | 6500 ms | ≈ 4,0 s | oui, narrateur |
| Rouleaux | narrateur | Ces parchemins sont scellés. Et si tu restais un instant au milieu ? | Claire. | Garder. | 5500 ms | 700 ms | non |
| Angle | narrateur | Une pierre dont personne n’a voulu… et un angle encore vide, plus loin. | Allusion juste au Psaume 118.22. | Garder. | 5500 ms | 700 ms | non |
| Brebis | narrateur | Deux brebis perdues, ici ? Il leur faudrait quelqu’un pour les guider. | Prépare le bon berger, sans le nommer trop tôt. | Garder. | 5200 ms | 700 ms | non |
| Flèches | narrateur | « Tu ne craindras ni les terreurs de la nuit, ni la flèche qui vole de jour » (Psaume 91.5) | Citation juste. | Garder. | 5200 ms | 700 ms | non |
| Crainte | la Crainte | Il fait trop noir. Tu ne sais même pas où poser le pied. | Mensonge clair, lié au Psaume 119.105. | Garder. | combat | inchangé | non |
| Crainte | la Crainte | Personne ne te couvrira quand mes flèches partiront. | Lié au Psaume 91. | Garder. | combat | inchangé | non |
| Crainte | la Crainte | Tu es trop bas. Jamais tu n’atteindras les hauteurs. | Lié au Psaume 18. | Garder. | combat | inchangé | non |
| Crainte | la Crainte | Regarde-moi bien. Avoue que tu as peur de moi. | Lié au Psaume 27. | Garder. | combat | inchangé | non |

### La mer

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Cette fois… on dirait le bord d’une mer en colère. | Naturel. | Garder. | 4200 ms | 700 ms | non |
| Course | héros | Attention ! L’eau arrive derrière toi, cours ! | La voix part 950 ms après l’alarme. Utile. | Garder. | 3600 ms demandé, relevé ≈ 4,8 s | 700 ms | non |
| Passage | narrateur | « Et tes traces ne furent plus reconnues. » (Psaume 77.20) | Citation juste. | Garder. | 5200 ms | 700 ms | non |
| Énigme | narrateur | Trop loin pour sauter… Le verset parle d’un passage. | Claire. | Garder. | 5000 ms après 22 s | 700 ms | non |

### La montagne

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Une montagne… et le soleil se couche. | Naturel. | Garder. | 3800 ms | 700 ms | non |
| Paroi | narrateur | La paroi est trop haute… Que cherche celui qui lève les yeux ? | Accordée au Psaume 121. | Garder. | 5000 ms après 22 s | 700 ms | non |
| Étoiles | narrateur | Il en reste sans nom. Regarde celles qui sont encore éteintes. | Claire, liée au Psaume 147.4. | Garder. | 5000 ms après 40 s | 700 ms | non |

### Béthesda

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Encore Jérusalem ! Mais… il y a très longtemps. | Naturel. | Garder. | 4200 ms | 700 ms | non |
| Malade | malade | Je n’ai personne pour me porter dans la piscine quand l’eau est agitée. | Proche de Jean 5.7, sans en être la citation exacte. Acceptable comme parole du malade. | Garder. | 5200 ms | 700 ms | non |
| Guérison | Jésus | « Lève-toi, prends ton lit, et marche. » | Jean 5.8, texte juste. | Garder. | voix à +1500 ms, plancher 4600 ms | garder le texte ; silence 900 ms | non |
| Guérison | narrateur | Cet homme était malade depuis trente-huit ans (Jean 5.5). | Jean 5.5 est juste. Le narrateur part 2800 ms après le lancement de Jésus : trop tôt si la voix de Jésus dure plus, trop tard si elle est courte. | Garder le texte. Caler le narrateur sur la fin de la voix de Jésus, plus 900 ms. | +4300 ms après le début | fin de la voix de Jésus + 900 ms | non |
| Fin | narrateur | À Jérusalem, des archéologues ont retrouvé la piscine de Béthesda : deux grands bassins séparés par une digue. | Vrai, et trop long pour une phrase de jeu (#132). « Béthesda » est suspect pour la voix. | À Jérusalem, on a retrouvé la piscine de Béthesda, avec deux bassins. | 6500 ms | ≈ 4,5 s | oui, narrateur |
| Portiques | narrateur | Ces grands toits sur colonnes, tu les as tous traversés. | Clair. | Garder. | 4500 ms | 700 ms | non |
| Indice | narrateur | Celui-là n’essaie même plus d’aller jusqu’à l’eau. | Clair. | Garder. | 4500 ms | 700 ms | non |

### La colline des pains

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Toute cette foule, si loin de tout… et rien à manger. | Naturel. | Garder. | 4400 ms | 700 ms | non |
| Panier | enfant | Mon panier s’est renversé ! Cinq pains et deux poissons, ils ont roulé partout. | Naturel. | Garder. | 5600 ms | 700 ms | non |
| Rencontre | Jésus | Donnez-leur vous-mêmes à manger. | Matthieu 14.16, juste. | Garder. | plancher ≈ 4,6 s + 1,7 s | 1200 ms | non |
| Rencontre | héros | « Nous n’avons ici que cinq pains et deux poissons. » | Matthieu 14.17 : ce sont les disciples qui parlent. Ici le héros prend leur place, puis l’enfant dit encore qu’il donne tout. L’échange se dédouble. | Garder la citation, et la faire dire par l’enfant, qui a le panier. | plancher ≈ 5,0 s + 1,7 s | 1200 ms | oui, héros si la phrase lui est retirée ; oui, enfant pour la nouvelle prise |
| Rencontre | Jésus | Apportez-les-moi. | Matthieu 14.18, juste. | Garder. | plancher ≈ 2,6 s, relevé à ≈ 2,6 s + 1,7 s | 900 ms | non |
| Rencontre | héros | Cette voix… Je l’ai déjà entendue, mais où ? | Utile pour le rêve. Placée entre Jésus et l’enfant, elle coupe l’ordre de Matthieu 14.18-19. | La placer après « Tenez. C’est tout ce que j’ai. » | plancher ≈ 4,3 s + 1,7 s | 1200 ms | non |
| Rencontre | enfant | Tenez. C’est tout ce que j’ai. | `ms: 1400` relevé à ≈ 3420 ms. Naturel, si l’enfant est bien celui qui donne. | Garder. | ≈ 3420 ms + 1,7 s | 900 ms | non |
| Service | narrateur | Le panier est à toi. Donne du pain à chaque groupe. | Clair. Part 2600 ms après la bénédiction. | Garder. | 4600 ms | 700 ms | non |
| Service | héros | Cinq pains… et j’en ai déjà donné douze. Le panier est encore plein ! | Le compte « douze » arrive tôt, avant la fin des groupes. Un peu déroutant. | Cinq pains… et le panier est encore plein ! | 5200 ms | 700 ms | oui |
| Fin du repas | Jésus | « Ramassez les morceaux qui restent, afin que rien ne se perde. » | Jean 6.12, juste. Part 2600 ms après « Tous ont mangé ! ». | Garder. | 5600 ms, départ +2600 ms | fin de « Tous ont mangé » + 900 ms | non |
| Paniers | héros | Il en reste plus qu’au départ. | Naturel. | Garder. | 3600 ms | 700 ms | non |
| Paniers | narrateur | Douze paniers pleins, autant que de disciples. (Matthieu 14.20) | Matthieu 14.20 dit douze paniers. « Autant que de disciples » est une explication ajoutée. | Douze paniers pleins. (Matthieu 14.20) | 5200 ms | 700 ms | oui, narrateur |
| Paniers | narrateur | Une autre fois, Jésus nourrira une foule avec sept pains, et il restera sept corbeilles. (Matthieu 15.37) | Juste, et long juste après deux autres phrases (#132). | Une autre fois, sept pains, et sept corbeilles. (Matthieu 15.37) | 6400 ms | ≈ 4,2 s | oui, narrateur |
| Foule | foule | On a marché toute la journée… Tu crois qu’il y aura assez pour tout le monde ? | Naturel. | Garder. | 4600 ms | 700 ms | non |
| Foule | foule | Merci ! C’était délicieux, et il en reste encore ! | Naturel. | Garder. | 4600 ms | 700 ms | non |
| Foule | foule | Assieds-toi avec nous ! On attend, on a confiance. / Cinq pains, deux poissons… et nous voilà rassasiés ! | Naturels. | Garder. | 4600 ms | 700 ms | non |
| Foule | foule | Les grands ont faim, mais regarde : personne ne se bouscule. / Tu as vu ? Plus on partageait, plus il y en avait ! | Naturels. | Garder. | 4600 ms | 700 ms | non |

### Le palais bleu

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Un palais immense… et ces habits, ce ne sont pas les miens. | Naturel. | Garder. | 4200 ms | 700 ms | non |
| Fosse | narrateur | Au-dessus, une lourde pierre se referme. | Court, accordé à Daniel 6. | Garder. | 4200 ms | 700 ms | non |
| Roi | roi | « Ton Dieu, que tu sers avec persévérance, a-t-il pu te délivrer des lions ? » | Daniel 6.21, citation presque entière. Il manque l’appel « Daniel, serviteur du Dieu vivant ». | Garder la phrase actuelle : elle reste fidèle, et plus courte. | 6200 ms | 700 ms | non |
| Lion | narrateur | Ce rocher est trop haut, même en sautant deux fois. Il faudrait un appui… vivant ? | Utile, un peu long. | Ce rocher est trop haut. Il faudrait un appui vivant. | 5600 ms | ≈ 4,0 s | oui, narrateur |
| Lion | narrateur | Un lion calmé, c’est moelleux. On peut rebondir dessus. | Ton de jeu, clair. | Garder. | 5000 ms après 30 s | 700 ms | non |
| Qui es-tu | narrateur | Il vivait à Babylone, et il priait trois fois par jour. | Daniel 6.10, juste. | Garder. | 5200 ms | 700 ms | non |

### La vallée

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | De l’herbe, des moutons… et un bâton de berger dans ma main. | Naturel. | Garder. | 4300 ms | 700 ms | non |
| Enclos | narrateur | L’enclos est vide… Il manque trois brebis. | Clair. | Garder. | 4600 ms | 700 ms | non |
| Ruisseau | narrateur | Au fond du ruisseau, il y a cinq pierres bien lisses. | 1 Samuel 17.40, bien amené. | Garder. | 5000 ms | 700 ms | non |
| Géant | Goliath | « Suis-je un chien, pour que tu viennes à moi avec des bâtons ? » | 1 Samuel 17.43, juste. Le combat attend jusqu’à 16 s ou la fin de la voix. | Garder le texte. | 5200 ms, puis attente jusqu’à 16 s | fin de la voix + 900 ms, plafond 8 s | non |
| Combat | narrateur | Le combat commence ! | Court. | Garder. | 2200 ms | 700 ms | non |
| Combat | narrateur | Il ne baisse son bouclier que pour lancer. Vise le front ! | 1 Samuel 17.49, bien amené. | Garder. | 5000 ms | 700 ms | non |
| Victoire | héros | L’Éternel est ma force ! | Psaume 28.7, court. | Garder. | 3600 ms | 700 ms | non |
| Qui es-tu | narrateur | Il était berger, et il a vaincu un géant avec une seule pierre. | Juste. | Garder. | 5200 ms | 700 ms | non |

### Jéricho

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Des palmiers partout… et, au loin, une muraille immense. | Naturel. | Garder. | 4600 ms | 700 ms | non |
| Cors | narrateur | Pourquoi sept ? Sept prêtres portaient chacun un cor de bélier. Dans la Bible, sept est le nombre de ce qui est complet. (Josué 6.4) | Josué 6.4 parle des sept cors. « Sept est le nombre de ce qui est complet » est une explication ajoutée, et la phrase est très longue (#132). Plancher ≈ 10,7 s. | Pourquoi sept ? Sept prêtres portaient chacun un cor. (Josué 6.4) | ≈ 10676 ms | ≈ 5,0 s | oui, narrateur |
| Muraille | narrateur | Le passage est ouvert. Grimpe par-dessus les pierres ! | Clair. | Garder. | 5200 ms | 700 ms | non |
| Muraille | narrateur | Sept cors, sept jours de marche, et sept tours le septième jour : alors la muraille est tombée. (Josué 6.15-20) | Fidèle, et longue, juste après la phrase précédente. | Sept jours, sept tours le septième jour : la muraille est tombée. (Josué 6.15-20) | 7000 ms demandé, plancher ≈ 9,2 s | ≈ 5,2 s | oui, narrateur |
| Énigme | narrateur | Dans le verset, qui s’enfuit en premier ? | Psaume 114.3 : la mer s’enfuit, puis le Jourdain. | Garder. | 5000 ms | 700 ms | non |

### Le Temple

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Arrivée | héros | Tout est en or et en pierre blanche… Où suis-je ? | Naturel. | Garder. | 4400 ms | 700 ms | non |
| Tables | sans locuteur | « Ne faites pas de la maison de mon Père une maison de trafic. » (Jean 2.16) | Jean 2.16 est juste, mais `dit` n’a pas de `qui`. La voix n’est pas celle de Jésus. Départ 4200 ms après les tables. | Même texte, dit par Jésus. | 6000 ms, départ +4200 ms | fin de l’animation + 900 ms | oui, Jésus : le texte passe à sa voix. Ne pas régénérer les autres prises de Jésus. |
| Indice | narrateur | Le linteau, c’est la poutre au-dessus d’une porte. | Utile pour le Psaume 24.7. | Garder. | 5000 ms | 700 ms | non |
| Indice | narrateur | Ce lieu n’est pas un marché. Alors, c’est quoi ? | Prépare Jean 2.16. | Garder. | 5000 ms | 700 ms | non |
| Boss | menteur | Je connais les paroles, moi aussi. Je vais juste en changer un mot. | Clair. | Garder. | 4200 ms | 700 ms | non |
| Boss | menteur | Un mot a changé. Frappe le vrai mot. | Clair. | Garder. | voix seule | 700 ms | non |
| Boss | héros | Non, je m’en souviens ! | Déjà en place (#123). Demandé 1700 ms, relevé à 3264 ms. | Garder. | 3264 ms + 1 s | 700 ms | non |
| Boss | menteur | Même toi, tu ne sais plus. | Court. | Garder. | 2600 ms | 700 ms | non |
| Boss | menteur | Non… Pas cette Parole ! | Court. | Garder. | 2600 ms | 700 ms | non |
| Duel | narrateur | Que lui réponds-tu ? « Il est écrit… » | Encore affiché (#47). Ce n’est pas une question de Jésus. | Remplacer par la question de Jésus au désert n’a pas de support : Jésus répond, il ne pose pas cette question. Proposition : afficher seulement « Il est écrit… » (Matthieu 4.4). | panneau | panneau | non, texte d’écran |
| Duel | narrateur | Dans le désert, Jésus a répondu trois fois à l’ennemi : « Il est écrit. » Relis les paroles de ce lieu avant d’avancer. | Juste (Matthieu 4.4, 4.7, 4.10). Un peu long. | Jésus a répondu : « Il est écrit. » Relis les paroles de ce lieu. | panneau, lu à voix haute | panneau | oui, narrateur |
| Mensonge | menteur | Dieu ne viendra jamais ici. Cette porte restera fermée. | Lié au Psaume 24.7. | Garder. | duel | inchangé | non |
| Mensonge | menteur | Ici, tout s’achète. Même Dieu a un prix. | Lié à Jean 2.16. | Garder. | duel | inchangé | non |
| Mensonge | menteur | Tu perds ton temps dans ce lieu. Tu serais mieux ailleurs. | Lié au Psaume 84.11. | Garder. | duel | inchangé | non |
| Mensonge | menteur | Tais-toi. Dieu n’a pas besoin de ta voix. | Lié au Psaume 150.6. | Garder. | duel | inchangé | non |
| Victoire | narrateur | Ses mensonges sont démasqués. Prie, et la lumière le chassera. | La même phrase est dite par `dit` et par `voix.lit` : risque de double lecture. | Garder le texte. Ne lire la phrase qu’une fois. | 5200 ms | 700 ms | non |

### Les rêves, après chaque niveau

Ordre du film : grotte, mer, montagne, Béthesda, pains, palais, vallée, Jéricho, Temple.

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Grotte | héros | Il faisait si sombre, dans cette grotte. | Naturel. | Garder. | plancher ≈ 4,2 s + 1,7 s | 900 ms | non |
| Grotte | Jésus | Je suis la lumière du monde. | Jean 8.12, juste. `ms: 1800` est relevé. Avec le grec, plancher ≈ 7,0 s. | Garder. | ≈ 6992 ms + 1,7 s | grec 1200 ms, silence 1200 ms | non |
| Grotte | héros | Et si je retombe dans le noir ? | Question naturelle après la grotte. | Garder. | choix | — | non |
| Grotte | Jésus | Celui qui me suit ne marchera pas dans les ténèbres, mais il aura la lumière de la vie. | Jean 8.12, suite juste. | Garder. | `ms: 2400` relevé par la longueur | 1200 ms | non |
| Grotte | héros | Comment te suivre ? | Naturel. | Garder. | choix | — | non |
| Grotte | Jésus | Je suis le chemin, la vérité, et la vie. | Jean 14.6, juste. | Garder. | relevé par la longueur | 1200 ms | non |
| Grotte | héros | Et moi, je peux éclairer les autres ? | Naturel. | Garder. | choix | — | non |
| Grotte | Jésus | Vous êtes la lumière du monde. | Matthieu 5.14, juste. | Garder. | relevé | 900 ms | non |
| Mer | héros | J’ai cru que la mer allait m’avaler. | Naturel. | Garder. | relevé | 900 ms | non |
| Mer | Jésus | Rassurez-vous, c’est moi ; n’ayez pas peur ! | Matthieu 14.27, juste. | Garder. | grec + plancher | 1200 ms | non |
| Mer | héros | Reste avec moi. | Naturel. | Garder. | choix | — | non |
| Mer | Jésus | Je suis avec vous tous les jours. | Matthieu 28.20, juste, mais c’est déjà la parole du rêve de la montagne. | Je vous laisse la paix, je vous donne ma paix. (Jean 14.27) | relevé | 1200 ms | oui, Jésus : texte changé |
| Mer | héros | J’avais confiance… enfin, presque. | Naturel. | Garder. | choix | — | non |
| Mer | Jésus | Homme de peu de foi, pourquoi as-tu douté ? | Matthieu 14.31, juste, et bien placé après la mer. | Garder. | relevé | 1200 ms | non |
| Mer | héros | Pourquoi cette tempête ? | Question naturelle. | Garder. | choix | — | non |
| Mer | Jésus | Ce que je fais, tu ne le comprends pas maintenant, mais tu le comprendras bientôt. | Jean 13.7, dit à Pierre pendant le lavement des pieds. Hors de la tempête. | Pourquoi avez-vous peur ? (Matthieu 8.26) | relevé | 900 ms | oui, Jésus : texte changé |
| Montagne | héros | Là-haut, je me sentais tout petit. | Naturel. | Garder. | relevé | 900 ms | non |
| Montagne | Jésus | Je suis avec vous tous les jours. | Matthieu 28.20, juste. La phrase s’arrête avant « jusqu’à la fin du monde ». | Garder la forme courte. | grec + plancher | 1200 ms | non |
| Montagne | héros | Même quand je ne te vois pas ? | Naturel. | Garder. | choix | — | non |
| Montagne | Jésus | Heureux ceux qui n’ont pas vu, et qui ont cru ! | Jean 20.29, juste. | Garder. | relevé | 1200 ms | non |
| Montagne | héros | Je compte vraiment pour toi ? | Naturel. | Garder. | choix | — | non |
| Montagne | Jésus | Ne craignez donc point : vous valez plus que beaucoup de passereaux. | Matthieu 10.31, juste. | Garder. | relevé | 1200 ms | non |
| Montagne | héros | Même quand je me trompe ? | Naturel. | Garder. | choix | — | non |
| Montagne | Jésus | Le Fils de l’homme est venu chercher et sauver ce qui était perdu. | Luc 19.10, juste. | Garder. | relevé | 1200 ms | non |
| Béthesda | héros | Cet homme attendait depuis trente-huit ans. | Reprend Jean 5.5, juste. | Garder. | relevé | 900 ms | non |
| Béthesda | Jésus | Mon Père agit jusqu’à présent ; moi aussi, j’agis. | Jean 5.17, juste. La phrase répond aux Juifs sur le sabbat, pas à l’attente de l’homme. L’échange reste biblique, un peu décalé. | Garder le texte. Le héros peut dire : Il attendait depuis trente-huit ans. Personne ne l’aidait. | grec + plancher | 1200 ms | héros : oui, si sa phrase change ; Jésus : non |
| Béthesda | héros | Je voudrais aider, moi aussi. | Naturel après Béthesda. | Garder. | choix | — | non |
| Béthesda | Jésus | Toutes les fois que vous avez fait ces choses à l’un de ces plus petits de mes frères, c’est à moi que vous les avez faites. | Matthieu 25.40, juste, et trop long (#132). | Garder le verset entier. Le découper en deux écrans. | relevé, très long | deux écrans, silence 1200 ms | non |
| Béthesda | héros | Et ceux qui pleurent encore ? | Naturel. | Garder. | choix | — | non |
| Béthesda | Jésus | Heureux les affligés, car ils seront consolés ! | Matthieu 5.4, juste. | Garder. | relevé | 900 ms | non |
| Béthesda | héros | Parfois, je n’en peux plus. | Naturel. | Garder. | choix | — | non |
| Béthesda | Jésus | Venez à moi, vous tous qui êtes fatigués et chargés, et je vous donnerai du repos. | Matthieu 11.28, juste. | Garder. | relevé | 1200 ms | non |
| Pains | héros | Cinq pains, et tout le monde a mangé. | Naturel. | Garder. | relevé | 900 ms | non |
| Pains | Jésus | Je suis le pain de vie. | Jean 6.35, juste. | Garder. | grec + plancher | 1200 ms | non |
| Pains | héros | J’ai encore faim, au fond de moi. | Naturel. | Garder. | choix | — | non |
| Pains | Jésus | Celui qui vient à moi n’aura jamais faim, et celui qui croit en moi n’aura jamais soif. | Jean 6.35, juste. | Garder. | relevé | 1200 ms | non |
| Pains | héros | Je n’avais presque rien à donner. | Naturel. | Garder. | choix | — | non |
| Pains | Jésus | Donnez, et il vous sera donné. | Luc 6.38, juste. | Garder. | relevé | 900 ms | non |
| Pains | héros | Et ceux qui ont faim aujourd’hui ? | Naturel. | Garder. | choix | — | non |
| Pains | Jésus | J’ai eu faim, et vous m’avez donné à manger. | Matthieu 25.35, juste. | Garder. | relevé | 1200 ms | non |
| Palais | héros | Et quand tout le monde est contre moi ? | Naturel après les lions. | Garder. | relevé | 1200 ms | non |
| Palais | Jésus | Prenez courage, j’ai vaincu le monde. | Jean 16.33, juste. | Garder. | grec + plancher | 1200 ms | non |
| Palais | héros | Je tiendrai bon. | Naturel. | Garder. | choix | — | non |
| Palais | Jésus | Celui qui persévérera jusqu’à la fin sera sauvé. | Matthieu 24.13, juste. | Garder. | relevé | 1200 ms | non |
| Palais | héros | J’ai envie de leur rendre la pareille. | Naturel. | Garder. | choix | — | non |
| Palais | Jésus | Aimez vos ennemis, faites du bien à ceux qui vous haïssent. | Matthieu 5.44, forme courte juste. La prise existante écrit « ha-ssent ». | Garder le texte. | relevé | 1200 ms | non |
| Palais | héros | Je n’ose pas prier devant les autres. | Accordé à Daniel, qui priait malgré l’ordre du roi. | Garder. | choix | — | non |
| Palais | Jésus | Quand tu pries, entre dans ta chambre, ferme ta porte, et prie ton Père qui est là dans le lieu secret. | Matthieu 6.6, juste. Daniel priait près de sa fenêtre ouverte (Daniel 6.10) : l’échange reste vrai, sans coller au récit de Daniel. | Garder. | relevé | 1200 ms | non |
| Vallée | héros | Un simple berger, et il est devenu roi. | Naturel. | Garder. | relevé | 900 ms | non |
| Vallée | Jésus | Je suis le bon berger. | Jean 10.11, juste. La phrase s’arrête avant « donne sa vie pour ses brebis ». | Garder la forme courte. | grec + plancher | 900 ms | non |
| Vallée | héros | Tu me connais, moi ? | Naturel. | Garder. | choix | — | non |
| Vallée | Jésus | Je connais mes brebis, et elles me connaissent. | Jean 10.14, juste. | Garder. | relevé | 900 ms | non |
| Vallée | héros | Et si je me perds ? | Naturel. | Garder. | choix | — | non |
| Vallée | Jésus | Réjouissez-vous avec moi, car j’ai retrouvé ma brebis qui était perdue. | Luc 15.6, juste. | Garder. | relevé | 1200 ms | non |
| Vallée | héros | Même les plus petits comptent pour toi ? | Naturel. | Garder. | choix | — | non |
| Vallée | Jésus | Laissez venir à moi les petits enfants, et ne les en empêchez pas. | Marc 10.14, juste. | Garder. | relevé | 1200 ms | non |
| Jéricho | héros | Pourquoi est-ce que je comprends toutes ces langues ? | Le niveau parle des cors et de la muraille. Les langues sont dans d’autres niveaux. La question arrive hors sujet. | J’ai vu la muraille tomber. | relevé | 900 ms | oui |
| Jéricho | Jésus | Que veux-tu que je te fasse ? | Marc 10.51, juste comme citation, hors de propos après une question sur les langues. À Jéricho, Jésus parle à Bartimée. | Garder la citation, et changer la phrase du héros pour qu’elle appelle une réponse : Je ne vois pas encore clair. | grec + plancher | 1200 ms | non, si le texte de Jésus reste |
| Jéricho | héros | Que je voie clair. | Marc 10.51, réponse de Bartimée. Cohérent seulement si le héros parle de voir. | Garder, une fois la phrase d’ouverture changée. | choix | — | non |
| Jéricho | Jésus | Recouvre la vue ; ta foi t’a sauvé. | Luc 18.42, juste dans ce cadre. | Garder. | relevé | 900 ms | non |
| Jéricho | héros | Que tu m’apprennes à prier. | Possible réponse à « Que veux-tu que je te fasse ? », un peu loin de Jéricho. | Garder. | choix | — | non |
| Jéricho | Jésus | Quand vous priez, dites : Père ! Que ton nom soit sanctifié ; que ton règne vienne. | Luc 11.2, forme courte juste. | Garder. | relevé | 1200 ms | non |
| Jéricho | héros | Je ne sais pas encore. | Naturel. | Garder. | choix | — | non |
| Jéricho | Jésus | Demandez, et l’on vous donnera ; cherchez, et vous trouverez. | Matthieu 7.7, juste. | Garder. | relevé | 1200 ms | non |
| Temple | héros | Je veux comprendre les psaumes. | Naturel, et c’est le sujet du jeu. | Garder. | relevé | 900 ms | non |
| Temple | Jésus | Il fallait que s’accomplît tout ce qui est écrit de moi dans la loi de Moïse, dans les prophètes, et dans les psaumes. | Luc 24.44, juste. 118 caractères. Avec le grec, plancher ≈ 12752 ms, puis la voix, puis 1700 ms. Trop long (#132). | Découper en deux répliques de Jésus : Il fallait que s’accomplît tout ce qui est écrit de moi. Puis : Dans la loi de Moïse, dans les prophètes, et dans les psaumes. | ≈ 12752 ms + voix + 1,7 s | deux planchers d’environ 5 s, silence 1200 ms | oui, Jésus : le texte est coupé, deux nouvelles prises. Les autres prises de Jésus restent. |
| Temple | héros | Les psaumes parlaient donc de toi ? | Naturel. | Garder. | choix | — | non |
| Temple | Jésus | Ce sont elles qui rendent témoignage de moi. | Jean 5.39, juste. « Elles » n’a pas de nom dans la réplique seule. | Garder la citation exacte. La référence est déjà affichée. | relevé | 1200 ms | non |
| Temple | héros | Et maintenant, que dois-je faire ? | Naturel. | Garder. | choix | — | non |
| Temple | Jésus | Je vous donne un commandement nouveau : Aimez-vous les uns les autres. | Jean 13.34, juste. | Garder. | relevé | 1200 ms | non |
| Temple | héros | Je ne veux pas que ça s’arrête. | Naturel. | Garder. | choix | — | non |
| Temple | Jésus | Demeurez en moi, et je demeurerai en vous. | Jean 15.4, juste. | Garder. | relevé | 900 ms | non |
| Film | Jésus | Ne crains point. | `ms: 2400`. Sans grec, dans le film. | Garder. | 2400 ms + 1,7 s | 900 ms | non |
| Film | héros | Attends ! Qui es-tu ? | `ms: 2200`. | Garder. | 2200 ms + 1,7 s | 900 ms | non |
| Film | héros | réplique du niveau | `ms: 2000` souvent relevé par la longueur. | Garder les textes retenus plus haut. | 2000 ms ou plancher | 900 ms | selon le texte |
| Film | Jésus | parole du rêve | `ms: 3000`, sans grec dans le film. | Garder les textes retenus plus haut. | 3000 ms ou plancher | 1200 ms | selon le texte |
| Film | héros | réponse déjà choisie | `ms: 1500`, sans voix (`muet`). | Garder. | 1500 ms ou plancher | 900 ms | non |
| Film | Jésus | réponse déjà reçue | `ms: 2600`. | Garder les textes retenus plus haut. | 2600 ms ou plancher | 1200 ms | selon le texte |
| Film | héros | Cette fois, je me souviens de tout. | Naturel. | Garder. | 2400 ms + 1,7 s | 900 ms | non |
| Film | héros | Alors, dans tous ces psaumes, c’était déjà toi. | Phrase forte, fidèle au fil du jeu, sans ajouter de doctrine. | Garder. | 2800 ms + 1,7 s | 1200 ms | non |
| Film | Jésus | Suis-moi. | Parole biblique (Matthieu 4.19 ; 9.9). `ms: 5200` pour neuf caractères, puis 1700 ms. | Garder le texte. | 5200 ms + 1700 ms | 1800 ms + 1200 ms | non |

Pour Matthieu 25.40 et Jean 5.39, le verset entier reste la proposition. Matthieu 25.40 se découpe à l’affichage. Jean 5.39 se garde tel quel, avec sa référence.

### Scènes dont on est témoin

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Veilleurs | narrateur | Cette nuit-là, au-dessus du village endormi, deux anges veillent. Derrière un rocher, tu les écoutes. | Pose bien la scène. | Garder. | plancher selon la longueur | 900 ms | non |
| Veilleurs | ange | Regarde-les dormir. Aujourd’hui encore, ils l’ont oublié. | « Ils l’ont oublié » n’a pas encore de nom. | Regarde-les dormir. Aujourd’hui encore, ils ont oublié Dieu. | relevé | 900 ms | oui |
| Veilleurs | ange | Et lui, il a veillé sur chacun d’eux. | « Lui » reste vague. | Et Dieu a veillé sur chacun d’eux. | relevé | 900 ms | oui |
| Veilleurs | ange | « Qu’est-ce que l’homme, pour que tu te souviennes de lui ? » | Psaume 8.5, juste. | Garder. | relevé | 1200 ms | non |
| Veilleurs | ange | Je me suis posé la même question. Alors j’ai regardé. | Enchaînement un peu brusque. | Garder. | relevé | 900 ms | non |
| Veilleurs | ange | Un jour, l’un d’eux s’est perdu. Il a tout laissé pour aller le chercher. | La brebis perdue (Luc 15.4) arrive sans être nommée. | Un jour, une brebis s’est perdue. Le berger a tout laissé pour aller la chercher. | relevé | 1200 ms | oui |
| Veilleurs | ange | Je m’en souviens. Quand il l’a trouvé, tout le ciel a chanté. | Luc 15.7 parle de joie dans le ciel, pas d’un chant. | Je m’en souviens. Quand il l’a retrouvée, il y a eu de la joie dans le ciel. | relevé | 1200 ms | oui |
| Veilleurs | ange | C’est ça, aimer. Ne pas attendre que l’autre revienne : partir le chercher. | Conclusion claire, un peu appuyée. | Aimer, c’est partir chercher celui qui s’est perdu. | relevé | 1200 ms | oui |
| Veilleurs | ange | Chut… Il y a quelqu’un, derrière le rocher. | `ms: 900` relevé à ≈ 4252 ms. | Garder. | ≈ 4252 ms + 1,7 s | 900 ms | non |
| Veilleurs | ange | N’aie pas peur, approche. Nous parlions de ceux que l’on va chercher. | Naturel. | Garder. | relevé | 1200 ms | non |
| Veilleurs | ange | Et toi, qui pourrais-tu aller chercher ? | Question claire. | Garder. | choix | — | non |
| Pardon | narrateur | Pendant ce temps, à Jérusalem, ta classe s’aperçoit que tu n’es plus là. | Clair. | Garder. | relevé | 900 ms | non |
| Pardon | camarade | On devait rester ensemble. C’est ta faute ! | Naturel. | Garder. | relevé | 900 ms | non |
| Pardon | ami | Je sais. J’ai couru devant, sans me retourner. | Naturel. | Garder. | relevé | 900 ms | non |
| Pardon | camarade | Et maintenant, il manque quelqu’un. | Naturel. | Garder. | relevé | 900 ms | non |
| Pardon | ami | Pardon. Je suis vraiment désolé. | Naturel. | Garder. | relevé | 900 ms | non |
| Pardon | camarade | Moi aussi, pardon. J’ai vu la porte se refermer, et je n’ai rien dit. | Naturel. | Garder. | relevé | 1200 ms | non |
| Pardon | professeur | « Autant l’orient est éloigné de l’occident, autant il éloigne de nous nos transgressions. » | Psaume 103.12, juste. | Garder. | relevé | 1200 ms | non |
| Pardon | ami | Ça veut dire quoi ? | Naturel. | Garder. | relevé | 900 ms | non |
| Pardon | camarade | Que c’est pardonné. C’est loin, très loin. Viens, on cherche ensemble. | Explication juste, courte. | Garder. | relevé | 1200 ms | non |
| Pardon | professeur | Et toi, qui nous écoutes : qu’est-ce qui est le plus dur, pour toi ? | Un peu longue, encore claire. | Et toi, qu’est-ce qui est le plus dur ? | choix | — | oui, si le texte change |
| Route | narrateur | Sur une route de Moab, deux femmes s’arrêtent. Derrière un olivier, tu les entends. | Clair. | Garder. | relevé | 900 ms | non |
| Route | Naomi | Rentre chez toi, ma fille. Je n’ai plus rien à te donner. | Proche de Ruth 1.11-13, sans citation exacte. Acceptable. | Garder. | relevé | 900 ms | non |
| Route | Ruth | « Où tu iras j’irai, où tu demeureras je demeurerai. » | Ruth 1.16, juste. | Garder. | relevé | 1200 ms | non |
| Route | Naomi | Là-bas, tu serais une étrangère. | Naturel. | Garder. | relevé | 900 ms | non |
| Route | Ruth | « Ton peuple sera mon peuple, et ton Dieu sera mon Dieu. » | Ruth 1.16, juste. | Garder. | relevé | 1200 ms | non |
| Route | Naomi | Pourquoi fais-tu tout cela pour moi ? | Naturel. | Garder. | relevé | 900 ms | non |
| Route | Ruth | Parce que je t’aime. Et on n’abandonne pas ceux qu’on aime. | Ruth 1 ne dit pas cette phrase. Ruth parle de rester, de peuple et de Dieu. | Je ne veux pas te quitter. | relevé | 900 ms | oui |
| Route | Naomi | Alors, marchons. Bethléhem est juste derrière la colline. | Ruth 1.19, bien résumé. | Garder. | relevé | 900 ms | non |
| Route | Ruth | Et toi, derrière l’arbre ! Tu nous suis depuis un moment, non ? | Le joueur passe de témoin à personnage vu. Un peu brusque, encore jouable. | Garder. | relevé | 1200 ms | non |
| Route | Ruth | Dis-moi : qui reste à tes côtés, quand la route est longue ? | Claire. | Garder. | choix | — | non |

### Combat spirituel, première rencontre des ténèbres

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Combat | héros | Il fait froid, tout à coup. Et cette fumée… on dirait qu’elle me regarde. | Naturel. | Garder. | relevé | 900 ms | non |
| Combat | menteur | Ah, les humains… | Court. | Garder. | relevé | 900 ms | non |
| Combat | menteur | Vous croyez vraiment que vos versets vont vous sauver ? | Naturel pour le menteur. | Garder. | relevé | 1200 ms | non |
| Combat | narrateur | Ce sont des esprits mauvais. Ils veulent te faire peur, et te faire croire que Dieu est loin. | Clair. Sans `qui`, voix du narrateur. | Garder. | relevé | 1200 ms | non |
| Combat | narrateur | « Nous n’avons pas à lutter contre la chair et le sang, mais… contre les esprits méchants. » | Éphésiens 6.12, citation coupée. Le sens reste juste. | Garder, avec la référence déjà affichée. | relevé | 1200 ms | non |
| Combat | narrateur | Ton ennemi n’est donc jamais une personne. Et on ne se bat pas avec les poings. | Clair. | Garder. | relevé | 1200 ms | non |
| Combat | narrateur | On se bat avec la Parole de Dieu et la prière. C’est cette Parole qui remplit ta sphère de lumière. | Deux idées dans une phrase. | On se bat avec la Parole de Dieu et la prière. | relevé | 900 ms | oui, narrateur |
| Combat | menteur | Non… pas cette lumière… | Court. | Garder. | relevé | 900 ms | non |
| Combat | narrateur | « Résistez au diable, et il fuira loin de vous. » | Jacques 4.7, juste. | Garder. | relevé | 1200 ms | non |
| Combat | héros | Alors, je ne me bats pas tout seul. | Naturel. | Garder. | relevé | 900 ms | non |

### Fins de niveau, jarres et phrases communes

| Scène | Personnage | Texte actuel | Problème | Proposition | Pause actuelle | Pause proposée | Voix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fin grotte | narrateur | On dirait… toi, dans la salle de Jérusalem. Comment un parchemin aussi ancien peut-il te montrer ? Il reste des morceaux à trouver. | Trois idées. Long (#132). | On dirait toi, sur ce parchemin. Il reste des morceaux à trouver. | panneau | panneau | oui, si lu |
| Fin mer | narrateur | Encore toi, entre deux murs d’eau. Quelqu’un a dessiné ton voyage bien avant toi… | Clair. | Garder. | panneau | panneau | non |
| Fin montagne | narrateur | La montagne, le vent, les sept étoiles. Le dessin s’agrandit à chaque lieu. | Clair. | Garder. | panneau | panneau | non |
| Fin Béthesda | narrateur | Tu as porté ceux que personne ne portait. Et quelqu’un l’avait déjà dessiné. | Clair. | Garder. | panneau | panneau | non |
| Fin pains | narrateur | Un enfant a donné tout ce qu’il avait. C’était peu. Entre ses mains à lui, ce fut assez pour tous. | Fidèle au récit, sans citation forcée. | Garder. | panneau | panneau | non |
| Fin palais | narrateur | Tu as vécu une nuit dans les habits de Daniel. Et si d’autres habits t’attendaient ? | Clair. | Garder. | panneau | panneau | non |
| Fin vallée | narrateur | Un berger, un géant, une fronde. Ce berger est devenu roi, et beaucoup de psaumes portent son nom. | Juste, un peu long. | Un berger, un géant, une fronde. Ce berger est devenu roi. | panneau | panneau | oui, si lu |
| Fin Jéricho | narrateur | Pas une seule épée : des pas, des cors, et un grand cri. | Josué 6, bien résumé. | Garder. | panneau | panneau | non |
| Fin Temple | narrateur | Des portes, des marches, et tout un orchestre. Huit morceaux en place. Celui du milieu manque toujours. À suivre… | Clair. | Garder. | panneau | panneau | non |
| Jarre | narrateur | Les premiers manuscrits de la mer Morte ont été trouvés vers 1947, dans une grotte près de Qumrân, par de jeunes bergers bédouins. | Trop long (#132). « Qumrân » est suspect pour la voix. | Vers 1947, de jeunes bergers ont trouvé des manuscrits près de Qumrân. | panneau lu | panneau | oui, narrateur |
| Jarre | narrateur | En 1956, la grotte 11 de Qumrân a livré un grand rouleau des Psaumes, déroulé en 1961. Il date du Iᵉʳ siècle et contient une quarantaine de psaumes de la Bible, dans un ordre différent du nôtre. | Très long. « Iᵉʳ » est réécrit « premier » pour la voix. | En 1956, un grand rouleau des Psaumes a été trouvé à Qumrân. | panneau lu | panneau | oui, narrateur |
| Jarre | narrateur | Selon l’Évangile de Jean, on croyait qu’un ange venait agiter l’eau de Béthesda. Cette phrase manque dans les plus anciens manuscrits : un copiste l’a sans doute ajoutée pour expliquer la coutume. | Note de critique textuelle, trop longue pour le jeu, et elle ouvre un sujet savant au milieu d’un niveau. | À Béthesda, on attendait que l’eau bouge. | panneau lu | panneau | oui, narrateur |
| Jarre | narrateur | Selon une ancienne tradition juive, les Lévites chantaient et jouaient sur quinze marches du Temple, autant que les cantiques des degrés : les psaumes 120 à 134. | Long. | Les Lévites chantaient sur les marches du Temple. | panneau lu | panneau | oui, narrateur |
| Sphère | narrateur | « Ce n’est pas un esprit de timidité que Dieu nous a donné, mais un esprit de force, d’amour et de sagesse. » (2 Timothée 1.7) | Citation juste. 6500 ms. | Garder. | 6500 ms | 700 ms après lecture | non |
| Prière | narrateur | « Lève-toi, Éternel ! » (Psaume 3.8) « Dieu se lève, ses ennemis se dispersent… Comme la fumée se dissipe, tu les dissipes. » (Psaume 68.2-3) | Demandé 9000 ms. Deux références dans une phrase. | Garder les versets, les dire l’un après l’autre. | 9000 ms | un verset, puis l’autre | non |
| Récompense | narrateur | Ta réponse à Jésus te donne du courage : tu pars avec cinq pains. | Clair. Départ 1500 ms après le début du niveau. | Garder. | 5200 ms | 700 ms | non |
| Étoiles | narrateur | Tu as assez d’étoiles pour un nouveau personnage. Ouvre Pause, puis Personnages. | Clair. | Garder. | 6500 ms | 700 ms | non |
| Mots | narrateur | Chaque mot juste remplit ta sphère de lumière. | Clair. | Garder. | 5200 ms | 700 ms | non |

Les autres jarres de `FAITS` et de `SIMPLE` ont le même défaut de longueur. La même règle suffit : une idée, une phrase, moins de 90 caractères quand c’est possible.

## Prononciation à écouter

Rien de ceci n’a été entendu. Ce sont des risques, liés à [#116](https://github.com/vbelleton/le-manuscrit-perdu/issues/116) et [#53](https://github.com/vbelleton/le-manuscrit-perdu/issues/53).

| Texte | Risque | Voix |
| --- | --- | --- |
| Toute phrase avec « est », « c’est », « s’est » | « haie steu » au lieu de « è » | toutes, y compris Jésus et le narrateur si le défaut s’entend |
| Béthesda, Qumrân, Goliath, Bartimée, Lévites | nom propre mal lu | narrateur surtout |
| six heures, 22, 38, 150, Iᵉʳ | chiffre lu autrement | professeur, narrateur |
| ha-ssent, dans la prise de Matthieu 5.44 | graphie d’atelier, à ne pas remettre dans le texte du jeu | Jésus, seulement si la prise actuelle est fautive |
| ΜΗ ΦΟΒΟΥ et les autres lignes grecques | le grec est affiché ; la voix dit le français | Jésus |

Ne pas régénérer Jésus ni le narrateur pour un simple soupçon. Écouter d’abord. Régénérer seulement si le défaut s’entend, ou si le texte change.

## Scènes relues

**46 scènes** ont été relues : introduction (7 décors), défi du bus, rêve d’apprentissage, 11 niveaux, 9 rêves avec leurs choix, film final, 3 scènes témoins, combat spirituel, duel du menteur, boss du Temple, fins de niveau, jarres, phrases communes.

Les versets affichés dans le décor et le psautier ont été regardés seulement quand une réplique s’y appuie. Ils ne sont pas tous réécrits ici : le jeu les donne comme Louis Segond 1910.

## Ce qui n’a pas été vérifié

- L’écoute réelle des voix, y compris Jésus et le narrateur.
- Le minutage perçu en jouant : les durées ci-dessus sont celles du code, pas celles d’une partie chronométrée.
- Les positions des personnages à l’écran. Le ticket #118 les cite ; cette proposition porte sur les textes, les échanges et les pauses.
- Le confort des sous-titres (#87) : le réglage existe, éteint au départ.
- Les prises Qwen3-TTS elles-mêmes : l’atelier de génération n’est pas dans le dépôt.
