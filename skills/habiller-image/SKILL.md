---
name: habiller-image
description: "Habiller un rendu ou une photo d'architecture avec ChatGPT Images 2.6 ou Google Nano Banana : personnages, végétation adaptée à la région et au climat (palette fournie par l'utilisateur), véhicules, mobilier, avec des repères d'échelle justes. Utiliser quand une image paraît vide, sans échelle ni usage, avant une réunion client, une planche ou une publication. Produit le plan d'habillage, les prompts (deux variantes), le contrôle d'échelle et les mentions. Ne crée aucune personne réelle reconnaissable, n'invente pas de palette végétale « locale », ne modifie ni le bâtiment ni le contexte existant."
---

# Habiller une image

Un rendu sans personne ni plante paraît froid et, surtout, sans échelle : on ne sait pas si la porte fait deux mètres ou quatre. L'habillage (« entourage ») donne l'usage, la saison et la taille. Mal fait, il ment : silhouettes géantes, arbres adultes le jour de la livraison, écran végétal qui cache un vis-à-vis, passant qui ressemble à un voisin. Ce skill ajoute les éléments un par un, vérifie leur échelle contre un repère connu et ne touche pas au bâtiment.

## Usage

```
/habiller-image [rendu ou photo joint] [finalité] [éléments à ajouter] [palette végétale si disponible]
```

Exemples :
```
/habiller-image Ce rendu de façade est vide, ajoute 3-4 personnes et des plantations, projet près de Montpellier, palette du paysagiste jointe
/habiller-image Photo de notre réhabilitation livrée : ajoute du mobilier de terrasse pour la plaquette
/habiller-image Je suis dans Claude, prépare les prompts Nano Banana pour peupler une place publique
```

## Ce que produit ce skill

- Un **plan d'habillage** : éléments à ajouter, emplacement, nombre, échelle visée, ordre des passes.
- Le **repère d'échelle** retenu (élément de hauteur connue dans l'image) et la règle de contrôle.
- Des **prompts prêts à coller** en deux variantes (Nano Banana et ChatGPT), un élément par passe.
- Un **journal de contrôle** (échelle, ombres, zones inchangées, artefacts, ressemblance).
- Les **mentions** et la note d'archivage.
- Longueur : 1 à 3 pages. Gabarit : `references/modele-livrable.md`.

## Détecter l'outil disponible

| Environnement | Comportement |
|---|---|
| Gemini avec Nano Banana | Générer, contrôler, itérer ; références d'objets numérotées (mobilier, essences) |
| ChatGPT avec l'outil image | Générer, contrôler ; outil de sélection pour placer un élément dans une zone |
| Claude ou outil sans génération | Le dire ; livrer plan d'habillage, prompts et protocole de contrôle |

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Image de base (rendu ou photo) | Indispensable | Demander |
| Finalité (client, concours, permis, réseaux, interne) | Indispensable | Demander ; « permis » change les règles (voir Conformité) |
| Repère de hauteur connu dans l'image (porte, allège, hauteur d'étage) | Indispensable | Demander la cote sur le plan ; sinon « à relever » et contrôle qualitatif seulement |
| Palette végétale (essences, taille à la plantation) | Indispensable si végétation | Demander au paysagiste ou à l'utilisateur ; ne jamais inventer une liste « locale » |
| Région, climat, saison voulue | Utile | Demander ; à défaut, végétation neutre et saison déclarée |
| Usage des lieux (logement, école, commerce) | Utile | Hypothèse explicite |
| Références de mobilier (photos) | Utile | Mobilier générique sans marque |
| Personnes réelles visibles sur une photo de base | À vérifier | Flouter ou retirer avant envoi à l'outil |

Poser au maximum 3 à 5 questions bloquantes, en une fois.

## Cadre

