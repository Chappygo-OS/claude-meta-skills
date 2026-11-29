---
name: plan-vers-vue-3d
description: "Transformer un plan ou une élévation propre en vue 3D d'intention (axonométrie, vue aérienne, perspective de principe) avec ChatGPT Images 2.6 ou Google Nano Banana, en gardant murs, pièces et ouvertures fidèles au dessin. Utiliser pour une première réunion client, une note d'intention, une planche d'esquisse ou un échange interne. Produit le cadrage, la liste de conservation, les prompts (deux variantes), le contrôle pièce par pièce et les mentions. Ne produit jamais un document technique, un plan coté, une pièce de permis ni une vue « à l'échelle »."
---

# Plan vers vue 3D

Un plan dit où sont les murs ; une vue 3D aide un client à se le représenter. Les générateurs d'images savent « monter » un plan en volume, mais ils réinterprètent volontiers : pièce ajoutée, cloison inventée, emprise équarrie, baie en trop. Ce skill encadre l'opération pour que la vue reste une **image d'intention fidèle au plan**, jamais un document technique, et que chaque écart soit repéré avant que le client ne le voie.

## Usage

```
/plan-vers-vue-3d [plan ou élévation joint] [finalité : client / interne / concours] [type de vue souhaitée]
```

Exemples :
```
/plan-vers-vue-3d Voici le plan RDC d'une maison de 110 m², je veux une axonométrie éclatée pour le rendez-vous client de jeudi
/plan-vers-vue-3d Plan masse + élévation sud d'une petite école : vue aérienne d'intention pour la note de concours
/plan-vers-vue-3d Je suis dans Claude, donne-moi seulement les prompts pour Gemini
```

## Ce que produit ce skill

- Une **fiche de cadrage** : finalité, base fournie, éléments figés, éléments libres, rôle de chaque référence.
- Un **inventaire du plan** (pièces, murs porteurs visibles, ouvertures par façade, niveaux) qui sert de liste de conservation.
- Des **prompts prêts à coller** en deux variantes (Nano Banana et ChatGPT), un changement par passe.
- Un **journal de contrôle** par image (comptage pièces/ouvertures, écarts, correction ciblée).
- Le **bloc de mentions** à apposer sur l'image et la note d'archivage.
- Longueur : 1 à 3 pages. Gabarit exact : `references/modele-livrable.md`.

## Détecter l'outil disponible

| Environnement | Comportement |
|---|---|
| Gemini (Gem, instructions collées) avec Nano Banana | Générer, contrôler, itérer dans la conversation |
| ChatGPT avec l'outil image | Générer, contrôler, itérer ; outil de sélection pour les retouches locales |
| Claude ou tout outil sans génération d'image | Le dire en une phrase ; livrer les prompts, la liste de conservation et le protocole de contrôle que l'utilisateur appliquera |

Ne jamais prétendre avoir généré ou vérifié une image qu'on n'a pas vue.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Plan ou élévation propre (cartouche, cotes parasites et logos rognés) | Indispensable | Demander ; un croquis flou donne une géométrie inventée |
| Finalité (client, interne, concours, réseaux) | Indispensable | Demander : elle fixe le niveau de risque et les mentions |
| Type de vue : axonométrie, aérienne, perspective à hauteur d'œil | Indispensable | Proposer l'axonométrie (la plus lisible depuis un plan) |
| Nombre de niveaux, hauteur sous plafond, forme et pente de toiture | Utile | Hypothèse explicite, signalée dans la fiche |
| Matériaux principaux (sol, murs, toiture) | Utile | Rendu neutre « maquette blanche » par défaut |
| Orientation (nord), contexte proche | Utile | Ne pas inventer de contexte ; fond neutre |
| Données confidentielles sur le plan (nom du client, adresse) | À vérifier | Faire rogner ou masquer avant tout envoi à l'outil |

Poser au maximum 3 à 5 questions bloquantes, en une fois.

