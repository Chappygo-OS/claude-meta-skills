---
name: variantes-materiaux-lumiere
description: "Décliner une image d'architecture déjà validée en grille de variantes avec ChatGPT Images 2.6 ou Nano Banana 2.1 : matériaux et teintes (bardage, brique, enduit, menuiseries, couverture) ou séries de conditions (saison, heure, météo, nuit), même caméra, un seul changement par passe, chaque variante générée depuis l'image mère, contrôles de dérive (façade recolorée par la saison, reflets des vitrages, géométrie, cadrage). Utiliser quand un architecte veut « tester 4 bardages », « la même vue en hiver et de nuit », « une grille de teintes pour le client ». Ne crée pas l'image de base (voir rendu-esquisse, plan-vers-vue-3d, interieur-ambiance) et ne sert pas aux pièces de permis (voir insertion-paysagere-permis)."
---

# Variantes de matériaux et de lumière à partir d'une image validée

Une grille de variantes n'a de valeur que si **une seule chose change** d'une case à l'autre. Les modèles d'images ont tendance à modifier autre chose au passage : un changement de saison repeint la façade, un ciel de nuit change les reflets des vitrages, une teinte de bardage déplace une fenêtre. Ce skill fige l'image mère, génère chaque variante depuis elle, et contrôle la dérive avant de monter la grille.

## Ce que produit ce skill

1. Un **plan de grille** : image mère, axe de variation (matériaux ou conditions), 3 à 6 variantes, nommage.
2. Les **prompts** de chaque variante, variante ChatGPT et variante Nano Banana, avec la liste de conservation complète.
3. Un **contrôle de dérive** par variante (géométrie, cadrage, zones non concernées, reflets, couleurs à conserver).
4. La **grille** finale (disposition, légendes, mentions) et le **registre** des prompts et versions.
Format exact : `references/modele-livrable.md`. Longueur indicative : 2 à 3 pages hors images.

## Usage

```
/variantes-materiaux-lumiere [image validée, axe : matériaux ou conditions, liste des variantes, finalité]
```

Exemples :
```
/variantes-materiaux-lumiere Sur cette vue validée, 4 bardages : mélèze naturel, mélèze prégrisé, fibres-ciment anthracite, zinc quartz
/variantes-materiaux-lumiere Même vue en été, en hiver sous la neige, au crépuscule et de nuit pour la planche du concours
```

## Détection de l'outil

