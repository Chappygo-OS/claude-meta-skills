---
name: planche-presentation
description: "Préparer une planche de concours ou de présentation client avec ChatGPT Images 2.6 ou Google Nano Banana : image principale (hero), mise en page, titres et textes courts, série cohérente d'images. Utiliser avant un rendu de concours, une présentation d'esquisse ou d'APS, un jury ou un comité. Produit le chemin de fer de la planche, les prompts (deux variantes), le contrôle de chaque libellé, la vérification du règlement (IA, anonymat) et les mentions. Ne remplace pas le logiciel de mise en page pour le fichier final, n'imite pas un architecte vivant nommé, ne place ni logo ni nom en concours anonyme."
---

# Planche de présentation

Une planche se lit en quelques secondes : une image forte, un titre, trois idées, des pièces graphiques lisibles. Les générateurs d'images savent produire une image principale convaincante et même une maquette de planche avec du texte. Ils écorchent aussi des mots, ajoutent des légendes non demandées, glissent un logo venu d'une référence, ou imitent la « patte » d'une agence célèbre. En concours, une seule erreur peut coûter cher : un nom visible rompt l'anonymat, une image IA peut être interdite par le règlement. Ce skill sépare ce que l'IA fait bien (hero, ambiance, maquette de mise en page) de ce qui doit rester exact (textes, pièces techniques, fichier final).

## Usage

```
/planche-presentation [type : concours / client] [format de rendu] [images et textes disponibles] [règlement si concours]
```

Exemples :
```
/planche-presentation Concours restreint pour un groupe scolaire, 2 planches A1 portrait, règlement joint, j'ai 3 rendus et la notice
/planche-presentation Présentation APS à un client particulier, une planche A3 paysage avec l'image d'ambiance et le parti
/planche-presentation Je travaille dans Claude : prépare le chemin de fer et les prompts ChatGPT
```

## Ce que produit ce skill

- Une **fiche règlement** (concours) : format, nombre de planches, anonymat, règles sur l'IA, pièces imposées, date.
- Un **chemin de fer** de la planche : zones, hiérarchie, textes exacts validés, images prévues.
- Des **prompts prêts à coller** (Nano Banana et ChatGPT) pour l'image principale et, si utile, une maquette de mise en page.
- Un **contrôle des libellés** mot à mot et un **contrôle d'anonymat**.
- Les **mentions** et la note d'archivage.
- Longueur : 2 à 4 pages. Gabarit : `references/modele-livrable.md`.

## Détecter l'outil disponible

| Environnement | Comportement |
|---|---|
| ChatGPT avec l'outil image | Recommandé pour la maquette de planche avec texte ; générer, contrôler, itérer |
| Gemini avec Nano Banana | Recommandé pour une série d'images cohérentes et l'atmosphère ; Nano Banana Pro pour un texte dense |
| Claude ou outil sans génération | Le dire ; livrer chemin de fer, textes, prompts et contrôles |

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Type : concours ou client | Indispensable | Demander |
| Règlement du concours (ou consignes du client) | Indispensable en concours | Demander le document ; sans lui, ne rien générer pour le rendu |
| Format et nombre de planches | Indispensable | Lire le règlement ; sinon demander |
| Images validées (rendus, vues, photos du site) avec leurs droits | Indispensable | Lister ce qui manque ; renvoyer vers les skills de production |
| Textes : titre, sous-titre, 3 idées clés, légendes | Indispensable | Proposer un brouillon à faire valider ; jamais d'invention sur le projet |
| Pièces graphiques (plans, coupes, schémas) | Utile | Elles viennent du logiciel de dessin, pas de l'IA |
| Identité graphique (polices, couleurs) — client seulement | Utile | Sobre et neutre par défaut |

Poser au maximum 3 à 5 questions bloquantes, en une fois.

## Cadre