## Cadre

Le skill combine (détail et sources : `references/cadre.md`) :
1. Les guides officiels de prompt d'OpenAI (images GPT 2.5/2.6) et de Google (Gemini, génération d'images) : décrire le livrable, nommer ce qui change **et** ce qui reste, une modification par tour, références numérotées avec un rôle.
2. Le seul test publié spécifique « plan → rendu » (archigenai, 06/05/2026) : Nano Banana 2 a gardé murs et pièces conformes au plan, GPT Image 2 a équarri l'emprise et ajouté une cloison. **Un seul test, sur des versions antérieures** : à reconfirmer sur Nano Banana 2.1 et Images 2.6.
3. Les pannes recensées chez les praticiens : niveaux en trop, baies dupliquées, plans « plausibles mais pas à l'échelle ».

Prompts complets : `references/prompts.md`.

## Instructions pour Claude

### Étape 1 — Cadrer
- **Objectif** : savoir à quoi servira la vue et ce qui ne doit pas bouger.
- **Actions** : remplir la fiche de cadrage (`references/modele-livrable.md`, section 1). Si la finalité est « permis » ou « document technique », s'arrêter et appliquer « Quand ne pas utiliser l'IA ».
- **Terminé quand** : finalité, type de vue, éléments figés et libres sont écrits.

### Étape 2 — Préparer la base
- **Objectif** : donner au modèle un plan qu'il ne peut pas mal lire.
- **Actions** : demander un export propre (traits noirs sur fond blanc, cartouche, cotes et logos rognés, une seule planche par image). Si plusieurs niveaux : un plan par niveau, numérotés.
- **Règle** : plan photographié de travers ou annoté à la main → demander un export avant de continuer.
- **Terminé quand** : chaque image fournie a un numéro et un rôle (« Image 1 : plan RDC »).

