# Ticket #149 : voix selon le personnage incarné (niveaux Daniel et David)

STATUT : correctif proposé, non appliqué. Aucun fichier de index.html, VERSION, HISTORIQUE.md ni texte biblique n'est modifié.

## Cause

Les niveaux `Fosse` (role='daniel') et `Vallee` (role='david') dans construction/niv2.js imposent un rôle. Leur réplique d'arrivée est dite avec `dit(..., 'heros')`.

Dans le patch de construction/ed98.py, le clip vocal est choisi ainsi :

    const k=cleVoix(t),b=qui==='heros'&&elle_()&&CLIPS['heroine|'+k]||CLIPS[qui+'|'+k]||CLIPS[k];

`elle_()` ne regarde que `tresor.qui` et `localStorage.moi`, jamais le rôle du niveau (`window.partie.role`). Résultat : une arrivée en fille, Ruth ou Anne déclenche la voix d'héroïne dans les niveaux Daniel et David.

La prière (`prieref`) et la synchronisation labiale (`peints.js`, `heroine|`) reposent sur le même `elle_()` et ont le même défaut.

## Correctif proposé (ed98.py, à appliquer par remplacement de chaîne)

1. Ajouter une fonction de voix qui ignore l'arrivée dans les niveaux à rôle :

    const voix_=()=>!(window.partie&&window.partie.role)&&elle_();

2. Remplacer, dans le clip vocal :

    qui==='heros'&&elle_()&&CLIPS['heroine|'+k]

   par :

    qui==='heros'&&voix_()&&CLIPS['heroine|'+k]

3. Même remplacement pour la prière (`prieref`) et pour le choix du clip dans peints.js, là où `elle_()` décide uniquement de la voix. Ne pas toucher à `moi_()` ni `genre_()` pour le visage et le texte du joueur dans les rêves, la maison et le film.

## Vérification attendue

- Arrivée fille, Ruth ou Anne, niveau fosse ou vallée : réplique d'arrivée en voix `heros`, prière en voix masculine.
- Niveaux sans rôle : comportement inchangé.
- Repli inchangé : `heros|...` puis clip sans préfixe.

## Limite

La voix dédiée Daniel ou David (option 4 du ticket) nécessite de nouvelles prises dans construction/tts/prises/ et n'est pas traitée ici.

Dans ce correctif, `genre_()` (formulations genrées) suit toujours l'arrivée. Ce point est à trancher avec le ticket.