Détail et sources : `references/cadre.md`.
1. **Hiérarchie de lecture** d'une planche : une image dominante, un titre, peu de texte, pièces graphiques exactes.
2. **Répartition des rôles** : l'IA produit l'image principale et, au besoin, une maquette de composition ; le logiciel de mise en page (InDesign, Affinity, Illustrator, PowerPoint…) produit le fichier final, avec les textes saisis à la main et les pièces graphiques issues du dessin.
3. **Choix d'outil** (benchmark du 29/11/2026) : ChatGPT est jugé plus fort sur la mise en page et le texte (desktoparchitect.com, 13/06/2026 ; comparatif Decrypt, 12/09/2026) ; Nano Banana 2.1 pour une série cohérente et l'atmosphère, Nano Banana Pro pour un texte dense. Dans tous les cas, « le texte peut rester imprécis » (OpenAI) : chaque libellé est vérifié.

Prompts complets : `references/prompts.md`.

## Instructions pour Claude

### Étape 1 — Lire le règlement (concours) ou les consignes (client)
- **Actions** : relever format, orientation, nombre de planches, pièces imposées, règles d'anonymat, règles sur l'IA et les images, mode de remise, date. Remplir la fiche règlement.
- **Règles** :
  - Le règlement interdit ou restreint les images générées ou retouchées par IA → ne pas générer ; proposer d'autres moyens (rendu classique, dessin).
  - Le règlement est muet sur l'IA → le signaler ; recommander de poser la question à l'organisateur pendant la période de questions, et à défaut d'indiquer la méthode dans la notice si cela ne rompt pas l'anonymat.
  - Pas de règlement fourni → aucune génération pour le rendu final.
- **Terminé quand** : la fiche règlement est remplie, chaque point avec sa référence (article, page).

### Étape 2 — Bâtir le chemin de fer
- **Actions** : découper la planche en zones (hero, titre, idées clés, pièces graphiques, légendes). Rédiger les textes exacts avec l'utilisateur ; les faire valider avant toute génération.
- **Règles** : une image dominante par planche ; textes courts ; pièces techniques jamais générées par IA.
- **Terminé quand** : chemin de fer et textes validés.

### Étape 3 — Produire l'image principale
- **Actions** : partir d'un rendu validé (ou des skills `rendu-esquisse`, `plan-vers-vue-3d`, `habiller-image`). Prompt hero : intention, conservation stricte du projet, lumière, cadrage, ratio de la zone hero, « aucun texte, aucun logo ».
- **Règles** : jamais « dans le style de [architecte nommé] » ni « comme [bâtiment connu] » : décrire les qualités voulues (matières, lumière, rapport au sol). Résolution : calculer la taille nécessaire (`references/cadre.md`, §4) ; si l'outil ne l'atteint pas, réduire la zone hero ou prévoir un agrandissement contrôlé.
- **Terminé quand** : l'image passe le contrôle de l'étape 5.

### Étape 4 — Maquette de planche (optionnelle)
- **Objectif** : tester une composition rapidement, pas produire le fichier final.
- **Actions** : prompt de maquette avec chaque texte entre guillemets, nombre d'occurrences, position, typographie ; « aucun autre texte ». Ou : générer la planche sans texte et poser les textes dans le logiciel de mise en page.
- **Terminé quand** : la composition retenue est reportée dans le logiciel de mise en page.

### Étape 5 — Contrôler
- **Image** : niveaux, baies, toiture, matériaux conformes au projet ; aucun texte, logo, filigrane ou signature parasite. Contrôle détaillé : skill `controler-image-ia` (`../controler-image-ia/references/controle.md`).
- **Libellés** : relire chaque mot contre le texte validé (orthographe, accents, chiffres, unités, échelles graphiques) ; tout texte non demandé est supprimé.
- **Anonymat** (concours) : aucun nom, logo, signature, cartouche, adresse d'agence, image déjà publiée sous le nom de l'agence ; métadonnées du fichier final (auteur du PDF) vidées.
- **Règles** : un écart → corriger ce seul point ; trois échecs sur un texte → saisir ce texte dans le logiciel de mise en page.
- **Terminé quand** : journal de contrôle rempli sans écart bloquant.