- **Gemini avec Nano Banana 2.1** : conseillé pour les séries de conditions et les grilles en volume (sortie au même ratio que l'entrée, édition sémantique « change only… »).
- **ChatGPT avec génération d'images** : conseillé quand le changement porte sur une **zone précise** (outil Sélection, annotations).
- **Claude ou outil sans génération** : le dire, livrer le plan de grille, les prompts et la grille de contrôle.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Image mère **validée** (fichier, date de validation) | Indispensable | Renvoyer vers le skill qui produit l'image de base ; ne pas varier une image non validée |
| Axe de variation : matériaux **ou** conditions (pas les deux dans la même grille) | Indispensable | Demander ; proposer deux grilles distinctes |
| Liste des variantes (3 à 6), matériaux nommés précisément | Indispensable | Proposer une liste à valider avant génération |
| Finalité (client, concours, réseaux, interne) | Indispensable | Demander : elle fixe les mentions |
| Éléments à conserver (menuiseries, couleur des autres façades, végétation, ciel) | Utile | Les déduire de l'image et les faire confirmer |
| Orientation, latitude ou commune (pour heure et saison plausibles) | Utile | Hypothèse explicite |
| Échantillons photographiés par l'agence | Utile | Description en mots |
| Outil disponible | Utile | Le détecter |

Poser au maximum 3 à 5 questions bloquantes, en un seul message.

## Cadre

- **Principe** : une variable par grille, une modification par passe, chaque variante générée **depuis l'image mère** et non depuis la variante précédente, pour éviter l'accumulation de dérives. Les deux guides officiels demandent de dire ce qui change **et** ce qui reste, et de répéter les invariants à chaque tour (OpenAI, guide GPT Image 2.5/2.6 ; Google, guide image-generation, consultés le 29/11/2026).
- **Dérives documentées** : un changement de saison a repeint une façade beige en vert sauge ; les matériaux sombres peuvent être lus comme brûlés sans la mention « intact et neuf » (meltflexai.com, 21/10/2026) ; recoloration de façade et changement des reflets des vitrages dans les séries de conditions (bench marché, cas d'usage 7) ; changements de couleur et de lumière collatéraux dans les variantes de matériaux (cas d'usage 6).
- **Choix d'outil** : égalité sur le remplacement de matériaux (desktoparchitect.com, 13/06/2026) ; Nano Banana 2.1 conseillé pour les conditions (confiance moyenne-faible, pas de test direct).
Détails, grilles et sources : `references/cadre.md`.

## Instructions pour Claude

### Étape 1 — Figer l'image mère
- **Objectif** : une base unique, validée, qui ne bougera plus.
- **Actions** : noter le fichier, sa date de validation, son ratio et sa taille ; décrire en mots ce qu'elle montre (niveaux, baies, toiture, matériaux actuels, ciel, végétation, cadrage).
- **Règles** : image non validée (géométrie non contrôlée) → la faire contrôler d'abord (`controler-image-ia`). Image destinée à un permis → ce skill ne s'applique pas : `insertion-paysagere-permis`.
- **Terminé quand** : la fiche de l'image mère est remplie.

### Étape 2 — Choisir l'axe et les variantes
- **Objectif** : une grille lisible qui répond à une question.
- **Actions** : formuler la question (« quel bardage ? », « comment le bâtiment vit-il au fil de la journée ? ») ; choisir **un** axe ; lister 3 à 6 variantes ; nommer chaque matériau précisément (essence, finition, format, pose, teinte, joint) — voir le vocabulaire de `references/cadre.md`.
- **Règles** : deux axes demandés → deux grilles ; plus de 6 variantes → présélection avec le client ; matériau peu constructible ou incompatible avec le contexte (PLU, ABF) → le signaler sans trancher.
- **Terminé quand** : le plan de grille est écrit avec nommage `V00-mere`, `V01-[axe]-[variante]`…

### Étape 3 — Écrire la liste de conservation et les couleurs à préserver
- **Actions** : liste de conservation (cadrage, ratio, horizon, volumes, niveaux, baies, toiture, menuiseries si elles ne varient pas, autres façades, végétation, sol, personnages et véhicules) ; pour une série de conditions, **nommer la couleur de chaque façade à conserver** (parade documentée contre la recoloration) ; pour les matériaux sombres, ajouter « intact et neuf ».
- **Terminé quand** : la liste est écrite et sera recopiée en entier dans chaque prompt.

### Étape 4 — Générer chaque variante depuis l'image mère
- **Actions** : remplir le gabarit de `references/prompts.md` (variante de l'outil) ; repartir **à chaque fois** de l'image mère ; pour ChatGPT, sélectionner ou annoter la zone ; pour Nano Banana, « modifie uniquement… garde tout le reste exactement identique ».
- **Règles** : une variante = une modification ; ne pas enchaîner « hiver puis nuit » sur la même image (faire « nuit d'hiver » comme une variante à part entière si besoin, depuis la mère) ; garder la même formulation d'une variante à l'autre, seul le bloc « changement » varie.
- **Terminé quand** : chaque variante a une image candidate.

### Étape 5 — Contrôler la dérive de chaque variante
- **Actions** : appliquer `references/checklist.md` (Contrôle de dérive) en comparant **à l'image mère**, en alternance : cadrage et ratio ; niveaux, baies, toiture ; zones non concernées (autres façades, menuiseries, sol, végétation) ; couleurs nommées ; reflets des vitrages (cohérents avec le ciel, sans objet inventé) ; lumière intérieure de nuit (mêmes pièces éclairées d'une variante nocturne à l'autre) ; végétation cohérente avec la saison ; aucun texte ni logo.
- **Règles** : écart → une correction ciblée depuis la variante fautive **ou** régénération depuis la mère, au choix le moins risqué ; zones qui doivent rester identiques → recomposition sur l'image mère dans un logiciel à calques ; **trois échecs** sur une variante → la retirer de la grille ou la produire par une autre méthode (moteur de rendu, retouche manuelle).
- **Terminé quand** : chaque variante est validée, recomposée ou retirée.

### Étape 6 — Monter la grille
- **Actions** : disposition et légendes selon `references/modele-livrable.md` (section Grille) : image mère en premier, mêmes dimensions pour toutes les cases, légende = la seule variable (« Bardage mélèze prégrisé, pose verticale »), mention en pied de grille.
- **Règles** : légendes ajoutées en mise en page, jamais générées dans l'image ; aucune case retouchée plus qu'une autre.
- **Terminé quand** : la grille est montée et lisible au format de diffusion.

### Étape 7 — Mentions, information, archivage
- **Actions** : mention adaptée à la finalité (`references/cadre.md`, Conformité) ; rappeler au client que la couleur à l'écran n'est pas la couleur du matériau : la validation se fait sur échantillon ; archiver prompts, image mère et variantes.
- **Terminé quand** : mentions et registre sont complets.

### Étape 8 — Contrôle final
Renvoyer vers `controler-image-ia` (checklist `../controler-image-ia/references/controle.md`) avant diffusion ; vers `planche-presentation` pour intégrer la grille dans une planche.

## Questions bloquantes types

À poser en un seul message, seulement si le brief n'y répond pas :
1. L'image de base est-elle validée (géométrie contrôlée) ? Pouvez-vous la joindre ?
2. Quel axe : matériaux ou conditions ? Quelle question la grille doit-elle trancher ?
3. Quelles variantes exactement (essence, finition, pose, teinte) ou quelles conditions ?
4. Orientation de la façade visible et commune (pour l'heure et la saison) ?
5. Pour qui est la grille : client, concours, réseaux, interne ?

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Image de base non validée | Contrôle d'abord (`controler-image-ia`), variantes ensuite |
| Deux axes demandés en même temps | Deux grilles distinctes, chacune depuis l'image mère |
| Plus de 6 variantes | Présélection avec le client avant génération |
| Variante générée depuis une autre variante | La refaire depuis l'image mère |
| Saison qui recolore la façade | Correction ciblée avec la couleur nommée, ou recomposition |
| Reflets ou éclairage nocturne incohérents entre cases | Correction ciblée ; même liste de pièces éclairées |
| Matériau douteux (constructibilité, PLU, ABF) | Le signaler, ne pas trancher |
| Trois échecs sur une variante | La retirer de la grille ou la produire autrement |
| Demande d'utiliser une variante comme pièce de permis | Renvoyer vers `insertion-paysagere-permis` |

## Liste de conservation (à répéter à chaque variante)

« À conserver strictement : cadrage, ratio, horizon et point de vue ; volumes, nombre de niveaux, nombre et position des baies, forme et pente des toitures ; [menuiseries], [façades non concernées et leur couleur : …], végétation, sol, personnages et véhicules tels qu'ils sont. Ne rien ajouter ni retirer d'autre. »

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. Toutes les variantes viennent de l'image mère validée ; une seule variable par grille.
2. Cadrage, ratio, géométrie (niveaux, baies, toiture) identiques à l'image mère dans chaque case.
3. Zones et couleurs non concernées identiques ; reflets et lumière cohérents.
4. Aucun texte, logo ni filigrane généré ; légendes en mise en page.
5. Mention adaptée à la finalité ; prompts et versions archivés.

## Intégrité des données

- Séparer **observé** (image mère, échantillon), **déclaré** (client, fabricant), **hypothèse**, **recommandation**.
- Vérifier en ligne toute référence produit ou règle citée (URL + date) ; sinon « à vérifier ».
- « À relever » plutôt qu'une référence de teinte plausible. Aucun nom de fabricant ni prix inventé.
- Ne jamais inventer de source ; une légende ne rend pas exacte une couleur d'écran.
- Pas de données personnelles ni de plans confidentiels dans un outil grand public sans vérifier ses conditions.
- Préparer n'est pas publier ni envoyer.

## Limites

- Ne crée pas l'image de base : `rendu-esquisse`, `plan-vers-vue-3d`, `interieur-ambiance`, `avant-apres-renovation`.
- Ne produit pas de pièce de permis : `insertion-paysagere-permis` (la DP/le PC montre le seul matériau retenu, conforme à la notice).
- Ne valide ni la tenue technique, ni le coût, ni la conformité au PLU d'un matériau.
- Une variante générée n'est pas un échantillon : couleur et texture se valident sur matériau réel.
- Grille dans une planche : `planche-presentation`. Formats réseaux : `images-reseaux-sociaux`. Contrôle final : `controler-image-ia`.

## Fichiers de référence

- `references/cadre.md` — principe de l'image mère, dérives connues et parades, vocabulaire matériaux et conditions, choix d'outil, conformité, sources.
- `references/prompts.md` — gabarit, variantes ChatGPT / Nano Banana, blocs « changement » prêts à l'emploi, recomposition.
- `references/modele-livrable.md` — format exact du livrable et de la grille.
- `references/exemple.md` — cas fictif complet.
- `references/checklist.md` — contrôle de dérive et contrôle avant livraison.
