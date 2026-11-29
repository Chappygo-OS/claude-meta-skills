---
name: interieur-ambiance
description: "Produire une vue d'intérieur d'intention avec ChatGPT Images 2.6 ou Nano Banana 2.1 : soit à partir d'une planche d'ambiance (mood board) et d'une base (capture de maquette, plan mis en perspective, photo de pièce vide), soit en restylant la photo d'une pièce existante. Références numérotées avec un rôle chacune, dimensions, hauteur sous plafond et ouvertures conservées, mobilier plausible à l'échelle, aucun produit de marque. Utiliser quand un architecte, maître d'œuvre ou architecte d'intérieur veut « une ambiance pour le client », « restyler cette pièce », « montrer la cuisine en chêne et terrazzo ». Ne produit ni plan d'aménagement coté, ni liste d'achats, ni image de vente immobilière présentée comme réelle."
---

# Intérieur d'ambiance (planche d'ambiance → vue, ou restylage d'une pièce)

Une vue d'intérieur générée sert à faire partager une intention : matières, lumière, mobilier, atmosphère. Son danger principal est silencieux : la pièce change de taille, le plafond monte, une fenêtre se déplace, le canapé ne passe plus, une chaise de designer connue apparaît. Ce skill verrouille l'architecture de la pièce, donne un rôle à chaque référence et contrôle la plausibilité du mobilier.

## Ce que produit ce skill

1. Une **fiche de cadrage** : mode (A planche → vue, B restylage), finalité, ce qui est figé, ce qui change, références numérotées avec rôle.
2. Les **prompts** prêts à coller, variante ChatGPT et variante Nano Banana, une modification par passe.
3. Le **contrôle** de chaque image (dimensions, ouvertures, mobilier, marques, texte).
4. Les **mentions** à placer sous l'image et le **registre** des prompts et versions.
Format exact : `references/modele-livrable.md`. Longueur indicative : 2 à 3 pages hors images.

## Usage

```
/interieur-ambiance [mode A ou B, pièce, dimensions, planche d'ambiance ou liste de matériaux, finalité]
```

Exemples :
```
/interieur-ambiance Séjour de 6,20 × 4,10 m, HSP 2,50 m, capture SketchUp + 5 images de planche d'ambiance, pour le rendez-vous client
/interieur-ambiance Restyler la photo de cette cuisine existante : façades chêne clair, plan terrazzo, mêmes ouvertures
```

## Détection de l'outil