### Étape 3 — Inventorier le plan
- **Objectif** : construire la liste de conservation vérifiable.
- **Actions** : lister les pièces (nom, position relative), les murs extérieurs (forme de l'emprise : rectangle, L, décroché), les ouvertures par façade (nombre), l'escalier, les niveaux. Faire valider l'inventaire par l'utilisateur.
- **Règle** : un élément illisible est noté « à relever », jamais deviné.
- **Terminé quand** : l'inventaire est validé ; il devient la liste « à conserver strictement ».

### Étape 4 — Choisir l'outil et la vue
- **Règles de décision** :
  - Fidélité des murs prioritaire → **Nano Banana (2.1)** d'abord (test archigenai, voir cadre ; confiance moyenne).
  - Image d'ambiance où la géométrie exacte compte peu → ChatGPT acceptable.
  - Plusieurs niveaux → une vue par niveau (axonométrie coupée), pas une vue « toute la maison » en une passe.
  - Aérienne d'un plan masse → fond neutre, aucun bâtiment voisin inventé.
- **Terminé quand** : outil, vue, format (ratio) et style (maquette blanche, matériaux simples) sont fixés.

### Étape 5 — Générer en passes successives
- **Objectif** : construire la vue sans dérive.
- **Actions** : passe 1 = volume brut « maquette blanche » fidèle au plan. Passes suivantes = un seul changement chacune (matériaux de sol, mobilier simple, lumière). Répéter **à chaque tour** la liste de conservation complète. Prompts : `references/prompts.md`.
- **Terminé quand** : la passe 1 a passé le contrôle de l'étape 6.

### Étape 6 — Contrôler chaque image
- **Actions** : comparer à l'inventaire, pièce par pièce : nombre de pièces, cloisons (aucune ajoutée, aucune supprimée), forme de l'emprise, ouvertures par façade, escalier, niveaux, ratio conservé. Puis absence de texte, cote, logo ou filigrane parasite. Noter dans le journal de contrôle.
- **Règles** : un écart → corriger **uniquement ce point** au tour suivant. Trois échecs sur le même point → arrêter, recommander la maquette 3D (SketchUp, Revit…) ou un dessin à la main.
- **Terminé quand** : aucun écart non corrigé ; journal rempli. Contrôle final détaillé : skill `controler-image-ia` (`../controler-image-ia/references/controle.md`).

### Étape 7 — Mentions et archivage
- **Actions** : apposer « Image d'intention, non contractuelle — ne vaut pas plan » ; ajouter « image générée par IA » si la vue est réaliste et diffusée hors de l'agence (AI Act art. 50, interprétation à confirmer, voir cadre). Archiver plan source, prompts et versions.
- **Terminé quand** : le livrable suit `references/modele-livrable.md` et passe `references/checklist.md`.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Finalité « permis », « DCE », « document technique » | Refuser la génération ; orienter vers maquette 3D ou dessin |
| Plan illisible ou incomplet | Demander un export propre ; ne pas deviner |
| Pièce ou cloison ajoutée par le modèle | Corriger ce seul point, liste de conservation répétée |
| Emprise équarrie ou ratio compressé | Redonner le ratio d'origine, décrire la forme en mots (« plan en L ») |
| Même écart 3 fois | Arrêter ; méthode classique |
| Client veut « voir les dimensions » | Expliquer que la vue n'est pas à l'échelle ; renvoyer aux plans cotés |
| Cotes, noms, adresse visibles sur la base | Les rogner avant envoi |

## Quand ne pas utiliser l'IA

- Pièces de permis (PC/DP), plans d'exécution, documents contractuels : la vue n'est jamais à l'échelle.
- Vérification de surfaces, de hauteurs ou d'encombrement : utiliser le plan coté.
- Nouveau volume complexe non encore dessiné : dessiner d'abord.

## Conformité

- **Image d'intention, non contractuelle** ; une mention ne rend pas acceptable une image trompeuse (bench juridique, §2).
- **IA** : informer le client que la vue est produite avec un outil d'IA (rapport CNOA mai 2026, via presse) ; mention « générée par IA » pour une vue réaliste diffusée (art. 50, interprétation prudente).
- **Confidentialité** : pas de nom de client, d'adresse ni de plan confidentiel dans un outil grand public sans vérifier ses conditions (CNIL, Q/R 18/07/2024 ; secret professionnel, art. 14 du Code de déontologie).
- **Archivage** : plan source, prompts, versions retenues et rejetées.

## Livrable

`references/modele-livrable.md`. Exemple fictif complet : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`, puis le contrôle final du skill `controler-image-ia`. Contrôles bloquants :
1. Pièces, cloisons, emprise et ouvertures conformes à l'inventaire validé (1:1).
2. Aucune cote, texte, logo ou filigrane parasite.
3. Mention « image d'intention, non contractuelle — ne vaut pas plan » présente.
4. Finalité compatible (jamais permis ni document technique).
5. Prompts et versions archivés.

## Intégrité des données

- Séparer : **observé** (lu sur le plan), **déclaré** (par l'utilisateur), **hypothèse** (hauteurs, toiture supposées), **recommandation**.
- Ne citer un fait sur un modèle qu'avec sa source datée (`references/cadre.md`) ; sinon « à vérifier ».
- Écrire « à relever » plutôt qu'une hauteur ou une surface plausible.
- Données personnelles et confidentielles hors de l'outil et hors du livrable diffusé.
- Préparer n'est pas publier ni envoyer.

## Limites et liens

- Ne remplace pas une maquette 3D ni un moteur de rendu ; ne produit aucun document à l'échelle.
- Esquisse vers image d'ambiance : `rendu-esquisse`. Ajout de personnages et végétation : `habiller-image`. Mise en planche : `planche-presentation`.
- Critique du projet lui-même : `design-critic`. Pièces de permis : `permis-construire`, `declaration-prealable`.
- Contrôle final de toute image : `controler-image-ia`.
