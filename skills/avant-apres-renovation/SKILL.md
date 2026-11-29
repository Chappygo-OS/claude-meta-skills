---
name: avant-apres-renovation
description: "Produire un avant/après de rénovation à partir d'une photo réelle d'un bâtiment existant, avec ChatGPT (Images 2.6) ou Google Nano Banana (Gemini) : façade, isolation par l'extérieur, menuiseries, couleur, toiture. La photo d'origine reste l'« avant », l'« après » garde exactement la même prise de vue, une seule modification par passe, réintégration dans la photo d'origine quand les pixels ne doivent pas bouger, contrôle et mentions. Utiliser pour convaincre un client, illustrer une proposition de rénovation, préparer une DP de ravalement ou une publication. Ne fabrique jamais de photo PC7/PC8/DP7/DP8, ne vaut ni diagnostic ni descriptif technique."
---

# Avant/après de rénovation à partir d'une photo

Un avant/après n'est honnête que si les deux images ne diffèrent que par le projet : même cadrage, même ciel, mêmes voisins, mêmes défauts hors travaux. Le générateur d'images, lui, a tendance à « embellir » tout ce qu'il touche. Ce skill part de la vraie photo, liste ce qui change et tout ce qui ne change pas, avance une modification à la fois, réintègre le résultat dans la photo d'origine quand c'est nécessaire et contrôle chaque version.

## Ce que produit ce skill

- Une **fiche de cadrage** : finalité, photo de base et ses droits, relevé visuel de l'existant, liste des travaux à représenter, liste de conservation.
- Un **plan de passes** (une modification par passe) avec, pour chacune, un **prompt** en variante ChatGPT et en variante Nano Banana.
- Si l'outil génère : les images « après » successives, chacune **contrôlée** ; sinon : prompts et protocole.
- Le **protocole de réintégration** dans la photo d'origine quand des pixels doivent rester identiques.
- La **paire finale** avant/après, ses **mentions** et l'**entrée d'archive**. Format exact : `references/modele-livrable.md`.

## Usage

```
/avant-apres-renovation [photo du bâtiment] [travaux prévus] [finalité]
```

Exemples :
```
/avant-apres-renovation Photo du pavillon jointe : ITE enduit beige, menuiseries alu gris, on garde la toiture. Pour le client.
/avant-apres-renovation Façade de maison de ville, changement de teinte et de volets, pour la DP de ravalement
/avant-apres-renovation Je veux poster un avant/après d'un projet de rénovation sur LinkedIn, les travaux ne sont pas faits
```

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Photo réelle du bâtiment (jour, façade entière, nette) | Indispensable | Demander ; donner les consignes de prise de vue (`references/cadre.md`) |
| Origine et droits de la photo ; accord du propriétaire | Indispensable | Question bloquante ; pas de photo d'un photographe sans autorisation |
| Liste des travaux à représenter (façade, ITE, menuiseries, couleur, toiture, accessoires) | Indispensable | Demander le descriptif ou le devis ; sinon hypothèses marquées |
| Finalité (client, DP de ravalement, réseaux, interne) | Indispensable | Poser la question |
| Teintes et matériaux précis (référence de nuancier, matériau, finition) | Utile | Teinte décrite en mots, marquée « indicative » |
| Épaisseur d'isolant, profil de menuiserie, partition des vitrages | Utile | « À relever » ; représenter sans inventer de détail visible |
| Contraintes locales (secteur protégé, règlement de PLU, nuancier communal) | Utile pour une DP | Renvoi vers `declaration-prealable` ; « à vérifier » |
| Outil disponible | Utile | Détecter ; à défaut, livrer les deux variantes |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois. Questions types : 1) Qui a pris la photo et le propriétaire est-il d'accord ? 2) Quels travaux exactement, et lesquels ne sont pas prévus ? 3) À quoi servira l'image ? 4) Quelles teintes et quels matériaux ? 5) ChatGPT ou Gemini avec génération d'images ?

## Cadre

