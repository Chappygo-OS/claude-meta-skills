# Cadre — rendu d'esquisse par IA

État des sources au 29/11/2026. Relever le nom du modèle tel que l'outil l'affiche.

## 1. Ce que font les modèles visés (faits sourcés)

| Point | ChatGPT Images 2.6 | Nano Banana 2.1 (Gemini) | Source |
|---|---|---|---|
| Sortie | 04/11/2026 ; dans tous les abonnements ChatGPT | 06/10/2026 ; modèle principal de l'application Gemini | openai.com/index/introducing-images-2-6 ; androidauthority.com (06/10/2026) |
| Partir d'une image | Oui ; images de référence enregistrées réutilisables (2.6) | Oui ; gabarit officiel « croquis → photo » | testingcatalog.com (05/11/2026) ; aistudio.google.com, docs |
| Ratio de sortie | Peut s'écarter de l'entrée ; un test a vu un format large comprimé vers le carré | Reprend par défaut la taille et le ratio de l'image d'entrée | archigenai.com (06/05/2026) ; aistudio docs |
| Images de référence | Plusieurs (exemple à 4 dans la doc) ; maximum non publié (*à vérifier*) | Jusqu'à 14 au total | developers.openai.com ; aistudio docs |
| Édition locale | Outil de sélection dans l'éditeur (pas toujours précis) ; commentaires sur l'image et @Sketch (2.5) ; markup annoncé avec 2.6 (API ; interface *à vérifier*) | Désignation de la zone en texte (« change only… ») ; édition par masque améliorée en 2.1 selon Google | help.openai.com/en/articles/11084440 ; techrepublic.com (09/09/2026 ; 10/2026) |
| Faiblesses notées | Réinterprétation de la géométrie dans un test plan → rendu (version GPT Image 2) | Dérive légère de la forme au premier passage esquisse → rendu (version Pro) ; confusion gauche/droite citée | archigenai.com (06/05/2026) ; desktoparchitect.com (13/06/2026) ; archivinci.com (30/10/2026) |
| Langue | — | Français parmi les langues les mieux prises en charge | aistudio docs |
| Marquage | C2PA + SynthID, pas de filigrane visible | SynthID + C2PA ; filigrane visible désactivable depuis 08/2026 sauf obligation légale | help.openai.com/en/articles/8912793 ; techrepublic.com (08/2026) |

**Choix par défaut** (synthèse du bench, confiance moyenne) : Nano Banana 2.1 d'abord pour l'esquisse → rendu ; ChatGPT si les perspectives fuyantes posent problème ou si l'utilisateur n'a que ChatGPT. Demander 2 à 3 variantes au premier passage. Les tests cités portent sur des versions antérieures (NB2, NB Pro, GPT Image 2).

Quotas gratuits : ni OpenAI ni Google ne publient de nombre d'images par jour ; ils peuvent changer sans préavis (*à vérifier* au moment de l'usage).

## 2. Principes de prompt (guides officiels, résumés)

**OpenAI** (guide image-prompting GPT Image 2.5/2.6, consulté le 29/11/2026)
- Commencer par le livrable : à quoi sert l'image, quel format.
- Séparer en blocs : scène / sujet / détails / contraintes ; prose, liste ou JSON conviennent.
- Photoréalisme : le demander explicitement, puis décrire matériaux, lumière, couleur, cadrage, texture. Les termes d'objectif et de focale sont des indices d'apparence, pas une simulation optique.
- Personnes : préciser cadrage et échelle relative.
- Retouche : « change uniquement X… ne change rien d'autre », invariants listés et repris à chaque tour.
- Un changement par tour ; augmenter la qualité ne garantit pas un meilleur résultat.