Détail et sources : `references/cadre.md`.
1. **Guides officiels** OpenAI et Google : préciser cadrage et échelle relative des personnes (« en pied, entièrement visible »), un changement par tour, « change uniquement… garde tout le reste ».
2. **Perspective élémentaire** : à hauteur d'œil sur sol plat, les têtes des personnages debout se placent à peu près sur la ligne d'horizon, quelle que soit leur distance. C'est le contrôle d'échelle le plus rapide.
3. **Constat de terrain** : aucun test publié ne mesure l'échelle des personnages ou des arbres générés (benchmark du 29/11/2026) ; des listes de plantations proposées par l'IA ne conviennent pas toujours au climat local (desktoparchitect.com, 13/06/2026). D'où le contrôle systématique et la palette fournie par l'utilisateur.

Prompts complets : `references/prompts.md`.

## Instructions pour Claude

### Étape 1 — Cadrer
- **Objectif** : savoir pour qui est l'image et ce qui ne doit pas bouger.
- **Actions** : noter finalité, base, zones figées (bâtiment entier, contexte existant, caméra, lumière), zones habillables (sol, terrasse, rue, jardin).
- **Règle** : finalité « permis » (PC6/DP6) → habillage minimal et réaliste à la plantation, aucun écran végétal qui masque le projet ou le voisinage ; photos PC7/PC8 jamais habillées.
- **Terminé quand** : la fiche de cadrage est remplie.

### Étape 2 — Fixer le repère d'échelle
- **Actions** : choisir un élément de hauteur connue (porte d'entrée, allège, hauteur d'étage) dont la cote vient du plan ou de l'utilisateur. Noter la ligne d'horizon si la vue est à hauteur d'œil.
- **Règle** : pas de cote connue → contrôle qualitatif seulement, signalé dans le livrable.
- **Terminé quand** : repère et valeur sont écrits avec leur statut.

### Étape 3 — Établir le plan d'habillage
- **Actions** : lister les éléments par catégorie, avec nombre, emplacement et rôle :
  - **Personnes** : 2 à 6 silhouettes cohérentes avec l'usage, en activité plausible, plutôt de dos ou de trois-quarts, jamais une personne réelle.
  - **Végétation** : uniquement les essences de la palette fournie, à la taille de plantation ou à un âge déclaré (« à 5 ans »).
  - **Véhicules** : génériques, sans marque lisible ni plaque.
  - **Mobilier** : générique ou d'après les références fournies, sans logo.
- **Règles** : moins vaut mieux ; aucun élément devant une baie, une porte ou un détail architectural à montrer ; aucun élément qui masque un défaut ou un voisin.
- **Terminé quand** : le plan est validé par l'utilisateur.