Résumé dans `references/cadre.md` :
- **Guides officiels** : nommer ce qui change et ce qui reste ; reprendre les invariants à chaque tour ; un changement par tour ; **réintégrer la zone validée dans l'original** quand des pixels doivent rester identiques (OpenAI, guide image-prompting) ; gabarit d'édition « modifie uniquement… garde tout le reste exactement identique » (Google, guide Gemini). Consultés le 29/11/2026.
- **Choix d'outil** (bench du 29/11/2026) : Nano Banana 2.1 (édition par zone, références multiples, taille et ratio de l'entrée conservés par défaut) ou ChatGPT Images 2.5/2.6 (« change only X », outil de sélection) ; les deux sont viables, sans test d'architecture comparant les dernières versions.
- **Règle d'équité** de l'avant/après : seule la liste des travaux change ; le reste est identique à la photo, y compris les défauts hors travaux.
- **Cadre légal** : pratiques commerciales trompeuses (L121-2 C. consom.), AI Act art. 50 (photo d'un lieu réel modifiée), R*431-10 C. urb. pour les pièces de DP/PC, image des biens (Cass. ass. plén., 07/05/2004).
- **Contrôle** : grille commune `../controler-image-ia/references/controle.md`.

## Instructions

### Étape 1 — Cadrer la finalité et les droits
- **Objectif** : savoir si l'on peut utiliser cette photo et à quoi servira l'image.
- **Règles** :
  - Photo destinée à servir de DP7/DP8 ou PC7/PC8 → **la photo d'origine non retouchée** est la pièce ; l'image « après » ne la remplace jamais.
  - DP6 (ravalement, modification d'aspect) → possible sous régime strict : réintégration obligatoire, fidélité à la notice et aux teintes déclarées, mention de méthode ; mise en page de la pièce avec `insertion-paysagere-permis`, contenu du dossier avec `declaration-prealable`.
  - Photo d'un tiers (photographe, annonce immobilière, Street View) → ne pas l'utiliser sans autorisation.
  - Visages, plaques, numéros de rue lisibles → flouter avant envoi dans l'outil (CNIL, 18/07/2024).
- **Terminé quand** : finalité, origine de la photo, accord du propriétaire et régime (normal ou DP6) sont écrits.

### Étape 2 — Relever l'existant sur la photo
- **Objectif** : disposer d'un état initial comptable.
- **Actions** : relever niveaux, baies par façade et niveau (de gauche à droite, avec leur taille relative : « petite fenêtre de salle d'eau »), toiture, éléments en façade (volets, garde-corps, descentes d'eau, câbles, coffrets), voisins et contexte visibles.
- **Terminé quand** : le relevé est écrit et confirmé par l'utilisateur.

### Étape 3 — Écrire la liste des travaux et la liste de conservation
- **Objectif** : séparer nettement ce qui change de tout le reste.
- **Actions** : une ligne par travail, avec matériau, finition, teinte et ce qui reste inconnu. Liste de conservation = relevé de l'étape 2 moins les travaux + contexte + caméra + ciel + lumière + saison.
- **Règles** :
  - Ce qui n'est pas dans les travaux reste tel quel, même disgracieux (câbles, voisin, fissure hors lot) : sinon l'« après » promet plus que le projet (L121-2 C. consom.).
  - ITE : les baies ne changent ni de nombre ni de position ; si l'épaisseur est connue, représenter des tableaux plus profonds ; sinon, ne pas inventer de détail et noter « à relever ».
  - Menuiseries : même nombre, même position, même taille de baie, sauf si le projet modifie une baie (alors une élévation du projet est demandée).
  - Teinte : décrite en mots + référence de nuancier ; mention « teinte indicative à l'écran ».
- **Terminé quand** : chaque travail a sa ligne et la liste de conservation est comptable.

### Étape 4 — Planifier les passes
- **Objectif** : une modification par passe, de la plus structurante à la plus fine.
- **Ordre type** : 1) surfaces de façade (ITE, enduit, bardage, teinte) ; 2) menuiseries ; 3) toiture ; 4) accessoires (volets, garde-corps, descentes, éclairage). Sauter les passes sans objet.
- **Règles** : chaque passe repart de la dernière image validée ; les travaux déjà validés entrent dans la liste de conservation des passes suivantes.
- **Terminé quand** : le plan de passes est écrit.

### Étape 5 — Rédiger les prompts
- **Objectif** : prompts complets, prêts à coller.
- **Actions** : remplir les gabarits de `references/prompts.md` (variante ChatGPT et variante Nano Banana) : intention → contexte → liste de conservation → changement unique → matériaux → caméra identique → lumière identique → contraintes de sortie.
- **Règles** : « même cadrage, même ciel, même lumière, même saison, mêmes voisins » à chaque passe ; zone désignée précisément ; « aucun texte, aucun logo, aucun filigrane ».
- **Terminé quand** : chaque passe a ses deux prompts.