**Google** (guide de génération d'images Gemini, consulté le 29/11/2026)
- Décrire la scène en phrases plutôt qu'en mots-clés.
- Être très précis sur les matériaux et textures ; donner le contexte et l'intention.
- Décrire l'état voulu en positif plutôt que par négations.
- Utiliser le vocabulaire de prise de vue (grand-angle, contre-plongée).
- Gabarit croquis → photo (paraphrase) : « Transforme ce croquis [technique] de [sujet] en photo [style]. Garde [éléments] du croquis, ajoute [matériaux, détails]. »

**Pratiques convergentes des bibliothèques de prompts** (bench 2, à titre d'idées) : liste de ce qui reste + changement nommé précisément + lumière et saison ; « ne change rien d'autre » en fin d'édition ; références numérotées avec un rôle ; recadrer cartouches et logos des références ; nommer la teinte de façade à garder lors d'un changement de saison ; préciser « intact, neuf » pour les matériaux sombres (meltflexai.com, 21/10/2026, source éditeur). Un guide recommande une vue à hauteur d'œil et une focale équivalente 24–28 mm pour l'architecture (redraw.pro, 04/05/2026, source éditeur).

## 3. Préparer la base

| Type de base | Préparation | Piège |
|---|---|---|
| Esquisse à main levée | Scanner ou photographier à plat, contraste fort, traits fermés, fond blanc ; effacer annotations et cotes | Trait ambigu → géométrie inventée ; une esquisse confuse produit des matériaux non demandés |
| Capture SketchUp / Revit / Archicad | Style blanc ou « argile », arêtes visibles, ombres simples ; masquer cotes, axes, annotations ; cadrage définitif | Textures provisoires reprises comme matériaux voulus |
| Maquette de volumes | Une seule teinte, ombres activées pour lire les volumes | Volumes lus comme bâtiments finis sans baies → le modèle invente des baies : dire « façades sans ouverture à ce stade » ou dessiner les baies |
| Photo de maquette physique | Fond neutre, lumière douce, point de vue à hauteur d'œil à l'échelle | Socle et fond repris dans l'image |

Toujours : un seul fichier de base par vue ; aucun cartouche ni logo (meltflexai.com, 21/10/2026, conseille de les recadrer car ils réapparaissent) ; conserver une copie de la base pour le contrôle.

## 4. Vocabulaire de matériaux (à nommer précisément)

Formule : **matériau + mise en œuvre + finition + teinte**.
- Enduit : « enduit à la chaux, finition talochée fine, teinte sable clair ».
- Bardage : « bardage bois à lames verticales à claire-voie, essence [à préciser], finition naturelle grisée ».
- Toiture : « couverture zinc à joints debout, teinte gris quartz » ; « tuiles terre cuite canal, teinte rouge vieilli ».
- Menuiseries : « menuiseries aluminium à rupture de pont thermique, gris anthracite, profils fins ».
- Béton : « béton brut de décoffrage, banches visibles, teinte gris clair ».
Les teintes affichées sont indicatives : une couleur à l'écran n'est pas un échantillon ; les noms de nuanciers (RAL, NCS) ne garantissent pas la teinte rendue (*limite connue des générateurs, à vérifier sur chaque image*).

## 5. Niveau de réalisme et attentes du client

| Phase | Style conseillé | Raison |
|---|---|---|
| Esquisse, faisabilité | Esquisse rendue, aquarelle, feutre | Montre que le projet est ouvert ; limite l'effet « promesse » |
| APS | Semi-réaliste ou photoréaliste avec mention | Matériaux en cours de choix |
| APD et au-delà | Photoréaliste avec mention | Matériaux arrêtés |

Des concepteurs rapportent des clients qui produisent leurs propres images IA et demandent pourquoi le projet ne ressemble pas au rendu (businessofhome.com, 16/10/2026). Une image « rendu → retour au croquis » est une technique documentée pour adoucir la précision apparente (meltflexai.com, 21/10/2026).

## 6. Ce que ce skill reprend de « rendu-architectural-fidele »

- Conserver volumes, nombre de niveaux, ouvertures, toiture et cadrage visibles.
- Appliquer uniquement les matières et la lumière demandées.
- N'ajouter ni étage ni ouverture.
- Si une information manque, la signaler sans inventer de géométrie.
- Si aucun outil image n'est disponible, le dire et fournir un prompt utilisable.
- Pour une retouche, repartir de la dernière image validée et ne désigner que la zone à modifier.
- Une image générée ne garantit ni précision métrique ni conformité CAO.

Ajouts : liste de conservation comptable, une modification par passe, deux variantes de prompt, contrôle commun (`../controler-image-ia/references/controle.md`), mentions et archive.
