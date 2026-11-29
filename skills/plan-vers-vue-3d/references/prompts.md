# Prompts — plan vers vue 3D

Gabarit commun, dans cet ordre : intention → contexte et échelle → liste de conservation → changement demandé → matériaux → caméra/point de vue → lumière → contraintes de sortie. Remplacer les [crochets]. Un seul changement par passe ; recopier la liste de conservation **à chaque tour**.

## Bloc « à conserver strictement » (à recopier à chaque tour)

```
À CONSERVER STRICTEMENT, identique au plan (Image 1) :
- emprise : [forme décrite en mots, ex. « plan en L, aile courte au nord-est »]
- [N] pièces : [liste avec position relative, ex. « séjour au sud, cuisine à l'est du séjour, 2 chambres au nord »]
- cloisons : exactement celles du plan, aucune ajoutée, aucune supprimée
- ouvertures : façade sud [n], façade est [n], façade nord [n], façade ouest [n]
- escalier : [position] ; niveaux : [n]
- ratio de l'image d'entrée
```

## Variante Nano Banana (Gemini)

**Passe 1 — volume brut**
```
Image 1 : plan du rez-de-chaussée (référence géométrique, à respecter exactement).
Crée une axonométrie d'intention, style maquette blanche, à partir de ce plan.
Contexte : maison individuelle de plain-pied, hauteur sous plafond d'environ [2,50 m — hypothèse], murs extérieurs épais, cloisons fines.
[Bloc « à conserver strictement »]
Vue : axonométrie à 45° depuis le sud-est, toit retiré pour montrer les pièces, murs coupés à mi-hauteur.
Lumière : lumière diffuse de fin de matinée, ombres douces.
Sortie : fond blanc uni, aucun texte, aucune cote, aucun logo, aucun filigrane, aucun mobilier pour l'instant.
```

**Passe 2 — un seul changement (exemple : sols)**
```
En partant de l'image précédente, change uniquement les sols : parquet chêne clair dans le séjour et les chambres, carrelage gris clair dans la cuisine et la salle d'eau.
[Bloc « à conserver strictement »]
Garde tout le reste exactement identique : murs, cloisons, ouvertures, point de vue, lumière, fond.
```

**Vue aérienne depuis un plan masse**
```
Image 1 : plan masse (référence géométrique). Image 2 : élévation sud (hauteurs et toiture).
Crée une vue aérienne d'intention à 30° de la parcelle. Le bâtiment reprend exactement l'emprise de l'Image 1 et la silhouette de l'Image 2.
[Bloc « à conserver strictement »] + toiture : [forme, pente si connue]
Contexte : terrain plat engazonné, limites de parcelle en trait fin ; aucun bâtiment voisin, aucune route inventée.
Sortie : ratio 16:9, aucun texte, aucun logo.
```

Correction ciblée (Nano Banana) :
```
Dans l'image précédente, une cloison a été ajoutée entre [pièce A] et [pièce B]. Supprime uniquement cette cloison pour retrouver une seule pièce ouverte, comme sur l'Image 1. Ne change rien d'autre.
[Bloc « à conserver strictement »]
```

## Variante ChatGPT (Images 2.6)

ChatGPT a davantage tendance à réinterpréter un plan (test archigenai, 06/05/2026, sur GPT Image 2). Être plus explicite et découper.

**Passe 1**
```
LIVRABLE : axonométrie d'intention, style maquette blanche, pour un rendez-vous client. Pas un document technique.
IMAGE 1 : plan du rez-de-chaussée. Rôle : référence géométrique stricte.
SCÈNE : [contexte et échelle].
CONTRAINTES (à respecter avant toute recherche esthétique) :
[Bloc « à conserver strictement »]
- ne pas régulariser l'emprise, ne pas ajouter de pièce ni de cloison, ne pas changer le nombre d'ouvertures
VUE : axonométrie 45° depuis le sud-est, toit retiré, murs coupés à mi-hauteur.
LUMIÈRE : diffuse, ombres douces.
SORTIE : fond blanc, format [ratio du plan, ex. 3:2], aucun texte, aucune cote, aucun logo, aucun filigrane.
```

**Correction ciblée** : dans ChatGPT, utiliser l'outil de sélection sur la zone fautive, puis :
```
Change uniquement la zone sélectionnée : [description de la correction]. Ne change rien d'autre : murs, ouvertures, point de vue, lumière.
```
La sélection « n'est pas toujours précise » (aide OpenAI, consultée le 29/11/2026) : recontrôler toute l'image ensuite.

## Pièges connus

- Plan avec cartouche ou logo → texte parasite recopié dans l'image (MeltFlex, 21/10/2026) : rogner avant.
- Plan large compressé en carré (archigenai, 06/05/2026) : préciser le ratio.
- Plusieurs niveaux en une seule passe → niveaux mélangés : une vue par niveau.