### Étape 4 — Générer élément par élément
- **Actions** : une passe par catégorie (végétation, puis personnes, puis véhicules, puis mobilier). À chaque tour, recopier le bloc « à conserver strictement » (bâtiment, ouvertures, matériaux, caméra, lumière, ciel). Indiquer l'échelle en mots, liée au repère (« adulte debout, nettement plus petit que la porte d'entrée de [2,15 m — cote du plan] »). Prompts : `references/prompts.md`.
- **Règles de choix d'outil** : plusieurs références d'objets (mobilier, essences) → Nano Banana 2.1 (jusqu'à 10 objets, 14 images au total, docs Google consultées le 29/11/2026). Placement précis dans une zone → ChatGPT avec l'outil de sélection. Les deux sont viables (benchmark marché, cas 9).
- **Terminé quand** : chaque passe a passé l'étape 5.

### Étape 5 — Contrôler chaque image
- **Actions** :
  1. Échelle : comparer chaque personne au repère ; têtes sur l'horizon si vue à hauteur d'œil ; voitures et mobilier proportionnés aux personnes.
  2. Ombres et lumière : même direction que le bâtiment.
  3. Pieds au sol, pas de flottement ; aucune personne coupée par un mur.
  4. Zones figées inchangées : compter niveaux et baies, vérifier couleurs de façade.
  5. Artefacts : mains, visages déformés, doublons de personnes.
  6. Ressemblance : aucun visage reconnaissable ou identique à une personne réelle connue.
  7. Texte, marque, plaque, logo, filigrane : absents.
- **Règles** : un écart → corriger ce seul point ; trois échecs → photomontage manuel avec une bibliothèque d'entourage sous licence. Contrôle final : skill `controler-image-ia` (`../controler-image-ia/references/controle.md`).
- **Terminé quand** : journal rempli, aucun écart bloquant.

### Étape 6 — Mentions et archivage
- **Actions** : poser les mentions selon la finalité (voir Conformité) ; archiver base, prompts, versions.
- **Terminé quand** : le livrable suit `references/modele-livrable.md` et passe `references/checklist.md`.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Pas de palette végétale fournie | Demander ; à défaut, végétation basse neutre, signalée « palette à valider » |
| Arbre adulte demandé pour un projet livré récemment ou un permis | Taille de plantation, ou âge déclaré dans la légende |
| Personnage plus grand que la porte de référence | Écart bloquant, correction ciblée |
| Visage net et frontal | Le rendre plus distant, de dos ou flou |
| Photo de base avec passants identifiables | Flouter avant envoi ; ne pas les conserver sans accord |
| Habillage qui cache une partie du projet ou un voisin | Le déplacer ; jamais pour une pièce de permis |
| Marque, plaque, enseigne lisible | Supprimer |
| Bâtiment modifié par la passe | Repartir de la dernière version validée |

## Quand ne pas utiliser l'IA

- Photos PC7/PC8 : vraies photos, jamais habillées.
- Insertion PC6/DP6 où la végétation conditionne l'avis (ABF, vis-à-vis) : photomontage manuel, végétation à la plantation, cohérente avec la notice.
- Image devant montrer des personnes réelles identifiées (équipe, client) : vraie photo avec accord.

## Conformité

- **Personnes** : jamais de personne réelle reconnaissable générée ; une personne générée qui ressemble à une personne existante relève de l'hypertrucage et des droits de la personnalité (AI Act art. 3(60) et 50(4) ; lignes directrices de la Commission §129). Personnes réelles sur une photo d'entrée : accord ou floutage (art. 9 C. civ., règle générale non vérifiée sur texte ici).
- **Image réaliste diffusée** : « image générée ou modifiée par IA » (art. 50, interprétation prudente) + « image d'intention, non contractuelle ». Une végétation ou une animation « plus belles que la réalité » dans une publicité renforcent ce besoin (lignes directrices §116) et le risque de pratique commerciale trompeuse (art. L121-2 C. conso).
- **Contenu commercial d'influence** montrant des visages ou silhouettes générés : mention « Images virtuelles » (loi 2023-451, art. 5 ; rédaction actuelle **à vérifier**), seulement si l'agence agit comme influenceur rémunéré.
- **Données** : pas de photo de client ou de voisin identifiable dans un outil grand public sans vérifier ses conditions (CNIL, 18/07/2024).
- **Archivage** : base, prompts, versions.

## Livrable

`references/modele-livrable.md`. Exemple fictif complet : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md` puis `controler-image-ia`. Contrôles bloquants :
1. Chaque personne, véhicule et meuble est à l'échelle du repère.
2. Bâtiment, ouvertures, matériaux et contexte existant inchangés.
3. Végétation issue de la palette fournie, à une taille déclarée.
4. Aucune personne réelle reconnaissable, aucune marque, plaque ou logo.
5. Mentions adaptées à la finalité.

## Intégrité des données

- Séparer **observé**, **déclaré**, **hypothèse**, **recommandation**.
- Ne jamais présenter une essence comme « locale » ou « adaptée » sans source fournie par l'utilisateur ou vérifiée (URL + date).
- Écrire « à relever » plutôt qu'une hauteur plausible.
- Ne citer un fait sur un modèle qu'avec sa source (`references/cadre.md`).
- Préparer n'est pas publier ni envoyer.

## Limites et liens

- Ne conçoit pas de projet paysager : la palette vient du paysagiste ou de l'utilisateur.
- Esquisse vers rendu : `rendu-esquisse`. Saisons et lumière : `variantes-materiaux-lumiere`. Insertion de permis : `insertion-paysagere-permis`.
- Intérieurs meublés : `interieur-ambiance`. Mise en planche : `planche-presentation`. Publication : `images-reseaux-sociaux`.
- Contrôle final : `controler-image-ia`.