### Étape 6 — Générer, contrôler, corriger
- **Objectif** : chaque version est fidèle avant la suivante.
- **Actions** : après chaque image, appliquer `../controler-image-ia/references/controle.md` (blocs B et D), en particulier F2, F4, F8, F9 et le test de superposition (A5).
- **Règles** :
  - Écart bloquant → corriger uniquement ce point à la passe suivante.
  - 3 échecs sur le même point → arrêter l'IA pour ce point ; photomontage manuel.
  - Taille ou ratio de l'image différents de la photo (observé avec ChatGPT dans un test ; Nano Banana conserve par défaut la taille de l'entrée, voir `references/cadre.md`) → réaligner avant réintégration ; si l'alignement est impossible, regénérer.
- **Terminé quand** : la dernière image passe le contrôle ou l'abandon est motivé.

### Étape 7 — Réintégrer dans la photo d'origine
- **Objectif** : garantir que rien d'autre que le projet n'a bougé.
- **Quand** : obligatoire pour DP6, publication et tout usage où le contexte compte ; recommandé pour un client.
- **Actions** : suivre `references/cadre.md` (« Réintégration ») : photo d'origine en calque du bas, image validée au-dessus, alignement, masque qui ne révèle que la zone des travaux, contrôle par bascule.
- **Terminé quand** : hors zone des travaux, l'« après » est pixel pour pixel la photo d'origine.

### Étape 8 — Assembler la paire, mentions, archive
- **Objectif** : un avant/après honnête et traçable.
- **Actions** : avant = photo d'origine (seulement recadrée ou corrigée en exposition, identiquement des deux côtés) ; après = image réintégrée ; même taille, même cadrage, étiquettes « Existant » / « Projet ». Appliquer le bloc C de la grille commune ; rédiger les mentions ; remplir l'archive.
- **Règles** : ne jamais étiqueter « après travaux » ni « réalisation » un projet non réalisé ; publication d'un après photoréaliste → « Photo retouchée par IA — projet de rénovation, non réalisé » (lecture prudente de l'AI Act art. 50, à confirmer) ; maison d'un client publiée → accord écrit du client, adresse non identifiable.
- **Terminé quand** : la paire, les mentions et l'archive figurent dans le livrable.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Besoin d'une photo DP7/DP8/PC7/PC8 | Photo réelle non retouchée ; pas d'IA |
| DP6 de ravalement | Possible : réintégration obligatoire, fidélité à la notice, mention de méthode |
| Projet qui ajoute un volume, une surélévation ou une extension | Hors de ce skill ; pour un permis, l'IA est peu fiable sur les nouveaux volumes (construires.fr, 31/10/2026) → rendu depuis maquette ou photomontage |
| Photo d'un tiers sans autorisation | Ne pas utiliser |
| Élément disgracieux hors travaux | Il reste dans l'après |
| Ciel ou lumière plus flatteurs dans l'après | Refusé : même ciel, même lumière |
| Écart bloquant | Correction ciblée d'un seul point |
| 3 échecs sur le même point | Photomontage manuel |
| Image de sortie de taille différente | Réaligner ; sinon regénérer |

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. La photo d'origine est intacte et sert d'« avant » ; ses droits et l'accord du propriétaire sont établis.
2. Seuls les travaux listés diffèrent entre avant et après ; le contexte, le ciel et la lumière sont identiques (test de superposition fait).
3. Une seule modification par passe ; chaque passe contrôlée avec la grille commune.
4. Aucune image IA ne sert de photo PC7/PC8/DP7/DP8 ; pour DP6, réintégration et mention de méthode faites.
5. Mentions présentes ; jamais « réalisation » ni « après travaux » pour un projet non réalisé.

## Intégrité des données

- Séparer **observé** (sur la photo), **déclaré** (travaux, teintes), **hypothèse** et **recommandation**.
- Ne citer une capacité d'outil qu'avec sa source (`references/cadre.md`) ; sinon « à vérifier ».
- « À relever » plutôt qu'une épaisseur, une teinte ou une dimension plausible.
- Pas d'adresse, de nom ni de visage du client ou des voisins dans les images ou le livrable diffusé.
- Préparer n'est pas publier, envoyer ni déposer.

## Limites

- Ne vaut ni diagnostic, ni descriptif, ni choix technique (isolant, épaisseur, compatibilité avec le support) : à faire par l'architecte ou le bureau d'études.
- Dossier de DP ou de PC : `declaration-prealable`, `permis-construire` ; pièce d'insertion : `insertion-paysagere-permis`.
- Variantes de teintes sur la même façade : `variantes-materiaux-lumiere`. Publication : `images-reseaux-sociaux`.
- Contrôle final et verdict : `controler-image-ia`.
- La couleur affichée n'est pas un échantillon : valider les teintes sur matériau réel.