- **Gemini avec Nano Banana** : outil conseillé pour la fusion de plusieurs références (jusqu'à 14 images, dont jusqu'à 10 « objets » en 2.1).
- **ChatGPT avec génération d'images** : valable, notamment pour le remplacement de matériaux et les zones précises (Sélection, annotations).
- **Claude ou outil sans génération** : le dire, livrer prompts, fiche de cadrage et grille de contrôle.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Mode (A planche → vue / B restylage d'une photo) | Indispensable | Déduire de la base fournie, sinon demander |
| Base : capture de maquette, perspective ou photo de la pièce | Indispensable | Sans base : refuser la vue « finale », proposer seulement une image d'ambiance non spatiale, marquée comme telle |
| Dimensions de la pièce, hauteur sous plafond, position des ouvertures | Indispensable | « À relever » ; ne pas les supposer |
| Finalité (client, concours, réseaux, interne, vente) | Indispensable | Demander : elle fixe les mentions |
| Planche d'ambiance ou liste de matériaux, teintes, finitions | Utile | Proposer 2 pistes à valider avant génération |
| Mobilier souhaité avec dimensions | Utile | Mobilier générique, dimensions à contrôler |
| Éléments techniques fixes (poteau, radiateur, gaine, tableau électrique, poutre) | Utile | Les lister depuis la base ; demander confirmation |
| Outil disponible | Utile | Le détecter |

Poser au maximum 3 à 5 questions bloquantes, en un seul message.

## Cadre

- **Guides officiels** : nommer ce qui change **et** ce qui reste, répéter les invariants à chaque tour, numéroter les images de référence et leur donner un **rôle** (palette, texture, objet), une modification par tour (guide de prompt OpenAI GPT Image 2.5/2.6 ; guide Gemini image-generation, consultés le 29/11/2026).
- **Faiblesses connues** : dimensions et hauteurs modifiées, fenêtres et portes déplacées ou redimensionnées, murs retirés, mobilier qui ne tient pas (forum Chief Architect) ; produits de marque qui apparaissent (bench marché, cas d'usage intérieur) ; erreurs de comptage d'éléments répétés (fal.ai, 06/05/2026).
- **Choix d'outil** : Nano Banana 2.1 recommandé pour le restylage multi-références (confiance moyenne) ; ChatGPT à égalité sur le remplacement de matériaux (desktoparchitect.com, 13/06/2026).
Détails, sources et grilles : `references/cadre.md`.

## Instructions pour Claude

### Étape 1 — Cadrer
- **Objectif** : fixer le risque et le périmètre avant tout prompt.
- **Actions** : noter le mode, la finalité, la base, l'outil. Remplir la fiche de cadrage (`references/modele-livrable.md`, section 1).
- **Règles** :
  - Finalité **vente ou location** (annonce, VEFA, agence immobilière) → avertir : une image qui embellit les caractéristiques essentielles du bien relève des pratiques commerciales trompeuses (C. conso L121-2) et probablement de l'étiquetage AI Act ; mention obligatoire et pièce reconnaissable ; si le demandeur veut la présenter comme une photo réelle → refuser.
  - Pas de dimensions et pas de base → seulement une image d'ambiance non spatiale, étiquetée « ambiance, sans valeur dimensionnelle ».
- **Terminé quand** : la fiche de cadrage est remplie, manques marqués « à relever ».

### Étape 2 — Verrouiller l'architecture de la pièce
- **Objectif** : rendre la pièce contrôlable.
- **Actions** : rédiger la **liste de conservation** : dimensions perçues, hauteur sous plafond, nombre/position/dimensions des fenêtres et portes, murs, poteaux, poutres, radiateurs, gaines, sens d'ouverture des portes, sol si conservé, point de vue et focale. Choisir un **repère d'échelle** présent sur la base (hauteur de porte mesurée, allège).
- **Terminé quand** : liste de conservation et repère d'échelle écrits.

### Étape 3 — Numéroter les références et leur donner un rôle
- **Objectif** : que chaque image apporte une seule chose.
- **Actions** : « Image 1 : base (pièce à conserver). Image 2 : palette de couleurs seulement. Image 3 : texture du plan de travail seulement. Image 4 : forme de suspension, sans reprendre la marque… » Recadrer logos, textes, cartouches et personnes des références.
- **Règles** : référence sans rôle → la retirer ; référence montrant un produit de marque ou une pièce de designer identifiable → n'en garder que la matière ou la couleur ; photo d'un tiers → droits à vérifier ; photo d'un intérieur habité → retirer visages, photos de famille, documents.
- **Terminé quand** : tableau des références rempli (n°, rôle, ce qu'on en garde, ce qu'on exclut, droits).

### Étape 4 — Ordonner les passes
- **Objectif** : un seul changement par passe, de l'enveloppe vers le détail.
- **Ordre conseillé** : (1) revêtements muraux et sols ; (2) menuiseries intérieures et agencements fixes ; (3) mobilier principal ; (4) luminaires et lumière ; (5) décoration et textiles. Le mode A peut regrouper (1) et (2) sur la première image, puis repasser en une modification par passe.
- **Terminé quand** : le plan des passes est écrit.

### Étape 5 — Générer
- **Actions** : remplir le gabarit de `references/prompts.md`, variante de l'outil disponible ; recopier **en entier** la liste de conservation et les rôles des références à chaque passe ; terminer par « aucun texte, aucun logo, aucun produit de marque reconnaissable ».
- **Règles** : repartir de la dernière image **validée** ; pour une zone précise, utiliser Sélection/annotations (ChatGPT) ou une désignation sémantique « modifie uniquement… » (Nano Banana) ; pour des zones qui doivent rester identiques au pixel près (photo d'une pièce réelle), recomposer sur l'original.
- **Terminé quand** : une image candidate existe.

### Étape 6 — Contrôler chaque image
- **Actions** : appliquer `references/checklist.md` (section Contrôle de passe) : compter les ouvertures, vérifier leur position ; hauteur sous plafond vs repère ; profondeurs et largeurs de mobilier rapportées au repère et à la liste de mobilier ; circulations ; éléments techniques présents ; aucun logo, texte, marque ; matières conformes aux références ; lumière cohérente avec l'orientation des fenêtres.
- **Règles** : écart → corriger ce seul point au tour suivant ; **trois échecs** sur le même point → arrêter, proposer un rendu depuis la maquette, un photomontage ou une planche matériaux 2D.
- **Terminé quand** : l'image est validée ou le point est basculé.

### Étape 7 — Plausibilité du mobilier
- **Actions** : pour chaque meuble principal, comparer sa taille apparente au repère (une porte mesurée à 2,04 m donne l'échelle verticale) et à sa dimension déclarée ; vérifier qu'il ne bloque ni porte, ni fenêtre, ni radiateur ; que les passages que vous jugez nécessaires (à fixer avec le client) existent ; qu'aucun meuble ne flotte ni ne traverse un mur.
- **Terminé quand** : chaque meuble est « plausible » ou « à corriger » dans le tableau du livrable.

### Étape 8 — Mentions, information, archivage
- **Actions** : ajouter sous l'image la mention adaptée à la finalité (`references/cadre.md`, section Conformité) ; informer le client que l'image est générée par IA et ce qu'elle ne garantit pas (dimensions exactes, produits, rendu réel des matières) ; archiver prompts, références, versions.
- **Terminé quand** : mentions et registre sont complets.

### Étape 9 — Contrôle final
Renvoyer vers `controler-image-ia` (checklist `../controler-image-ia/references/controle.md`). Pour décliner l'image validée en variantes de matières ou de lumière : `variantes-materiaux-lumiere`.

## Questions bloquantes types

À poser en un seul message, seulement si le brief n'y répond pas :
1. L'image sert à quoi : rendez-vous client, concours, réseaux, interne, vente ou location ?
2. Quelles sont les dimensions de la pièce, la hauteur sous plafond et la position des ouvertures ?
3. Les images de la planche d'ambiance sont-elles à vous ou à des tiers, et que doit apporter chacune ?
4. Quel mobilier principal, avec quelles dimensions ?
5. Quels éléments techniques ou structurels doivent rester visibles (poteau, radiateur, poêle, gaine) ?

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Pas de dimensions ni de base | Image d'ambiance non spatiale seulement, étiquetée comme telle |
| Finalité vente / location | Avertissement consommation + mention ; refus si l'image doit passer pour une photo réelle |
| Référence sans rôle clair | Retirée |
| Référence montrant un produit de marque ou une pièce de designer | Garder seulement matière ou couleur, ou retirer |
| Photo d'intérieur habité | Données personnelles retirées, accord du client avant envoi |
| Ouverture ajoutée, déplacée ou supprimée | Correction ciblée au tour suivant |
| Meuble dont la dimension manque | Ne pas le générer ; « à relever » |
| Trois échecs sur le même point | Arrêt de l'IA pour ce point ; maquette et moteur de rendu, ou planche 2D |
| Vue qui doit être exacte (agencement sur mesure) | Pas d'IA : plans cotés et rendu depuis la maquette |

## Liste de conservation (à répéter à chaque passe)

« À conserver strictement : point de vue, cadrage, focale apparente ; dimensions de la pièce et hauteur sous plafond ; nombre, position et dimensions des fenêtres et des portes, sens d'ouverture ; murs, poteaux, poutres, radiateurs, gaines [liste] ; [sol / plafond s'ils sont conservés]. Ne pas agrandir la pièce, ne pas ajouter d'ouverture, ne rien retirer de la structure. »

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. Ouvertures : même nombre, même position, mêmes dimensions que la base.
2. Hauteur sous plafond et proportions de la pièce cohérentes avec le repère d'échelle.
3. Mobilier plausible (échelle, circulations, pas de meuble flottant ni traversant).
4. Aucun logo, texte, produit de marque ou pièce de designer reconnaissable.
5. Mention adaptée à la finalité présente ; prompts et versions archivés.

## Intégrité des données

- Séparer **observé** (base, mesure), **déclaré** (client), **hypothèse**, **recommandation**.
- Vérifier en ligne toute entité nommée ou règle déterminante (URL + date) ; sinon « à vérifier ».
- « À relever » plutôt qu'une dimension plausible. Aucune référence produit, prix ou fabricant inventés.
- Ne jamais inventer de source ; une note ne légitime pas une donnée inventée.
- Photos d'un logement habité : données personnelles (visages, documents, adresse) retirées avant envoi ; accord du client ; outils grand public seulement après vérification de leurs conditions.
- Préparer n'est pas publier ni envoyer.

## Limites

- Ne produit ni plan d'aménagement coté, ni carnet de détails, ni liste d'achats ou de prix.
- Ne valide ni l'accessibilité, ni la réglementation incendie, ni l'acoustique.
- Une vue générée n'est pas un rendu fidèle : pour une vue exacte, utiliser la maquette et un moteur de rendu.
- Esquisse extérieure → image : `rendu-esquisse`. Plan → vue : `plan-vers-vue-3d`. Variantes : `variantes-materiaux-lumiere`. Planche : `planche-presentation`. Critique de conception : `design-critic`.
- Contrôle final : `controler-image-ia`.

## Fichiers de référence

- `references/cadre.md` — faits outils, faiblesses connues, choix d'outil, conformité (mentions, consommation, AI Act, droits, données), sources.
- `references/prompts.md` — gabarit et variantes ChatGPT / Nano Banana, rôles de références, formulations par passe.
- `references/modele-livrable.md` — format exact du livrable.
- `references/exemple.md` — cas fictif complet.
- `references/checklist.md` — contrôle de passe et contrôle avant livraison.