### Étape 6 — Mentions, archivage, remise
- **Actions** : mentions selon le règlement et la finalité ; archiver prompts et versions ; rappeler que la remise reste à faire par l'utilisateur.
- **Terminé quand** : le livrable suit `references/modele-livrable.md` et passe `references/checklist.md`.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Règlement interdit l'IA | Aucune image IA dans le rendu |
| Règlement muet sur l'IA | Question à l'organisateur ; décision écrite de l'utilisateur |
| Texte faux après 3 essais | Texte saisi dans le logiciel de mise en page |
| Légende ou mot non demandé dans l'image | Supprimer |
| Prompt « à la manière de » un architecte vivant | Refuser ; décrire les qualités voulues |
| Logo, nom, signature visibles en concours anonyme | Bloquant |
| Pièce technique (plan, coupe) demandée à l'IA | Refuser ; elle vient du logiciel de dessin |
| Résolution insuffisante pour le format | Réduire la zone ou agrandissement contrôlé et vérifié |

## Quand ne pas utiliser l'IA

- Plans, coupes, élévations, schémas cotés, tableaux de surfaces : logiciel de dessin.
- Fichier final de rendu : logiciel de mise en page.
- Concours dont le règlement exclut les images IA.

## Conformité

- **Règlement du concours** d'abord. En concours public de maîtrise d'œuvre, le jury examine les plans et projets de manière anonyme (Code de la commande publique, art. R2162-18 ; texte lu sur code-commande-publique.com le 29/11/2026, **à vérifier sur Légifrance**). Aucun règlement français interdisant ou autorisant explicitement l'IA n'a été trouvé (benchmark marché, 29/11/2026) ; un concours canadien exclut les images retouchées par IA générative (CAPA, 10/12/2025).
- **Pastiche** : la contrefaçon d'une œuvre architecturale est interdite (Code de déontologie, art. 24) ; le CSPLA (rapport du 09/07/2026) juge risqués les prompts « à la manière de » qui reprennent des éléments expressifs identifiables.
- **Transparence** : informer le client de l'usage de l'IA (rapport CNOA, mai 2026) ; « image d'intention, non contractuelle » ; mention IA pour une image réaliste diffusée (AI Act art. 50, interprétation prudente), selon ce que permet le règlement.
- **Droits** : photos de site et références utilisées avec autorisation ; pas de plans confidentiels dans un outil grand public sans vérifier ses conditions.
- **Archivage** des prompts et versions (preuve de l'apport personnel, rapport CSPLA).

## Livrable

`references/modele-livrable.md`. Exemple fictif : `references/exemple.md`.

## Vérification avant livraison

`references/checklist.md` puis `controler-image-ia`. Contrôles bloquants :
1. Règlement lu ; règles IA et anonymat respectées (références citées).
2. Chaque libellé identique au texte validé.
3. Aucun nom, logo, signature ni métadonnée d'auteur en concours anonyme.
4. Aucun pastiche d'architecte vivant nommé ; aucune pièce technique générée.
5. Projet conforme (niveaux, baies, toiture, matériaux).

## Intégrité des données

- Séparer **observé**, **déclaré**, **hypothèse**, **recommandation**.
- Aucun chiffre de projet (surface, coût, performance) inventé pour remplir une planche : « à relever ».
- Toute règle citée du règlement porte sa référence (article, page).
- Ne citer un fait sur un modèle qu'avec sa source (`references/cadre.md`).
- Préparer n'est pas remettre ni publier.

## Limites et liens

- Ne rédige pas la notice architecturale complète ni le mémoire technique.
- Images sources : `rendu-esquisse`, `plan-vers-vue-3d`, `habiller-image`, `variantes-materiaux-lumiere`, `interieur-ambiance`.
- Critique du projet avant jury : `design-critic`. Diffusion après le concours : `images-reseaux-sociaux`.
- Présentation HTML animée : `frontend-slides`. Contrôle final : `controler-image-ia`.
