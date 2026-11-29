# Prompts — habiller une image

Ordre : intention → contexte et échelle → à conserver strictement → élément ajouté (un seul type par passe) → matériaux/essences → point de vue (inchangé) → lumière (inchangée) → contraintes de sortie.

## Bloc « à conserver strictement » (à chaque tour)

```
À CONSERVER STRICTEMENT, identique à l'image fournie :
- le bâtiment : volumes, [n] niveaux, [n] baies en façade [orientation], toiture [forme], matériaux et couleurs ([ex. enduit blanc cassé, menuiseries gris anthracite])
- le contexte existant : bâtiments voisins, voirie, arbres existants
- le cadrage, la ligne d'horizon, la lumière, la direction des ombres, le ciel
```

## Repère d'échelle (à insérer dans chaque passe)

```
Échelle : la porte d'entrée mesure [2,15 m — cote du plan]. Les adultes debout sont nettement plus petits que cette porte ; vue à hauteur d'œil : leurs têtes sont à peu près sur la ligne d'horizon.
```

## Variante Nano Banana (Gemini)

**Végétation (avec références)**
```
Image 1 : rendu à habiller. Images 2 à 4 : photos d'essences fournies par le paysagiste ([essence A], [essence B], [essence C]).
En partant de l'Image 1, ajoute uniquement de la végétation dans [zone : bande de pleine terre devant la façade sud] : [n] [essence A] de taille de plantation (environ [hauteur fournie]), un couvre-sol de [essence C]. Saison : [fin de printemps].
Les plantes s'intègrent dans la lumière existante, avec des ombres dans la même direction que celles du bâtiment.
[Bloc « à conserver strictement »]
Ne change rien d'autre. Aucun texte, aucun logo.
```

**Personnes**
```
En partant de l'image précédente, ajoute uniquement [3] personnes : [un adulte qui marche vers l'entrée, vu de dos ; deux adultes assis sur le banc, de trois-quarts]. Vêtements sobres de [saison], personnes ordinaires, non identifiables, sans visage net.
[Repère d'échelle]
[Bloc « à conserver strictement »]
Garde tout le reste exactement identique.
```

**Mobilier (références numérotées)**
```
Image 1 : image en cours. Image 2 : table de terrasse (référence de forme et de matière). Image 3 : chaises.
Place la table de l'Image 2 et quatre chaises de l'Image 3 sur la terrasse, à droite de la baie, sans masquer la baie. Mobilier sans logo ni marque visible.
[Repère d'échelle] [Bloc « à conserver strictement »]
```

## Variante ChatGPT (Images 2.6)

Utiliser l'outil de sélection pour délimiter la zone d'ajout, puis :
```
LIVRABLE : habillage d'un rendu d'architecture pour [finalité].
CHANGEMENT UNIQUE : dans la zone sélectionnée, ajoute [2 personnes en pied, entièrement visibles, de dos, marchant vers l'entrée].
ÉCHELLE : [Repère d'échelle].
À CONSERVER : [Bloc « à conserver strictement »]. Ne change rien hors de la zone sélectionnée.
SORTIE : même format que l'image d'entrée ; pas de texte, pas de logo, pas de plaque d'immatriculation, pas de filigrane.
```
La sélection peut déborder (aide OpenAI) : recontrôler toute l'image.

Pour garder les mêmes personnages sur une série, enregistrer la meilleure image comme référence réutilisable (fonction annoncée avec Images 2.6, openai.com, 04/11/2026).

## Corrections ciblées

```
La personne au premier plan à gauche est trop grande : sa tête dépasse nettement la ligne d'horizon et elle est presque aussi haute que la porte. Réduis uniquement cette personne pour que sa tête soit sur la ligne d'horizon. Ne change rien d'autre.
```
```
Le parking contient une voiture avec un logo de marque visible. Remplace uniquement ce logo par une calandre neutre. Ne change rien d'autre.
```

## Pièges connus
- Plusieurs catégories dans une même passe → dérive du bâtiment : une catégorie par passe.
- Saison changée en même temps que la végétation → façade recolorée (MeltFlex, 21/10/2026) : nommer la couleur de façade à conserver.
- Personnages identiques dupliqués : vérifier et corriger un par un.
