# Prompts — intérieur d'ambiance

Prompts en français acceptés (Google cite fr-FR parmi les langues les mieux prises en charge). Une modification par passe ; la liste de conservation et les rôles des références sont **recopiés en entier** à chaque passe.

## 1. Gabarit commun (ordre fixe)

```
[INTENTION] Vue d'intérieur photoréaliste d'intention pour [présentation client / concours / réseaux],
[séjour / cuisine / chambre] d'une [maison / appartement].

[CONTEXTE ET ÉCHELLE] Pièce de [L × l] m, hauteur sous plafond [h] m ; repère : porte de [x,xx] m mesurée.
Orientation des fenêtres : [sud-ouest…].

[RÉFÉRENCES] Image 1 : base, pièce à conserver. Image 2 : [rôle unique]. Image 3 : [rôle unique]. …

[À CONSERVER STRICTEMENT] Point de vue, cadrage, focale apparente ; dimensions et hauteur sous plafond ;
nombre, position et dimensions des fenêtres et portes ; murs, poteaux, poutres, radiateurs [liste].
Ne pas agrandir la pièce, ne pas ajouter d'ouverture.

[CHANGEMENT DE LA PASSE] [Un seul changement, nommé précisément.]

[MATÉRIAUX] [Ex. parquet chêne massif huilé naturel, lames larges posées droit ; enduit à la chaux blanc cassé
finition lissée ; plan de travail terrazzo fond clair à petits éclats gris.]

[CAMÉRA] Hauteur d'œil [1,50 m environ], verticales droites, [grand angle modéré].

[LUMIÈRE] [Lumière naturelle de fin d'après-midi entrant par les fenêtres, ombres douces cohérentes.]

[SORTIE] Même ratio que l'image 1 ; photoréaliste, sans retouche glamour ; aucun texte, aucun logo,
aucun produit de marque ni meuble de designer reconnaissable ; ne rien changer d'autre.
```

## 2. Variante ChatGPT (Images 2.6)

- Importer la base en premier, puis les références, et écrire la ligne de rôles. Les références d'un projet récurrent peuvent être enregistrées comme images de référence réutilisables (Images 2.6).
- Pour une zone (façades de cuisine, sol), utiliser **Sélection** ou annoter ; contrôler le débordement.
- OpenAI conseille, pour le photoréalisme, de dire « photoréaliste » ou « vraie photographie », puis matières, lumière, cadrage et texture ; les termes d'objectif sont des indications d'aspect, pas une simulation ; ajouter une ligne anti-retouche (« sans retouche lourde »).

Exemple (mode B, passe 2) :
```
Image 1 : photo de la cuisine existante, base à conserver. Image 2 : échantillon de chêne clair, utiliser
seulement la teinte et le fil du bois.
Modifier uniquement les façades des meubles bas et hauts : stratifié blanc → placage chêne clair (Image 2),
poignées remplacées par des gorges. Mêmes dimensions et même nombre de caissons, même plan de travail,
même crédence, même fenêtre au-dessus de l'évier, même radiateur à gauche. Même cadrage et même lumière.
Aucun texte, aucun logo, aucun électroménager de marque reconnaissable. Ne rien changer d'autre.
```

## 3. Variante Nano Banana (2.1, Gemini)

- Décrire la scène en phrases, pas en mots-clés ; être précis sur matières et textures ; préférer les formulations positives (« les deux fenêtres restent à leur place ») tout en gardant la ligne « aucun texte ni logo ».
- Multi-références : « Prends [élément de l'image 2] et place-le dans [image 1] ; les caractéristiques de l'image 1 restent complètement inchangées. » Décrire aussi en mots les détails critiques.
- Rôles possibles en 2.1 : jusqu'à 10 « objets » (mobilier, échantillons) — un objet par image.
- Désigner par repère visible plutôt que par gauche/droite (confusions signalées pour NB 2.1).

Exemple (mode A, passe 3 mobilier) :
```
En utilisant l'image 1 (séjour, base à conserver), place un canapé trois places en lin écru de la forme de
l'image 3 contre le mur plein face aux fenêtres, et une table basse ronde en chêne devant. Le canapé mesure
environ 2,20 m de long : il est nettement plus long que la porte d'entrée n'est large. La pièce, la hauteur
sous plafond, les deux fenêtres, la porte, le poêle et le parquet restent exactement identiques ; même lumière,
même cadrage. Aucun texte ni logo, aucune marque visible.
```

## 4. Rôles de référence types

| Rôle | Formulation | À exclure de la référence |
|---|---|---|
| Palette | « utiliser seulement les couleurs » | Objets, composition |
| Texture / matière | « utiliser seulement la matière et le grain » | Forme de l'objet, marque |
| Forme d'objet | « reprendre seulement la silhouette générale, sans marque ni détail identifiable » | Logos, design reconnaissable |
| Lumière | « reprendre seulement l'ambiance lumineuse » | Architecture de la photo |
| Style global | « s'inspirer de l'atmosphère, sans reprendre l'aménagement » | Copie de l'intérieur d'un tiers |

## 5. Formulations de correction (un point à la fois)

- Ouverture ajoutée : « La pièce comporte une fenêtre de trop sur le mur de gauche. Restituer exactement les deux fenêtres de l'image 1. Ne rien changer d'autre. »
- Plafond rehaussé : « Le plafond paraît plus haut que sur l'image 1 : restituer la hauteur d'origine (la porte de 2,04 m occupe environ [fraction] de la hauteur du mur). Ne rien changer d'autre. »
- Meuble surdimensionné : « La table est trop grande : elle doit mesurer environ 1,60 m, soit à peu près deux largeurs de porte. Ne rien changer d'autre. »
- Marque apparue : « Retirer le logo visible sur la hotte ; surface lisse sans inscription. Ne rien changer d'autre. »

## 6. Recomposition (mode B)

Pour une pièce réelle dont certaines zones doivent rester identiques (fenêtres, radiateurs, sol conservé) : superposer l'image validée à la photo d'origine dans un logiciel à calques, masquer tout ce qui n'est pas autorisé à changer, comparer en alternance (principe recommandé par OpenAI pour les pixels qui doivent rester identiques).

## 7. Registre (une ligne par passe)

| N° | Date | Outil et modèle | Base | Références et rôles | Prompt intégral | Sortie | Contrôle | Décision |
|---|---|---|---|---|---|---|---|---|
