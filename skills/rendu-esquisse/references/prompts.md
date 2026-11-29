# Gabarits de prompts — rendu d'esquisse

Ordre fixe : **intention → contexte et échelle → liste de conservation → changement demandé → matériaux → caméra → lumière → contraintes de sortie**. Les crochets sont à remplacer ; supprimer les lignes sans objet. La liste de conservation est recopiée **en entier** à chaque passe.

## 1. Passe 1 — base → image rendue

### Variante ChatGPT (Images 2.6)
```
LIVRABLE : image d'intention architecturale [photoréaliste / esquisse rendue aquarelle], format [16:9 / 3:2], pour une présentation client.
BASE : l'image jointe est [une capture SketchUp en vue blanche / une esquisse au feutre] de [maison individuelle R+1 / extension de plain-pied / petit collectif R+3]. Elle fixe la géométrie : ne la réinterprète pas.
CONTEXTE ET ÉCHELLE : [terrain plat en périphérie de bourg / rue de centre-ville], bâtiment d'environ [nombre] niveaux ; vue à hauteur de piéton.
À CONSERVER STRICTEMENT :
- [n] niveaux : [RDC, R+1] ; aucun étage ajouté.
- Façade [sud] : RDC de gauche à droite [liste des baies] ; R+1 [liste] ; aucune ouverture ajoutée, supprimée ou déplacée.
- Toiture [type], faîtage [orientation], [débords] ; aucune lucarne ajoutée.
- Volumes, retraits et saillies tels que dessinés ; aucun balcon, terrasse ou vitrage ajouté.
- Cadrage, point de vue, horizon et ratio de l'image jointe.
CHANGEMENT DEMANDÉ : rendre la base en image [photoréaliste / aquarelle] en appliquant uniquement les matériaux ci-dessous et une lumière naturelle neutre.
MATÉRIAUX : façades [enduit à la chaux taloché fin, teinte sable clair] ; [soubassement …] ; toiture [tuiles terre cuite canal, rouge vieilli] ; menuiseries [aluminium gris anthracite, profils fins]. Matériaux intacts, neufs.
CAMÉRA : même point de vue que la base, hauteur d'œil, rendu équivalent à une focale de 24–28 mm, verticales droites.
LUMIÈRE : [lumière de jour diffuse, ciel légèrement voilé].
CONTRAINTES : si une partie n'est pas représentée sur la base, laisse-la neutre au lieu de l'inventer. Aucun texte, aucun logo, aucun filigrane, aucune signalétique. Propose [2] variantes qui respectent toutes la liste ci-dessus.
```

### Variante Nano Banana (Gemini)
```
Transforme ce [croquis au feutre / capture de maquette en vue blanche] d'une [maison individuelle à deux niveaux] en [photographie d'architecture réaliste / image aquarellée] destinée à présenter une intention à un client.
Garde exactement la géométrie du croquis : [deux] niveaux, [rez-de-chaussée avec, de gauche à droite, …], [étage avec exactement trois fenêtres alignées au-dessus de …], une toiture [à deux pans dont le faîtage est parallèle à la façade], les mêmes volumes, le même cadrage et le même format d'image.
Ajoute seulement les matériaux : façades en [enduit à la chaux taloché fin couleur sable clair], toiture en [tuiles canal en terre cuite rouge vieilli], menuiseries en [aluminium gris anthracite à profils fins], tous intacts et neufs.
La scène est vue à hauteur d'œil, comme avec un objectif grand-angle modéré, les verticales droites, sous une [lumière de jour douce et un ciel légèrement voilé].
Les parties que le croquis ne montre pas restent sobres et neutres. L'image ne comporte aucun texte, logo ni filigrane.
```
Avec des références : « Image 1 : croquis, référence de la géométrie. Image 2 : échantillon de bardage, référence de matière uniquement. Applique la matière de l'image 2 aux façades de l'image 1 sans changer la géométrie de l'image 1. »

## 2. Passes suivantes — un seul changement

### Variante ChatGPT
```
À partir de la dernière image, modifie uniquement [la lumière : fin d'après-midi d'automne, soleil bas venant de la gauche].
Ne change rien d'autre. À CONSERVER STRICTEMENT : [liste de conservation complète] ; matériaux et teintes validés : [liste].
Même cadrage, même ratio. Aucun texte, aucun logo, aucun filigrane.
```

### Variante Nano Banana
```
À partir de l'image fournie, modifie uniquement [la lumière pour une fin d'après-midi d'automne, soleil bas venant de la gauche].
Garde tout le reste exactement identique : [liste de conservation complète], les façades restent [couleur sable clair], en conservant le style et la composition d'origine.
```

Changements types, un par passe : lumière / heure ; saison (nommer la teinte de façade à garder) ; sol et abords ; végétation (essences adaptées au climat local, taille à la plantation) ; personnages (« deux personnes en pied devant l'entrée, à l'échelle de la porte ») ; style final (« même image traitée en aquarelle légère, traits de crayon visibles »).

## 3. Correction ciblée après contrôle

Reprendre les gabarits de `../controler-image-ia/references/cadre.md` (section « Consignes de correction »). Décrire l'état attendu en positif, avec le nombre exact (« exactement trois fenêtres »), et désigner la zone avec l'outil de sélection (ChatGPT) ou en texte (Nano Banana).

## 4. Sans outil de génération (Claude)

Livrer : la fiche de cadrage, les prompts des passes 1 et 2 dans les deux variantes, et la consigne « après chaque image, appliquez la grille `controler-image-ia` avant de passer à la suite ». Indiquer : « Je ne peux pas générer d'image ici ; collez ces prompts dans ChatGPT ou Gemini avec votre base jointe. »

## 5. À éviter dans un prompt
- « Imagine », « crée librement », « améliore le projet » : invitations à réinterpréter.
- Plusieurs changements dans la même passe.
- « À la manière de [architecte nommé] ».
- Des adjectifs d'ambiance seuls (« magnifique, inspirant ») à la place de matériaux, lumière et cadrage.
- Des négations longues seules : formuler aussi l'état voulu.
